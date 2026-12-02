import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("installer", ROOT / "scripts" / "install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

class SkillsTest(unittest.TestCase):
    def test_manifests(self):
        for name in installer.SKILLS:
            with self.subTest(name=name):
                body = (ROOT / "skills" / name / "SKILL.md").read_text()
                self.assertTrue(body.startswith("---\n"))
                header = body.split("---", 2)[1]
                self.assertIn("name: " + name + "\n", header)
                self.assertIn("description: ", header)
    def test_install_and_refuse_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            installer.install(dest)
            for name in installer.SKILLS:
                self.assertEqual((dest / name / "SKILL.md").read_bytes(),
                                 (ROOT / "skills" / name / "SKILL.md").read_bytes())
            with self.assertRaises(FileExistsError):
                installer.install(dest)
    def test_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            (dest / "design-critique").mkdir()
            with self.assertRaises(FileExistsError):
                installer.install(dest)
            self.assertFalse((dest / "archintera").exists())

if __name__ == "__main__":
    unittest.main()
