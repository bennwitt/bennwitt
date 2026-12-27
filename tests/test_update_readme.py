import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import update_readme as profile


def repo(name, commits, private=True, pushed="2026-12-25T12:00:00Z", **overrides):
    r = dict(name=name, isPrivate=private, isFork=False, isArchived=False,
             pushedAt=pushed, description="DO-NOT-RENDER-PRIVATE-DESCRIPTION",
             url=f"https://github.com/{profile.LOGIN}/{name}",
             primaryLanguage={"name": "Python"},
             defaultBranchRef={"target":{"history":{"totalCount": commits}}},
             languages={"edges":[{"size": 10, "node":{"name":"Python"}}],
                        "pageInfo":{"hasNextPage":False}})
    r.update(overrides)
    return r


BASE = "\n".join(f"<!--START_SECTION:{n}-->OLD<!--END_SECTION:{n}-->"
                 for n in ["now", "summary", "projects", "activity", "languages", "updated"])
MANIFEST = {"unlisted-slug": {"label":"Reviewed project", "description":"A safe overview."}}


class PortfolioTests(unittest.TestCase):
    def test_rank_excludes_profile_inactive_fork_archive_and_caps_at_13(self):
        entries = [repo(profile.LOGIN, 999), repo("inactive", 0),
                   repo("fork", 999, isFork=True), repo("archive", 999, isArchived=True)]
        entries += [repo(f"p{i}", i) for i in range(1, 17)]
        projects, top = profile.rank_projects(entries)
        self.assertEqual(len(projects), 17)
        self.assertEqual(len(top), 13)
        self.assertEqual([profile.count_commits(r) for r in top], list(range(16, 3, -1)))

    def test_tie_breaker_is_most_recent_push(self):
        _, top = profile.rank_projects([repo("a", 5, pushed="2026-12-25T00:00:00Z"),
                                         repo("b", 5, pushed="2026-12-26T00:00:00Z")])
        self.assertEqual(top[0]["name"], "b")

    def test_private_never_renders_raw_identity_or_description(self):
        rendered = profile.render("static\n"+BASE,
            [repo("unlisted-slug", 11), repo("other-secret-slug", 9), repo("public-project", 3, False,
                                                       description="Public description")], MANIFEST)
        for forbidden in ("unlisted-slug", "other-secret-slug", "DO-NOT-RENDER-PRIVATE-DESCRIPTION"):
            self.assertNotIn(forbidden, rendered)
        self.assertIn("Reviewed project", rendered)
        self.assertIn("Private project 2", rendered)
        self.assertIn("| 🔒 **Private project 2** | _Description pending review._ | — | — | — |", rendered)
        self.assertNotIn("9 commits in 30 days", rendered)
        self.assertIn("https://github.com/"+profile.LOGIN+"/public-project", rendered)
        self.assertIn("**23** default-branch commits", rendered)
        self.assertTrue(rendered.startswith("static\n"))

    def test_missing_approved_repo_fails_closed(self):
        with self.assertRaises(profile.AuditUnavailable):
            profile.render(BASE, [repo("different", 1)], MANIFEST)

    def test_manifest_rejects_unreviewable_values(self):
        with patch.dict(os.environ, {"PROFILE_PROJECTS_JSON":json.dumps(
            {"private":{"label":"Safe","description":"https://github.com/private"}})}):
            with self.assertRaises(profile.AuditUnavailable):
                profile.load_manifest()

    def test_missing_token_preserves_readme_in_actions(self):
        with tempfile.TemporaryDirectory() as path:
            target = Path(path) / "README.md"
            target.write_text(BASE)
            with patch.object(profile, "README", target), patch.dict(os.environ,
                {"GITHUB_ACTIONS":"true", "GH_TOKEN":""}), patch.object(profile,"fetch_repos") as fetch:
                profile.main()
            fetch.assert_not_called()
            self.assertEqual(target.read_text(), BASE)

    def test_rejected_credential_retains_existing_full_snapshot(self):
        with tempfile.TemporaryDirectory() as path:
            target = Path(path) / "README.md"
            target.write_text(BASE)
            with patch.object(profile,"README",target), patch.dict(os.environ,
                 {"GITHUB_ACTIONS":"true","GH_TOKEN":"invalid","PROFILE_PROJECTS_JSON":json.dumps(MANIFEST)}), \
                 patch.object(profile,"fetch_repos",side_effect=profile.AuditUnavailable("credential rejected")):
                profile.main()
            self.assertEqual(target.read_text(),BASE)

    def test_workflow_read_only_inventory_token_and_manifest(self):
        workflow = (profile.README.parent / ".github/workflows/update-readme.yml").read_text()
        self.assertIn("GH_TOKEN: ${{ secrets.PROFILE_TOKEN }}", workflow)
        self.assertIn("PROFILE_PROJECTS_JSON: ${{ secrets.PROFILE_PROJECTS_JSON }}",workflow)
        self.assertNotIn("PROFILE_TOKEN ||",workflow)


if __name__ == "__main__":
    unittest.main()
