import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class TestWifi99(unittest.TestCase):
    def test_entry_within_limit(self):
        self.assertEqual(main.validate(main.ENTRY), main.ENTRY)
        self.assertLessEqual(len(main.ENTRY), 180)

    def test_validate_rejects_bad_input(self):
        for bad in ("", "   ", " padded ", "two\nlines", "x" * 181):
            with self.assertRaises(ValueError):
                main.validate(bad)
        with self.assertRaises(TypeError):
            main.validate(None)

    def test_main_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                main.main()
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, main.ENTRY + "\n")


if __name__ == "__main__":
    unittest.main()
