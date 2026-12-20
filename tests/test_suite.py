import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
OFFICE = ROOT / "skills/fill-the-cubicles"
sys.path.insert(0, str(OFFICE / "scripts"))
import office


class Suite(unittest.TestCase):
    def test_inventory(self):
        files = list(ROOT.glob("skills/*/SKILL.md"))
        self.assertEqual(len(files), 11)
        for file in files:
            head, body = file.read_text().split("---\n")[1:]
            self.assertIn(f"name: {file.parent.name}\n", head)
            self.assertRegex(head, r"description: .{40,}")
            self.assertTrue(body.strip())
            self.assertIn(f"(skills/{file.parent.name}/SKILL.md)", (ROOT / "README.md").read_text())
            for link in re.findall(r'\]\(([^)]+)\)', body):
                self.assertTrue((file.parent / link).is_file(), link)

    def test_snapshot(self):
        html = office.render(json.loads((OFFICE / "example.json").read_text()))
        self.assertEqual(html.count("<details"), 4)
        for label in office.LABELS.values():
            self.assertIn("1 " + label, html)

    def test_missing_and_hostile_data(self):
        row = {"name": "<script>bad()</script>", "task": "A & B"}
        snapshot = {"as_of": "now", "desks": [row]}
        html = office.render(snapshot)
        self.assertIn("1 Unknown", html)
        self.assertIn("A &amp; B", html)
        self.assertNotIn("<script>", html)
        for state in ("done", "bogus"):
            row["state"] = state
            with self.assertRaises(ValueError):
                office.render(snapshot)
        self.assertIn("No desks reported", office.render({"as_of": "now", "desks": []}))

    def test_no_clobber(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "desk.html"
            cmd = [sys.executable, OFFICE / "scripts/office.py", OFFICE / "example.json", path]
            subprocess.run(cmd, check=True)
            self.assertIn("Physics", path.read_text())
            path.write_text("preserve")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(path.read_text(), "preserve")
