#!/usr/bin/env python3
"""Gate tests: one line, 1-120 chars, non-blank, written where expected."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

REPO = Path(__file__).resolve().parent


class TestExcuseGate(unittest.TestCase):
    def test_excuse_is_one_line_within_limit(self):
        self.assertNotIn("\n", main.EXCUSE)
        self.assertGreaterEqual(len(main.EXCUSE), 1)
        self.assertLessEqual(len(main.EXCUSE), 120)
        self.assertTrue(main.EXCUSE.strip())

    def test_program_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, str(REPO / "main.py")],
                check=True,
                env=env,
                capture_output=True,
                text=True,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            lines = written.splitlines()
            self.assertEqual(len(lines), 1)
            self.assertEqual(lines[0], main.EXCUSE)
            self.assertTrue(1 <= len(lines[0]) <= 120)


if __name__ == "__main__":
    unittest.main()
