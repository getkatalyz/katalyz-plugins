import json
import runpy
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile


class WorkspaceBetaTest(unittest.TestCase):
    def test_replaces_server_with_workspace_app_and_keeps_skill_files(self):
        root = Path(__file__).resolve().parents[1]
        build = runpy.run_path(str(root / "package-workspace-beta.py"))["build"]
        with tempfile.TemporaryDirectory() as temp:
            release = Path(temp) / "source.zip"
            with ZipFile(release, "w") as source:
                for path in ("plugin.json", "mcp.json", "assets/icon-light.png", "assets/icon-dark.png"):
                    source.write(root / "chatgpt" / path, path)
                source.writestr("skills/brief/SKILL.md", "use the workspace app")
                source.writestr("skills/brief/references/fields.md", "read the field definitions")
            with ZipFile(build(release, "asdk_app_example")) as beta:
                self.assertNotIn("mcp.json", beta.namelist())
                self.assertEqual(json.loads(beta.read(".app.json")), {"apps": {"katalyz": {"id": "asdk_app_example"}}})
                self.assertEqual(beta.read("skills/brief/references/fields.md"), b"read the field definitions")
                self.assertEqual(json.loads(beta.read("plugin.json"))["name"], "katalyz-beta")
