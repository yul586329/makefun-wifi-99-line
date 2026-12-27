import os, subprocess, sys, tempfile, unittest
from pathlib import Path
import main

class EntryTest(unittest.TestCase):
    def test_shape(self):
        main.validate(main.ENTRY)
        self.assertLessEqual(len(main.ENTRY), main.LIMIT)
        self.assertNotIn("\n", main.ENTRY)

    def test_writes_entry(self):
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": d}
            r = subprocess.run([sys.executable, "-P", "-s", "main.py"],
                               check=True, capture_output=True, text=True, env=env)
            self.assertEqual(r.stdout, main.ENTRY + "\n")
            self.assertEqual((Path(d) / "entry.txt").read_text(encoding="utf-8"),
                             main.ENTRY + "\n")

if __name__ == "__main__":
    unittest.main()
