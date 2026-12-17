import contextlib
import io
import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import audit
import build


class RecordTests(unittest.TestCase):
    def setUp(self):
        self.records = audit.read(audit.DATA / "trials.json")
        self.projects = audit.read(audit.DATA / "projects.json")

    def reject(self, error):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(ValueError, error):
            audit.check(self.records)

    def test_cutoff_is_a_what_if(self):
        rows = [r for r in self.records["lifts"] if r["mode"] == "JSON"]
        self.assertEqual(sum(r["mm"] >= 99.8 for r in rows), 3)
        self.assertEqual(sum(r["pass"] for r in rows), 2)
        self.records["lifts"][0]["pass"] = True
        self.reject("evaluator")

    def test_duplicate_layout(self):
        self.records["lifts"][1]["layout"] = 0
        self.reject("layout coverage")

    def test_wrong_retest(self):
        for r in self.records["harness"]:
            if r["task"] == "push_T" and r["stage"] != "first":
                r["selected"] = not r["selected"]
        self.reject("suite retests")

    def test_review_cannot_change_timeout(self):
        cases = [r for r in self.records["servo"] if r["status"] == "timeout" and r["reviewed"] == 100]
        self.assertEqual(len(cases), 1)
        cases[0]["status"] = "success"
        self.reject("X5 counts")

    def test_unique_pins(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            build.validate(self.projects + [self.projects[0]])
        self.projects[0]["revision"] = "main"
        with self.assertRaisesRegex(ValueError, "Unpinned"):
            build.validate(self.projects)

    def test_offline_data(self):
        html = (ROOT / "lab.html").read_text(encoding="utf-8")
        embedded = re.search(r"^const data = (.+);$", html, re.M)
        self.assertEqual(json.loads(embedded.group(1)), dict(self.records, projects=self.projects))
        self.assertNotRegex(html, r'<(?:script|link|img|iframe)\b[^>]*(?:src|href)=')
        ET.parse(ROOT / "assets/lifts.svg")

    def test_readme_links(self):
        for path in ROOT.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)]+)\)", text):
                if href.startswith("#"):
                    self.assertIn(f'id="{href[1:]}"', text, path)
                elif not href.startswith("https://"):
                    self.assertTrue((ROOT / href).is_file(), (path, href))
