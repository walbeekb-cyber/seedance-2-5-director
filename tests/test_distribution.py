import hashlib
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_structure import validate, NAME, REQUIRED, MODULES
from build_distribution import build

class DistributionTests(unittest.TestCase):
    def test_structure(self):
        self.assertEqual(validate(ROOT), [])
    def test_missing_reference_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / NAME
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__", ".venv"))
            (root / "references" / "REPAIR.md").unlink()
            self.assertTrue(validate(root))
    def test_invalid_yaml_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / NAME
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__", ".venv"))
            p = root / "SKILL.md"
            p.write_text(p.read_text(encoding="utf-8").replace("name: seedance-2-5-director", "name: ["), encoding="utf-8")
            self.assertTrue(validate(root))
    def test_packaging(self):
        with tempfile.TemporaryDirectory() as d:
            outputs = build(ROOT, Path(d))
            hashes = [hashlib.sha256(p.read_bytes()).hexdigest() for p in outputs]
            for i, p in enumerate(outputs):
                with zipfile.ZipFile(p) as z:
                    prefix = "" if i == 0 else NAME + "/"
                    self.assertIn(prefix + "SKILL.md", z.namelist())
                    self.assertIn(prefix + "LICENSE", z.namelist())
                    expected = REQUIRED | {"references/" + n + ".md" for n in MODULES}
                    self.assertEqual(set(z.namelist()), {prefix + path for path in expected})
                    self.assertFalse(any("scripts/" in n or ".github/" in n or "tests/" in n for n in z.namelist()))
                    self.assertIsNone(z.testzip())
            self.assertEqual(hashes, [hashlib.sha256(p.read_bytes()).hexdigest() for p in build(ROOT, Path(d))])

if __name__ == "__main__":
    unittest.main()
