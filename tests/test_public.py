import re
import subprocess
import unittest
from pathlib import Path


class PublicFiles(unittest.TestCase):
    def test_examples_and_links(self):
        files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
        for name in filter(None, files):
            path = Path(name)
            with self.subTest(path=name):
                self.assertFalse(path.is_symlink())
                self.assertIn(path.suffix or path.name, {".md", ".py", ".yml", ".yaml", ".gitignore", "LICENSE"})
                text = path.read_text(encoding="utf-8")
                self.assertFalse(re.search(r"(?<!\d)(?:\d{1,3}\.){3}\d{1,3}(?!\d)", text))
                self.assertFalse(re.search(r"[\w.+-]+@[\w.-]+\.[a-z]{2,}", text, re.I))
                if path.suffix == ".md":
                    for target in re.findall(r"\]\(([^)]+)\)", text):
                        if target.startswith("https://"):
                            self.assertTrue(target.startswith("https://developers.cloudflare.com/"))
                        else:
                            self.assertTrue((path.parent / target).is_file())
