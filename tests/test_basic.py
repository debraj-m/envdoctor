import tempfile
import unittest
from pathlib import Path

from envdoctor.cli import check, command_info


class EnvDoctorTests(unittest.TestCase):
    def test_check_includes_python_and_ok(self):
        report = check(commands=["python3"])

        self.assertIn("python", report)
        self.assertIn("ok", report)

    def test_missing_file_is_reported(self):
        report = check(files=["definitely-missing-file"])

        self.assertIn("definitely-missing-file", report["missing_files"])

    def test_existing_file_is_not_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "README.md"
            path.write_text("# Demo\n", encoding="utf-8")

            report = check(files=[str(path)])

            self.assertEqual(report["missing_files"], [])

    def test_command_info(self):
        self.assertTrue(command_info("python3")["found"])


if __name__ == "__main__":
    unittest.main()
