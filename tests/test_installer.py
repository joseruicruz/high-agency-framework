import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_installer():
    path = ROOT / "scripts/install.py"
    spec = importlib.util.spec_from_file_location("haf_installer", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


class InstallerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.installer = load_installer()

    def test_audit_is_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            skill = home / ".codex/skills/legacy/SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text("legacy")
            before = sorted(str(path.relative_to(home)) for path in home.rglob("*"))
            report = self.installer.audit_codex(home)
            after = sorted(str(path.relative_to(home)) for path in home.rglob("*"))
            self.assertEqual(before, after)
            self.assertIn(str(skill.parent.resolve()), report["standalone_skills"])

    def test_clean_install_quarantines_user_extensions_and_is_restorable(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            legacy_skill = home / ".agents/skills/legacy/SKILL.md"
            legacy_agent = home / ".codex/agents/legacy.toml"
            legacy_skill.parent.mkdir(parents=True)
            legacy_agent.parent.mkdir(parents=True)
            legacy_skill.write_text("legacy")
            legacy_agent.write_text('name = "legacy"\n')
            config = home / ".codex/config.toml"
            config.parent.mkdir(parents=True, exist_ok=True)
            config.write_text('[plugins."superpowers@community"]\nenabled = true\n')

            receipt = self.installer.install_codex(
                source_root=ROOT,
                home=home,
                profile="clean",
                run_host_command=False,
            )
            self.assertFalse(legacy_skill.exists())
            self.assertFalse(legacy_agent.exists())
            self.assertTrue((home / ".codex/plugins/high-agency-framework").is_dir())
            self.assertTrue((home / ".codex/agents/haf-engineer.toml").is_file())
            marketplace = json.loads((home / ".agents/plugins/marketplace.json").read_text())
            self.assertEqual(marketplace["plugins"][0]["name"], "high-agency-framework")
            self.assertIn("enabled = false", config.read_text())

            self.installer.restore_codex(home, Path(receipt["receipt_path"]))
            self.assertTrue(legacy_skill.is_file())
            self.assertTrue(legacy_agent.is_file())
            self.assertEqual(config.read_text(), '[plugins."superpowers@community"]\nenabled = true\n')

    def test_plugin_copy_excludes_legacy_superpowers_execution_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            target = root / "target"
            backup = root / "backup"
            (source / "docs/superpowers").mkdir(parents=True)
            (source / "docs/superpowers/plan.md").write_text("legacy workflow")
            (source / "skills/haf/SKILL.md").parent.mkdir(parents=True)
            (source / "skills/haf/SKILL.md").write_text("native HAF")
            receipt = {"moved": [], "created": []}

            self.installer._copy_plugin(source, target, backup, receipt)

            self.assertTrue((target / "skills/haf/SKILL.md").is_file())
            self.assertFalse((target / "docs/superpowers").exists())

    def test_clean_install_disables_commented_plugin_entry_and_restores_it_exactly(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            config = home / ".codex/config.toml"
            original = '[plugins."superpowers@community"]\nenabled = true # retained note\n'
            config.parent.mkdir(parents=True, exist_ok=True)
            config.write_text(original)

            receipt = self.installer.install_codex(
                source_root=ROOT,
                home=home,
                profile="clean",
                run_host_command=False,
            )

            self.assertIn("enabled = false # retained note", config.read_text())
            self.installer.restore_codex(home, Path(receipt["receipt_path"]))
            self.assertEqual(config.read_text(), original)


if __name__ == "__main__":
    unittest.main()
