import importlib.util
import tempfile
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("configure", root / "scripts/configure.py")
configure = importlib.util.module_from_spec(spec)
spec.loader.exec_module(configure)


class ConfigurationTests(unittest.TestCase):
    def test_generates_account_specific_sources(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "generated"
            self.assertEqual(configure.generate("demouser", "demouser2", out), 77)
            build = (out / "src/BLDOFF.CLLE").read_text()
            self.assertIn("CHGCURLIB  CURLIB(DEMOUSER2)", build)
            self.assertIn("/home/DEMOUSER/office/", build)
            self.assertIn("GO DEMOUSER2/OFFICE", build)
            self.assertNotIn("GRTOBJAUT", build)
            self.assertNotIn("CRTLIB", build)
            self.assertNotIn("DLTF", build)
            self.assertNotIn("@LIB@", build)
            self.assertNotIn("@IFS@", build)
            commands = (out / "INSTALL.txt").read_text()
            self.assertIn("sftp -P 2222 DEMOUSER@pub400.com", commands)
            self.assertNotIn("@USER@", commands)
            for name in ("OVADM.RPGLE", "OVUSRM.RPGLE", "OVREMD.RPGLE"):
                self.assertFalse((out / "src" / name).exists())
            with self.assertRaises(FileExistsError):
                configure.generate("DEMOUSER", "DEMOUSER2", out)

    def test_rejects_invalid_targets(self):
        for user, lib in [("DEMOUSER", "QSYS"), ("foo/bar", "FOOBAR2"),
                          ("DEMOUSER", "OTHER2"), ("DEMOUSER", "DEMOUSER123")]:
            with self.subTest(user=user, lib=lib):
                with self.assertRaises(ValueError):
                    configure.validate(user.upper(), lib)


if __name__ == "__main__":
    unittest.main()
