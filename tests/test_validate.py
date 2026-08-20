import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ValidationTests(unittest.TestCase):
    def test_repository_validator_passes(self):
        path = ROOT / "scripts/validate.py"
        spec = importlib.util.spec_from_file_location("haf_validate", path)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader
        spec.loader.exec_module(module)
        self.assertEqual(module.validate(ROOT), [])

    def test_validator_rejects_machine_specific_path_in_script(self):
        path = ROOT / "scripts/validate.py"
        spec = importlib.util.spec_from_file_location("haf_validate", path)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as tmp:
            copied_root = Path(tmp) / "haf"
            shutil.copytree(ROOT, copied_root)
            (copied_root / "scripts/haf.py").write_text(
                f"# {Path.home().resolve()}/machine-specific-path\n"
            )

            errors = module.validate(copied_root)

            self.assertTrue(
                any("machine-specific path in runtime file" in error for error in errors),
                errors,
            )


if __name__ == "__main__":
    unittest.main()
