"""Run with python3 -m unittest discover -s tests."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PublicSkills(unittest.TestCase):
    def test_manifest_and_docs(self):
        readme = (ROOT / "README.md").read_text()
        documented = re.findall(r"\(skills/([\w-]+)/SKILL.md\)", readme)
        installed = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
        self.assertCountEqual(installed, documented)
        self.assertIn("scimigo", installed)
        for name in installed:
            with self.subTest(name=name):
                folder = ROOT / "skills" / name
                text = (folder / "SKILL.md").read_text()
                self.assertTrue(text.startswith("---\n"))
                header = text.split("---", 2)[1]
                self.assertIn(f"\nname: {name}\n", header)
                self.assertRegex(header, r"\ndescription: .+")
                self.assertNotIn("TODO", text)
                metadata = folder / "agents/openai.yaml"
                if metadata.exists():
                    self.assertIn(f"${name} ", metadata.read_text())
                for url in re.findall(r"\]\((https?://[^)]+)\)", text):
                    self.assertTrue(url.startswith("https://"))
