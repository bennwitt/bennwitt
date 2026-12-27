#!/usr/bin/env python3
"""Publish a curated, activity-ranked portfolio without private repository links or messages."""
from __future__ import annotations

import html
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    from . import project_pages
except ImportError:
    import project_pages

LOGIN = os.environ.get("GH_LOGIN", "bennwitt")
README = Path(__file__).resolve().parent.parent / "README.md"
WINDOW_DAYS = 30
TOP = 13
NOW = datetime.now(timezone.utc)
QUERY = '''
query($endCursor: String, $since: GitTimestamp!) {
  viewer {
    login
    repositories(first:100, after:$endCursor, ownerAffiliations:OWNER) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name isPrivate isArchived isFork pushedAt description url
        primaryLanguage { name }
        languages(first:100) { edges { size node { name } } pageInfo { hasNextPage } }
        defaultBranchRef { target { ... on Commit { committedDate history(since:$since) { totalCount } exportHistory:history(first:1,path:".github/portfolio-public.json") { nodes { committedDate } } } } }
      }
    }
  }
}
'''


class AuditUnavailable(RuntimeError):
    pass


def fetch_repos() -> list[dict]:
    since = (NOW - timedelta(days=WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    result = subprocess.run(
        ["gh", "api", "graphql", "--paginate", "--slurp",
         "-f", "query=" + QUERY, "-f", "since=" + since],
        capture_output=True, text=True,
    )
    if result.returncode:
        # Never echo API error payloads, which could contain private identifiers.
        raise AuditUnavailable("authenticated cross-repository inventory unavailable")
    try:
        pages = json.loads(result.stdout)
        if not pages or any(page.get("errors") for page in pages):
            raise AuditUnavailable("incomplete repository query")
        viewers = [page["data"]["viewer"] for page in pages]
        if any(v["login"].lower() != LOGIN.lower() for v in viewers):
            raise AuditUnavailable("incorrect authenticated owner")
        connections = [v["repositories"] for v in viewers]
        repos = [repo for c in connections for repo in c["nodes"]]
        if len(repos) != connections[-1]["totalCount"] or connections[-1]["pageInfo"]["hasNextPage"]:
            raise AuditUnavailable("incomplete repository inventory")
        if len({repo["name"] for repo in repos}) != len(repos):
            raise AuditUnavailable("duplicate repository records")
        if not any(r["isPrivate"] is True for r in repos):
            raise AuditUnavailable("private inventory not available")
        return repos
    except (KeyError, TypeError, ValueError) as exc:
        raise AuditUnavailable("invalid repository response") from exc


def load_manifest() -> dict:
    try:
        manifest = json.loads(os.environ.get("PROFILE_PROJECTS_JSON", "{}"))
        if not isinstance(manifest, dict) or not manifest:
            raise ValueError
        for entry in manifest.values():
            if not isinstance(entry, dict) or set(entry) != {"label", "description"}:
                raise ValueError
            for key, maximum in (("label", 100), ("description", 300)):
                field = entry[key]
                if not isinstance(field, str) or not 0 < len(field) <= maximum:
                    raise ValueError
                if re.search(r"[\r\n]|https?://|github\.com|[<>]", field, re.I):
                    raise ValueError
        return manifest
    except (TypeError, ValueError) as exc:
        raise AuditUnavailable("approved project manifest missing or invalid") from exc


def count_commits(repo: dict) -> int:
    # A missing default branch means an empty repository, not a hidden commit history.
    ref = repo.get("defaultBranchRef")
    if ref is None:
        return 0
    try:
        n = ref["target"]["history"]["totalCount"]
        if type(n) is not int or n < 0:
            raise ValueError
        return n
    except (KeyError, TypeError, ValueError) as exc:
        raise AuditUnavailable("incomplete default-branch history") from exc


def rank_projects(repos: list[dict]) -> tuple[list[dict], list[dict]]:
    projects = [r for r in repos if r["name"].lower() != LOGIN.lower()
                and not r["isFork"] and not r["isArchived"]]
    active = [r for r in projects if count_commits(r) > 0]
    active.sort(key=lambda r: (count_commits(r), r["pushedAt"] or "", r["name"]), reverse=True)
    return projects, active[:TOP]


def escape(value: str) -> str:
    return html.escape(value).replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;").replace("*", "&#42;").replace("`", "&#96;").replace("\n", " ").replace("\r", " ")


def project_view(repo: dict, approved: dict, rank: int) -> tuple[str, str]:
    entry = approved.get(repo["name"])
    if repo["isPrivate"]:
        # Never infer a private title or description from live GitHub metadata.
        if not entry:
            return f"🔒 **Private project {rank}**", "_Description pending review._"
        return f"🔒 **{escape(entry['label'])}**", escape(entry["description"])
    label = escape(entry["label"] if entry else repo["name"])
    desc = escape(entry["description"] if entry else repo.get("description") or "")
    url = repo["url"]
    # Public URLs only, from the authenticated repository record.
    if not url.startswith(f"https://github.com/{LOGIN}/"):
        raise AuditUnavailable("unexpected public repository URL")
    return f"**[{label}]({url})**", desc


def replace_section(text: str, name: str, value: str, inline: bool = False) -> str:
    pattern = re.compile(rf"(<!--START_SECTION:{name}-->).*?(<!--END_SECTION:{name}-->)", re.S)
    if len(pattern.findall(text)) != 1:
        raise AuditUnavailable("missing or duplicated README section")
    sep = "" if inline else "\n"
    return pattern.sub(lambda m: f"{m.group(1)}{sep}{value}{sep}{m.group(2)}", text)


def render(text: str, repos: list[dict], approved: dict, page_links: dict | None = None) -> str:
    # If a selected/expired credential unexpectedly hides a previously approved repo, retain
    # the previous full snapshot rather than publishing misleading incomplete statistics.
    if set(approved) - {r["name"] for r in repos}:
        raise AuditUnavailable("approved repository missing from inventory")
    projects, shortlist = rank_projects(repos)
    active_count = sum(count_commits(r) > 0 for r in projects)
    total_count = sum(count_commits(r) for r in projects)
    public = sum(r["isPrivate"] is False for r in repos)
    private = len(repos) - public
    summary = (f"**{len(repos)}** owned repos · **{public}** public · **{private}** private · "
               f"**{active_count}** active projects · **{total_count}** default-branch commits in the last {WINDOW_DAYS} days")
    lines, table = [], ["| Project | About | Lang | Commits (30d) | Last push |", "|---|---|---|---:|---|"]
    totals = {}
    for number, repo in enumerate(shortlist, 1):
        name, description = project_view(repo, approved, number)
        entry = approved.get(repo["name"])
        if entry and page_links and entry["label"] in page_links:
            label = escape(entry["label"])
            icon = "🔒 " if repo["isPrivate"] else ""
            name = f"{icon}**[{label}]({page_links[entry['label']]})**"
        count = count_commits(repo)
        lang = escape((repo.get("primaryLanguage") or {}).get("name", ""))
        last_push = (repo.get("pushedAt") or "")[:10]
        if repo["isPrivate"] and repo["name"] not in approved:
            # New private projects contribute to aggregate statistics, but no individual
            # activity, technology or timestamp is published before a curator approves it.
            if number <= 5:
                lines.append(f"- {name} — {description}")
            table.append(f"| {name} | {description} | — | — | — |")
        else:
            if number <= 5:
                lines.append(f"- {name} — {description}<br>\n  <sub>{count} commits in 30 days · last push {last_push}</sub>")
            table.append(f"| {name} | {description} | {lang} | {count} | {last_push} |")
        connection = repo.get("languages") or {}
        if (connection.get("pageInfo") or {}).get("hasNextPage"):
            raise AuditUnavailable("incomplete language statistics")
        for edge in connection.get("edges", []):
            key = edge["node"]["name"]
            totals[key] = totals.get(key, 0) + edge["size"]
    selected_total = sum(count_commits(r) for r in shortlist)
    activity = (f"**{selected_total}** commits across the **{len(shortlist)}** featured projects "
                f"in the last {WINDOW_DAYS} days. Ranked by commits on each repository's default branch, "
                "then last push. Counts reflect repository activity, including collaborators and merges, "
                "not individual authorship. The profile repository is counted in inventory but excluded from project activity.")
    chart = ["Language bytes in featured repositories (not hours worked)."]
    if totals and sum(totals.values()):
        chart += ["", "```text"]
        for lang, size in sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))[:6]:
            pct = size / sum(totals.values()) * 100
            fill = round(pct * 24 / 100)
            chart.append(f"{lang:<12} {'█' * fill}{'░' * (24-fill)} {pct:5.1f}%")
        chart += ["```"]
    else:
        chart += ["_No language data available._"]
    values = {
        "now": "\n".join(lines) or "_No recently active projects._",
        "summary": summary,
        "projects": "\n".join(table),
        "activity": activity,
        "languages": "\n".join(chart),
        "updated": f"Last successful full refresh {NOW.strftime('%Y-%m-%d %H:%M UTC')}.",
    }
    for name, value in values.items():
        text = replace_section(text, name, value, inline=name == "updated")
    return text


