import io
import tempfile
import unittest
from pathlib import Path

from name_sorter.name import Name
from name_sorter.outputs import ConsoleOutput, FileOutput

NAMES = [Name(("Marin",), "Alvarez"), Name(("Adonis", "Julius"), "Archer")]


class ConsoleOutputTests(unittest.TestCase):
    def test_prints_one_name_per_line(self):
        stream = io.StringIO()

        ConsoleOutput(stream).write(NAMES)

        self.assertEqual(stream.getvalue(), "Marin Alvarez\nAdonis Julius Archer\n")


class FileOutputTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.path = Path(self.directory.name) / "sorted.txt"

    def tearDown(self):
        self.directory.cleanup()

    def test_writes_one_name_per_line(self):
        FileOutput(self.path).write(NAMES)

        self.assertEqual(self.path.read_text(), "Marin Alvarez\nAdonis Julius Archer\n")

    def test_overwrites_an_existing_file(self):
        self.path.write_text("old content\n")

        FileOutput(self.path).write(NAMES[:1])

        self.assertEqual(self.path.read_text(), "Marin Alvarez\n")
