import importlib.util
import contextlib
import io
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


class WorkspaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.haf = load_module(ROOT / "scripts/haf.py", "haf_workspace")

    def test_init_creates_only_project_map_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            created = self.haf.init_project(root)
            self.assertEqual(len(created), 1)
            base = root / "docs/high-agency"
            self.assertTrue((base / "PROJECT.md").is_file())
            self.assertEqual([item.relative_to(base) for item in base.rglob("*") if item.is_file()], [Path("PROJECT.md")])
            (base / "PROJECT.md").write_text("accepted truth\n")
            self.assertEqual(self.haf.init_project(root), [])
            self.assertEqual((base / "PROJECT.md").read_text(), "accepted truth\n")

    def test_new_work_and_compatibility_alias_create_one_work_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.haf.init_project(root)
            path = self.haf.new_work(root, "Checkout recovery", date="2026-08-30")
            self.assertEqual(path.name, "2026-08-30-checkout-recovery")
            self.assertEqual(path.parent.name, "initiatives")
            self.assertEqual([item.name for item in path.iterdir()], ["WORK.md"])
            text = (path / "WORK.md").read_text()
            self.assertNotIn("Track:", text)
            self.assertNotIn("Rigor:", text)
            alias = self.haf.new_initiative(root, "Search", date="2026-08-31")
            self.assertTrue((alias / "WORK.md").is_file())

    def test_explicit_domain_artifacts_are_supported_without_default_scaffolding(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.haf.new_work(
                tmp,
                "Risky change",
                artifacts=["technical", "verification.md"],
                date="2026-08-30",
            )
            self.assertEqual(
                sorted(item.name for item in path.iterdir()),
                ["WORK.md", "technical.md", "verification.md"],
            )
            with self.assertRaisesRegex(ValueError, "unknown optional artifact"):
                self.haf.new_work(
                    tmp,
                    "Bad artifact",
                    artifacts=["agent-diary"],
                    date="2026-08-31",
                )

    def test_advanced_flags_are_validated_and_written_only_when_selected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.haf.new_work(
                tmp, "Migration", track="initiative", rigor="high",
                mode="production", date="2026-08-30"
            )
            text = (path / "WORK.md").read_text()
            self.assertIn("## Advanced controls", text)
            self.assertIn("- Track: Initiative", text)
            with self.assertRaises(ValueError):
                self.haf.new_work(tmp, "Bad", rigor="maximum", date="2026-08-31")

    def test_validator_accepts_compact_and_legacy_layouts_without_migration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.haf.init_project(root)
            self.haf.new_work(root, "Compact", date="2026-08-30")
            legacy = root / "docs/high-agency/initiatives/2026-01-01-legacy"
            legacy.mkdir(parents=True)
            (legacy / "MANIFEST.md").write_text("legacy\n")
            (legacy / "STATE.md").write_text("legacy\n")
            self.assertEqual(self.haf.validate_project(root), [])
            self.assertFalse((legacy / "WORK.md").exists())

    def test_validator_rejects_incomplete_unknown_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.haf.init_project(root)
            bad = root / "docs/high-agency/initiatives/2026-08-30-bad"
            bad.mkdir(parents=True)
            (bad / "MANIFEST.md").write_text("only half\n")
            errors = self.haf.validate_project(root)
            self.assertTrue(any("expected WORK.md or legacy" in item for item in errors))

    def test_cli_reports_invalid_controls_without_a_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as exit_error:
                self.haf.main(
                    ["new-work", "Bad", "--root", tmp, "--rigor", "maximum"]
                )
            self.assertEqual(exit_error.exception.code, 2)
            self.assertIn("rigor must be", stderr.getvalue())
            self.assertNotIn("Traceback", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