def main() -> None:
    try:
        if os.environ.get("GITHUB_ACTIONS") == "true" and not os.environ.get("GH_TOKEN"):
            raise AuditUnavailable("private inventory credential is missing")
        approved = load_manifest()
        repos = fetch_repos()
        _, shortlist = rank_projects(repos)
        pages, links, warnings = project_pages.prepare_pages(
            README.parent, repos, approved, shortlist, count_commits, NOW, LOGIN,
            os.environ.get("PROFILE_EXPORT_LABELS", "[]"),
        )
        text = render(README.read_text(encoding="utf-8"), repos, approved, links)
        for path, contents in pages.items():
            path.write_text(contents, encoding="utf-8")
        README.write_text(text, encoding="utf-8")
        if warnings:
            print(f"::warning::{warnings} public export(s) unavailable or invalid; previous reviewed narratives retained.", file=sys.stderr)
        print("Public-safe portfolio regenerated.", file=sys.stderr)
    except (AuditUnavailable, project_pages.PortfolioInvalid, ValueError) as err:
        # Keep the last verified README and timestamp intact. A failed credential must not
        # replace a full inventory with public-only counts or disclose any API response.
        reason = str(err) if isinstance(err, AuditUnavailable) else "portfolio publication inputs unavailable or invalid"
        message = f"Full profile refresh skipped: {reason}. Last verified snapshot retained."
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print(f"::warning::{message}", file=sys.stderr)
        else:
            print(message, file=sys.stderr)
            raise SystemExit(1)


if __name__ == "__main__":
    main()
