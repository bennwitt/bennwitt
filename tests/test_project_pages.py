import base64
import copy
import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from scripts import project_pages as pages
from scripts import update_readme as profile
from test_update_readme import repo, BASE

NOW = datetime(2026, 12, 27, 22, 2, tzinfo=timezone.utc)
ENTRY = {
    "label": "Reviewed Project", "slug": "reviewed-project",
    "overview": "A self-hosted document assistant.", "design": "Keep evidence separate from decisions.",
    "architecture": [["Client", "Service"], ["Service", "Local model"]],
    "workflow": ["Read the source.", "Verify the answer."],
    "use_cases": ["Evidence collection."], "stack": ["Python", "FastAPI"],
    "reviewed_at": "2026-12-26T00:00:00Z",
}
MANIFEST = {"private-raw-identity": {"label": ENTRY["label"], "description": "Reviewed public overview."}}


def response(entry):
    content = base64.b64encode(json.dumps(entry).encode()).decode()
    return SimpleNamespace(returncode=0, stdout=json.dumps({"encoding":"base64", "type":"file", "content":content}))


class ProjectPageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.directory = self.root / "portfolio"
        self.directory.mkdir()
        (self.directory / "catalog.json").write_text(json.dumps([ENTRY]))
        self.private = repo("private-raw-identity", 8, pushed="2026-12-27T00:00:00Z")

    def prepare(self, repos=None, top=None, opt_in="[]"):
        return pages.prepare_pages(self.root, repos or [self.private], MANIFEST,
            top or [self.private], profile.count_commits, NOW, profile.LOGIN, opt_in)

    def test_private_dossier_contains_public_content_only(self):
        out, links, warnings = self.prepare()
        page = out[self.directory / "reviewed-project.md"]
        for section in ("Overview", "Architecture", "Workflow", "Use cases", "Technology stack", "Engineering decisions"):
            self.assertIn(f"## {section}", page)
        self.assertIn("```mermaid", page)
        self.assertIn("8 default-branch commits", page)
        self.assertIn("pending a reviewed public export", page)
        self.assertNotIn("private-raw-identity", page)
        self.assertNotIn("DO-NOT-RENDER-PRIVATE-DESCRIPTION", page)
        self.assertNotIn(self.private["url"], page)
        self.assertEqual(warnings, 0)
        root = profile.render(BASE, [self.private], MANIFEST, links)
        self.assertIn("[Reviewed Project](portfolio/reviewed-project.md)", root)
        self.assertNotIn(self.private["url"], root)

    def test_unknown_private_gets_placeholder_not_dossier(self):
        unknown = repo("hidden-project", 99)
        out, _, _ = self.prepare([self.private, unknown], [unknown, self.private])
        index = out[self.directory / "README.md"]
        self.assertIn("Project 1 | Dossier pending review", index)
        self.assertNotIn("hidden-project", index)
        self.assertNotIn("99", index)
        self.assertEqual(len(out), 2)

    def test_no_export_fetch_without_explicit_opt_in(self):
        with patch.object(pages, "fetch_export") as fetch:
            self.prepare()
        fetch.assert_not_called()

    def test_valid_export_updates_narrative_and_catalog(self):
        new = dict(ENTRY, overview="A new reviewed overview.", reviewed_at="2026-12-27T01:00:00Z", publish=True)
        with patch.object(pages.subprocess, "run", return_value=response(new)) as api:
            outputs, _, warnings = self.prepare(opt_in=json.dumps([ENTRY["label"]]))
        self.assertEqual(warnings, 0)
        self.assertIn("A new reviewed overview.", outputs[self.directory / "reviewed-project.md"])
        self.assertIn("No newer default-branch change", outputs[self.directory / "reviewed-project.md"])
        self.assertIn("A new reviewed overview.", outputs[self.directory / "catalog.json"])
        args = api.call_args.args[0]
        self.assertTrue(args[-1].endswith("/contents/.github/portfolio-public.json"))

    def test_reject_missing_opt_in_flag_changed_identity_old_timestamp_and_restricted_text(self):
        invalid = [dict(ENTRY), dict(ENTRY, publish=True, slug="unapproved"),
                   dict(ENTRY, publish=True, overview="Changed without review."),
                   dict(ENTRY, publish=True, reviewed_at="2026-12-20T00:00:00Z"),
                   dict(ENTRY, publish=True, reviewed_at="2026-12-27T01:00:00Z", overview="Private service at 192.168.1.1"),
                   dict(ENTRY, publish=True, reviewed_at="2026-12-27T01:00:00Z", overview="https://example.com/private"),
                   dict(ENTRY, publish=True, reviewed_at="2026-12-27T01:00:00Z", overview="[link](private-path)"),
                   dict(ENTRY, publish=True, reviewed_at="2026-12-27T01:00:00Z", architecture=[["Client", "danger\" ]"],["A","B"]])]
        for entry in invalid:
            with self.subTest(entry_type=entry.get("slug")):
                with patch.object(pages.subprocess, "run", return_value=response(entry)):
                    out, _, warnings = self.prepare(opt_in=json.dumps([ENTRY["label"]]))
                self.assertEqual(warnings, 1)
                self.assertIn(ENTRY["overview"], out[self.directory / "reviewed-project.md"])
                self.assertNotIn(self.directory / "catalog.json", out)

    def test_export_only_commit_does_not_make_review_stale(self):
        self.private["defaultBranchRef"]["target"].update(committedDate="2026-12-27T01:30:00Z",exportHistory={"nodes":[{"committedDate":"2026-12-27T01:30:00Z"}]})
        new = dict(ENTRY, overview="A reviewed export.", reviewed_at="2026-12-27T01:00:00Z", publish=True)
        with patch.object(pages.subprocess,"run",return_value=response(new)):
            out, _, _ = self.prepare(opt_in=json.dumps([ENTRY["label"]]))
        self.assertIn("No newer default-branch change",out[self.directory/"reviewed-project.md"])
        self.private["defaultBranchRef"]["target"]["committedDate"]="2026-12-27T02:00:00Z"
        with patch.object(pages.subprocess,"run",return_value=response(new)):
            out, _, _ = self.prepare(opt_in=json.dumps([ENTRY["label"]]))
        self.assertIn("pending a reviewed public export",out[self.directory/"reviewed-project.md"])

    def test_unavailable_export_retains_last_review(self):
        with patch.object(pages.subprocess, "run", return_value=SimpleNamespace(returncode=1, stdout="private error")):
            out, _, warnings = self.prepare(opt_in=json.dumps([ENTRY["label"]]))
        self.assertEqual(warnings, 1)
        self.assertNotIn("private error", "\n".join(out.values()))

    def test_inventory_failure_preserves_existing_pages(self):
        root_readme = self.root / "README.md"
        root_readme.write_text(BASE)
        path = self.directory / "reviewed-project.md"
        path.write_text("previous verified page")
        env = {"GITHUB_ACTIONS":"true", "GH_TOKEN":"rejected", "PROFILE_PROJECTS_JSON":json.dumps(MANIFEST)}
        with patch.object(profile, "README", root_readme), patch.dict(os.environ, env), patch.object(profile, "fetch_repos", side_effect=profile.AuditUnavailable("credential rejected")):
            profile.main()
        self.assertEqual(root_readme.read_text(), BASE)
        self.assertEqual(path.read_text(), "previous verified page")

    def test_public_dossier_links_to_public_source(self):
        public = repo("private-raw-identity", 1, private=False)
        out, _, _ = self.prepare([public], [public])
        self.assertIn(public["url"], out[self.directory / "reviewed-project.md"])

    def test_duplicate_slugs_and_unknown_opt_in_are_rejected(self):
        with self.assertRaises(pages.PortfolioInvalid):
            self.prepare(opt_in=json.dumps(["not reviewed"]))
        second = dict(ENTRY, label="Second")
        (self.directory / "catalog.json").write_text(json.dumps([ENTRY, second]))
        with self.assertRaises(pages.PortfolioInvalid):
            self.prepare()

    def test_real_catalog_validates_and_is_unique(self):
        catalog = pages.load_catalog(profile.README.parent / "portfolio/catalog.json", datetime.now(timezone.utc))
        self.assertEqual(len(catalog), 13)
        self.assertEqual(len({e["slug"] for e in catalog}), 13)

if __name__ == "__main__":
    unittest.main()
