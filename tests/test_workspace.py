import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


class WorkspaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.haf = load_module(ROOT / "scripts/haf.py", "haf_workspace")

    def test_initializes_canonical_project_truth_without_overwriting(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            created = self.haf.init_project(root)
            self.assertGreater(len(created), 8)
            base = root / "docs/high-agency"
            expected = (
                "PROJECT.md",
                "product/context.md",
                "design/context.md",
                "design/system.md",
                "design/tokens.md",
                "architecture/overview.md",
                "architecture/stack.md",
                "quality/strategy.md",
                "operations/health.md",
            )
            for relative in expected:
                self.assertTrue((base / relative).is_file(), relative)
            project = base / "PROJECT.md"
            project.write_text("user truth\n")
            second = self.haf.init_project(root)
            self.assertEqual(second, [])
            self.assertEqual(project.read_text(), "user truth\n")

    def test_creates_one_canonical_initiative_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.haf.init_project(root)
            path = self.haf.new_initiative(
                root, "Checkout recovery", track="standard", rigor="high", date="2026-08-11"
            )
            self.assertEqual(path.name, "2026-08-11-checkout-recovery")
            for name in ("MANIFEST.md", "STATE.md"):
                self.assertTrue((path / name).is_file(), name)
            self.assertFalse((path / "product.md").exists())
            self.assertIn("Track: Standard", (path / "MANIFEST.md").read_text())
            self.assertIn("Rigor: High", (path / "MANIFEST.md").read_text())
            with self.assertRaises(FileExistsError):
                self.haf.new_initiative(
                    root, "Checkout recovery", track="standard", rigor="high", date="2026-08-11"
                )


if __name__ == "__main__":
    unittest.main()
