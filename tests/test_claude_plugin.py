"""Verify the sixth runtime and generated Claude router without host claims."""
import json
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"regelverksanalys", "rapportpublicering", "forandringsbevakning"}

class ClaudePluginTests(unittest.TestCase):
    def test_claude_plugin_start_router(self):
        archives = sorted((ROOT / "dist").glob("forbud-och-restriktioner-claude-plugin-*.zip"))
        if not archives:
            self.skipTest("Build distributions first")
        with zipfile.ZipFile(archives[-1]) as z:
            self.assertIsNone(z.testzip())
            manifest = json.loads(z.read(".claude-plugin/plugin.json"))
            self.assertEqual(manifest["name"], "forbud-och-restriktioner")
            self.assertEqual(manifest["version"], z.read("VERSION").decode().strip())
            names = {p.split("/")[1] for p in z.namelist() if p.startswith("skills/") and p.endswith("/SKILL.md")}
            self.assertEqual(names, SKILLS | {"start"})
            router = z.read("skills/start/SKILL.md").decode()
            for skill in SKILLS:
                self.assertIn(skill, router)
            self.assertNotIn(".gitignore", z.namelist())
