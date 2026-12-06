import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import check

ROOT = Path(__file__).resolve().parent.parent
GOOD = '<img src="assets/terminal-bio.svg?v=1" />\n'


def make_repo(readme: str = GOOD, email: str = "1+x@users.noreply.github.com") -> Path:
    root = Path(tempfile.mkdtemp())
    (root / "assets").mkdir()
    (root / "assets/terminal-bio.svg").write_text("<svg/>")
    (root / "README.md").write_text(readme)
    env = {**os.environ, "GIT_AUTHOR_EMAIL": email, "GIT_COMMITTER_EMAIL": email,
           "GIT_AUTHOR_NAME": "x", "GIT_COMMITTER_NAME": "x"}
    git = ["git", "-C", str(root)]
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "add", "."], check=True)
    subprocess.run([*git, "commit", "-qm", "init"], check=True, env=env)
    return root


class SeededViolations(unittest.TestCase):
    def test_clean_fixture_passes(self):
        self.assertEqual(check.run_all(make_repo(), None), [])

    def test_commit_email_fails(self):
        f = check.check_commit_emails(make_repo(email="me@example.com"))
        self.assertEqual(len(f), 1)
        self.assertNotIn("example.com", str(f[0]))

    def test_missing_asset_fails_with_line(self):
        f = check.check_readme_refs(make_repo(GOOD + "![x](assets/gone.png)\n"))
        self.assertEqual([(x.path, x.line) for x in f], [("README.md", 2)])

    def test_missing_terminal_header_fails(self):
        f = check.check_readme_refs(make_repo("# hi\n"))
        self.assertEqual(len(f), 1)

    def test_external_and_anchor_links_ignored(self):
        r = make_repo(GOOD + "[a](https://x.dev/y) [b](#top)\n")
        self.assertEqual(check.check_readme_refs(r), [])

    def test_home_path_and_email_fail_without_leaking(self):
        r = make_repo(GOOD + "see /home/zed/notes\nmail zz@example.org\n")
        f = check.check_privacy(r)
        self.assertEqual([(x.path, x.line) for x in f], [("README.md", 2), ("README.md", 3)])
        self.assertTrue(all("zed" not in str(x) and "example.org" not in str(x) for x in f))

    def test_noreply_email_allowed(self):
        r = make_repo(GOOD + "1+x@users.noreply.github.com\n")
        self.assertEqual(check.check_privacy(r), [])

    def test_denylist_fails_and_is_word_bounded(self):
        r = make_repo(GOOD + "Project ZZ-Fake-Codename here\nzz-fake-codenames ok\n")
        f = check.check_denylist(r, ["zz-fake-codename"])
        self.assertEqual([(x.path, x.line) for x in f], [("README.md", 2)])
        self.assertNotIn("codename", str(f[0]).lower())

    def test_denylist_file_parsing(self):
        p = Path(tempfile.mkdtemp()) / "d.txt"
        p.write_text("# c\nzz-one\n\nzz-two # trailing\n")
        self.assertEqual(check.load_denylist(str(p)), ["zz-one", "zz-two"])
        self.assertEqual(check.load_denylist(None), [])

    def test_ste_claim_fails(self):
        f = check.check_no_ste_claim(make_repo(GOOD + "Written to ASD-STE100.\n"))
        self.assertEqual([x.line for x in f], [2])


class RealRepo(unittest.TestCase):
    def test_repo_passes(self):
        self.assertEqual(check.run_all(ROOT, None), [])


if __name__ == "__main__":
    unittest.main()
