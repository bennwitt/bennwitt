import unittest
from unittest.mock import patch

from scripts import update_readme as profile


class PublicProfileTests(unittest.TestCase):
    def test_only_public_repos_are_requested_and_returned(self):
        def repo(name, **overrides):
            return dict(name=name, private=False, fork=False, archived=False) | overrides

        entries = [
            repo("public-project"),
            repo("private-project", private=True),
            repo("unknown-visibility", private=None),
            repo("fork", fork=True),
            repo("archived", archived=True),
            repo(profile.LOGIN),
            repo("notty"),
        ]
        with patch.object(profile, "gh", return_value=entries) as api:
            found = profile.fetch_repos()
        api.assert_called_once_with(
            f"users/{profile.LOGIN}/repos?type=owner&per_page=100&sort=pushed",
            paginate=True,
        )
        self.assertEqual([r["name"] for r in found], ["public-project"])

    def test_summary_is_clear_about_public_scope(self):
        repo = {"private": False, "pushed_at": profile.NOW.strftime("%Y-%m-%dT%H:%M:%SZ")}
        summary = profile.build_summary([repo], 3, {"Python": 100})
        self.assertIn("**1** public repo", summary)
        self.assertNotIn("private", summary)
        self.assertIn("**3** commits", summary)

    def test_workflow_does_not_use_personal_token(self):
        workflow = (profile.README.parent / ".github/workflows/update-readme.yml").read_text()
        self.assertNotIn("PROFILE_TOKEN", workflow)
        self.assertIn("GH_TOKEN: ${{ github.token }}", workflow)


if __name__ == "__main__":
    unittest.main()
