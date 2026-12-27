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
                body = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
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
            self.assertFalse((dest / "arxintera").exists())
            self.assertFalse((dest / "archintera").exists())

    def test_legacy_alias_points_to_installed_workflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            installer.install(dest)
            alias = dest / "archintera" / "SKILL.md"
            target = alias.parent / "../arxintera/SKILL.md"
            self.assertIn("(../arxintera/SKILL.md)", alias.read_text(encoding="utf-8"))
            self.assertIn("name: arxintera\n", target.read_text(encoding="utf-8"))

    def test_old_installation_is_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            legacy = dest / "archintera" / "SKILL.md"
            legacy.parent.mkdir()
            legacy.write_bytes(b"custom legacy workflow")
            with self.assertRaises(FileExistsError):
                installer.install(dest)
            self.assertEqual(legacy.read_bytes(), b"custom legacy workflow")
            self.assertEqual(list(dest.iterdir()), [legacy.parent])

    def test_optional_architecture_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            upstream = base / "architecture"
            for name in installer.ARCHITECTURE:
                source = upstream / "skills" / name
                (source / "references").mkdir(parents=True)
                (source / "SKILL.md").write_text(name, encoding="utf-8")
                (source / "references" / "example.md").write_text("reference", encoding="utf-8")
            dest = base / "destination"
            installer.install(dest, upstream)
            self.assertEqual(set(p.name for p in dest.iterdir()),
                             set(installer.SKILLS + installer.ARCHITECTURE))
            for name in installer.ARCHITECTURE:
                self.assertTrue((dest / name / "references" / "example.md").is_file())

    def test_missing_specialist_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "destination"
            with self.assertRaises(FileNotFoundError):
                installer.install(dest, Path(tmp) / "missing")
            self.assertFalse(dest.exists())

if __name__ == "__main__":
    unittest.main()
