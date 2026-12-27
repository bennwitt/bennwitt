"""Render public-facing portfolio dossiers from reviewed descriptions.

Only explicitly opted-in, deliberately public export documents may change narrative.
Never send private source, commit subjects, raw READMEs, or runtime details to an LLM.
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

FIELDS = {"label", "slug", "overview", "design", "architecture", "workflow",
          "use_cases", "stack", "reviewed_at"}
EXPORT_PATH = ".github/portfolio-public.json"
UNSAFE = re.compile(
    r"https?://|github\.com|[<>@\[\]*\x00-\x1f\x7f`|]|\b(?:\d{1,3}\.){3}\d{1,3}\b"
    r"|\b[a-z0-9-]+\.(?:local|internal|lan)\b|(?:^|\s)/(?:[A-Za-z0-9_.~-]+/)"
    r"|\b(?:gh[pousr]_[A-Za-z0-9]+|github_pat_[A-Za-z0-9_]+|sk-[A-Za-z0-9_-]{16,})\b"
    r"|BEGIN [A-Z ]*PRIVATE KEY|(?:password|secret|api[_ -]?key)\s*[:=]",
    re.I,
)
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LABEL = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._-]{0,79}$")


class PortfolioInvalid(ValueError):
    pass


def timestamp(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", value):
        raise PortfolioInvalid("invalid review timestamp")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise PortfolioInvalid("invalid review timestamp") from exc


def clean(value, limit=450):
    if not isinstance(value, str) or not value.strip() or len(value) > limit or UNSAFE.search(value):
        raise PortfolioInvalid("public export contains an invalid or restricted text field")
    return value.strip()


def validate(entry, now):
    if not isinstance(entry, dict) or set(entry) != FIELDS:
        raise PortfolioInvalid("dossier schema mismatch")
    if not isinstance(entry["slug"], str) or not SLUG.fullmatch(entry["slug"]):
        raise PortfolioInvalid("invalid public slug")
    if not isinstance(entry["label"], str) or not LABEL.fullmatch(entry["label"]):
        raise PortfolioInvalid("invalid public label")
    clean(entry["overview"])
    clean(entry["design"])
    if timestamp(entry["reviewed_at"]) > now:
        raise PortfolioInvalid("review timestamp is in the future")
    for field, min_items, max_items in (("workflow", 2, 8), ("use_cases", 1, 8), ("stack", 1, 16)):
        values = entry[field]
        if not isinstance(values, list) or not min_items <= len(values) <= max_items:
            raise PortfolioInvalid("invalid public list")
        for value in values:
            clean(value, 300 if field != "stack" else 80)
    edges = entry["architecture"]
    if not isinstance(edges, list) or not 2 <= len(edges) <= 20:
        raise PortfolioInvalid("invalid architecture graph")
    for edge in edges:
        if not isinstance(edge, list) or len(edge) != 2:
            raise PortfolioInvalid("invalid architecture edge")
        for node in edge:
            clean(node, 80)
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 .+()/&_-]{0,79}", node):
                raise PortfolioInvalid("invalid architecture node")
    return entry


def load_catalog(path, now):
    entries = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(entries, list) or not entries:
        raise PortfolioInvalid("catalog missing")
    for entry in entries:
        validate(entry, now)
    if len({e["slug"] for e in entries}) != len(entries) or len({e["label"] for e in entries}) != len(entries):
        raise PortfolioInvalid("duplicate public project")
    return entries


def enabled_labels(raw, permitted):
    # A public-facing label, never a raw private repository name, is the opt-in key.
    try:
        labels = json.loads(raw or "[]")
        if not isinstance(labels, list) or any(not isinstance(i, str) for i in labels):
            raise ValueError
        if len(set(labels)) != len(labels) or not set(labels) <= set(permitted):
            raise ValueError
        return set(labels)
    except (TypeError, ValueError) as exc:
        raise PortfolioInvalid("invalid public-source opt-in list") from exc


def fetch_export(login, repo_name, baseline, now):
    # GitHub contents API defaults to the source repository's default branch.
    # No source checkout, execution, raw readme, or downloading arbitrary paths.
    result = subprocess.run(
        ["gh", "api", f"repos/{login}/{repo_name}/contents/{EXPORT_PATH}"],
        capture_output=True, text=True,
    )
    if result.returncode or len(result.stdout) > 100_000:
        raise PortfolioInvalid("approved export unavailable")
    try:
        response = json.loads(result.stdout)
        if response.get("encoding") != "base64" or response.get("type") != "file":
            raise PortfolioInvalid("approved export is not a regular file")
        blob = json.loads(base64.b64decode(response["content"]).decode("utf-8"))
        if not isinstance(blob, dict) or set(blob) != FIELDS | {"publish"} or blob["publish"] is not True:
            raise PortfolioInvalid("explicit publication declaration missing")
        entry = {k: v for k, v in blob.items() if k != "publish"}
        validate(entry, now)
        if (entry["label"], entry["slug"]) != (baseline["label"], baseline["slug"]):
            raise PortfolioInvalid("approved public identity does not match")
        if timestamp(entry["reviewed_at"]) < timestamp(baseline["reviewed_at"]):
            raise PortfolioInvalid("older narrative cannot replace reviewed content")
        if entry != baseline and timestamp(entry["reviewed_at"]) == timestamp(baseline["reviewed_at"]):
            raise PortfolioInvalid("changed narrative must have a new review timestamp")
        return entry
    except (KeyError, TypeError, UnicodeError, ValueError) as exc:
        raise PortfolioInvalid("approved export rejected") from exc


def mermaid(edges):
    ids = {}
    lines = ["flowchart TD"]
    for edge in edges:
        for node in edge:
            if node not in ids:
                ids[node] = f"N{len(ids) + 1}"
                lines.append(f'    {ids[node]}["{node}"]')
    for source, target in edges:
        lines.append(f"    {ids[source]} --> {ids[target]}")
    return "\n".join(lines)


def page(entry, repo, featured, commits, now, login, export_verified=False):
    label = entry["label"]
    private = repo["isPrivate"]
    pushed = repo.get("pushedAt")
    activity = (f"{commits} default-branch commits in the last 30 days · "
                f"last repository push {(pushed or 'unknown')[:10]}")
    status = "Currently featured in the Baker’s Dozen." if featured else "Previously reviewed; not currently in the top 13."
    try:
        target = (repo.get("defaultBranchRef") or {}).get("target") or {}
        source_date = target.get("committedDate") or pushed
        anchor = timestamp(entry["reviewed_at"])
        # A freshly reviewed export may itself be committed after its review timestamp.
        # Use the latest path commit only when the export was actually fetched and validated.
        if export_verified:
            nodes = (target.get("exportHistory") or {}).get("nodes") or []
            if nodes and nodes[0].get("committedDate"):
                anchor = max(anchor, datetime.fromisoformat(nodes[0]["committedDate"].replace("Z", "+00:00")))
        changed = source_date and datetime.fromisoformat(source_date.replace("Z", "+00:00")) > anchor
    except ValueError:
        changed = True
    freshness = ("Source repository activity occurred after the last narrative review or validated export; "
                 "architecture changes are pending a reviewed public export.") if changed else (
                     "No newer default-branch change was observed after the narrative review or validated export.")
    visibility = "Private source repository; only this reviewed overview is public." if private else "Public source repository."
    link = ""
    if not private:
        url = repo.get("url", "")
        if re.fullmatch(rf"https://github\.com/{re.escape(login)}/[A-Za-z0-9_.-]+", url):
            link = f"\n[Open the public source repository]({url})\n"
    return (
        f"# {label}\n\n[← Portfolio](README.md) · [GitHub profile](../README.md)\n\n"
        f"> {visibility} {status}\n>\n> **Activity:** {activity}.\n>\n"
        f"> **Inventory checked:** {now.strftime('%Y-%m-%d %H:%M UTC')}. "
        f"**Architecture reviewed:** {timestamp(entry['reviewed_at']).strftime('%Y-%m-%d')}. {freshness}\n"
        f"{link}\n## Overview\n\n{entry['overview']}\n\n"
        f"## Architecture\n\nConceptual component responsibilities and data flows, not a deployment or network map.\n\n"
        f'```mermaid\n{mermaid(entry["architecture"])}\n```\n\n'
        f"## Workflow\n\n" + "\n".join(f"{i}. {item}" for i, item in enumerate(entry["workflow"], 1)) +
        "\n\n## Use cases\n\n" + "\n".join(f"- {item}" for item in entry["use_cases"]) +
        "\n\n## Technology stack\n\n" + " · ".join(entry["stack"]) +
        f"\n\n## Engineering decisions and scope\n\n{entry['design']}\n"
    )


def prepare_pages(root, repos, approved, shortlist, count_commits, now, login, opt_in="[]"):
    """Prepare all outputs in memory before writing anything."""
    directory = root / "portfolio"
    catalog = load_catalog(directory / "catalog.json", now)
    by_label = {v["label"]: n for n, v in approved.items()}
    if len(by_label) != len(approved):
        raise PortfolioInvalid("duplicate reviewed labels")
    if not {entry["label"] for entry in catalog} <= set(by_label):
        raise PortfolioInvalid("catalog includes an unapproved label")
    enabled = enabled_labels(opt_in, (entry["label"] for entry in catalog))
    by_name = {r["name"]: r for r in repos}
    top = {r["name"]: i for i, r in enumerate(shortlist, 1)}
    pages, links, index, warnings = {}, {}, [], 0
    refreshed = []
    for entry in catalog:
        name = by_label[entry["label"]]
        repo = by_name.get(name)
        if not repo:
            raise PortfolioInvalid("approved dossier missing from inventory")
        export_verified = False
        if entry["label"] in enabled:
            try:
                entry = fetch_export(login, name, entry, now)
                export_verified = True
            except PortfolioInvalid:
                # Preserve the last reviewed narrative. Never log repo identity or response.
                warnings += 1
        refreshed.append(entry)
        slug = entry["slug"]
        links[entry["label"]] = f"portfolio/{slug}.md"
        pages[directory / f"{slug}.md"] = page(entry, repo, name in top, count_commits(repo), now, login, export_verified)
        if name in top:
            icon = "🔒 " if repo["isPrivate"] else ""
            index.append((top[name], f"| {icon}[{entry['label']}]({slug}.md) | {entry['overview']} | {count_commits(repo)} |"))
    rows = [
        "# Engineering portfolio — The Baker’s Dozen",
        "",
        "[← GitHub profile](../README.md)",
        "",
        "A living index of independently developed local-first AI components. Each reviewed project has an architecture diagram, workflow, use cases, technology stack, and engineering decisions. Private repositories remain private; descriptions are intentionally public-facing.",
        "",
        "| Project dossier | Overview | Commits (30d) |",
        "|---|---|---:|",
    ]
    for rank, repo in enumerate(shortlist, 1):
        if rank not in {i for i, _ in index}:
            index.append((rank, f"| Project {rank} | Dossier pending review. | — |"))
    rows += [line for _, line in sorted(index)]
    rows += ["", "Project activity refreshes daily when inventory access is available. Architecture narrative updates only from reviewed public descriptions; a new repository push alone is not review evidence.", ""]
    pages[directory / "README.md"] = "\n".join(rows)
    if refreshed != catalog:
        pages[directory / "catalog.json"] = json.dumps(refreshed, indent=2, ensure_ascii=False) + "\n"
    return pages, links, warnings
