import tempfile
import unittest
from pathlib import Path

from name_sorter.name import Name
from name_sorter.reader import InvalidNameError, read_names


class ReadNamesTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.path = Path(self.directory.name) / "names.txt"

    def tearDown(self):
        self.directory.cleanup()

    def test_reads_one_name_per_line(self):
        self.path.write_text("Janet Parsons\nAdonis Julius Archer\n")

        self.assertEqual(
            read_names(self.path),
            [Name(("Janet",), "Parsons"), Name(("Adonis", "Julius"), "Archer")],
        )

    def test_skips_blank_lines(self):
        self.path.write_text("\nJanet Parsons\n   \n")

        self.assertEqual(read_names(self.path), [Name(("Janet",), "Parsons")])

    def test_reports_the_line_number_of_an_invalid_name(self):
        self.path.write_text("Janet Parsons\nCher\n")

        with self.assertRaisesRegex(InvalidNameError, "Line 2"):
            read_names(self.path)

    def test_raises_when_the_file_does_not_exist(self):
        with self.assertRaises(FileNotFoundError):
            read_names(self.path)
