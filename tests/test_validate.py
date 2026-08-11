import importlib.util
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


if __name__ == "__main__":
    unittest.main()
