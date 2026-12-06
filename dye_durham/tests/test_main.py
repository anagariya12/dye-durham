"""End-to-end tests that run the command exactly as a user would."""

import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

from name_sorter.__main__ import main

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_INPUT = PROJECT_ROOT / "unsorted-names-list.txt"

EXPECTED_SORTED_NAMES = """\
Marin Alvarez
Adonis Julius Archer
Beau Tristan Bentley
Hunter Uriah Mathew Clarke
Leo Gardner
Vaughn Lewis
London Lindsey
Mikayla Lopez
Janet Parsons
Frankie Conner Ritter
Shelby Nathan Yoder
"""


class MainTests(unittest.TestCase):
    def setUp(self):
        # Run inside an empty folder so the output file lands somewhere disposable.
        self.directory = tempfile.TemporaryDirectory()
        self.original_directory = os.getcwd()
        os.chdir(self.directory.name)

    def tearDown(self):
        os.chdir(self.original_directory)
        self.directory.cleanup()

    def run_main(self, *args):
        stdout, stderr = StringIO(), StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            exit_code = main(list(args))
        return exit_code, stdout.getvalue(), stderr.getvalue()

    def test_prints_the_sorted_names(self):
        exit_code, stdout, _ = self.run_main(str(SAMPLE_INPUT))

        self.assertEqual(exit_code, 0)
        self.assertEqual(stdout, EXPECTED_SORTED_NAMES)

    def test_writes_the_sorted_names_to_the_working_directory(self):
        self.run_main(str(SAMPLE_INPUT))

        self.assertEqual(Path("sorted-names-list.txt").read_text(), EXPECTED_SORTED_NAMES)

    def test_shows_usage_when_no_file_is_given(self):
        exit_code, _, stderr = self.run_main()

        self.assertEqual(exit_code, 2)
        self.assertIn("Usage", stderr)

    def test_reports_a_missing_input_file(self):
        exit_code, _, stderr = self.run_main("missing.txt")

        self.assertEqual(exit_code, 1)
        self.assertIn("Error", stderr)

    def test_writes_no_output_file_when_a_name_is_invalid(self):
        Path("bad.txt").write_text("Janet Parsons\nCher\n")

        exit_code, _, stderr = self.run_main("bad.txt")

        self.assertEqual(exit_code, 1)
        self.assertIn("Line 2", stderr)
        self.assertFalse(Path("sorted-names-list.txt").exists())
