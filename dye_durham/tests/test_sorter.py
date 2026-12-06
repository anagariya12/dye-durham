import unittest

from name_sorter.name import Name
from name_sorter.sorter import sort_names


def sort(*lines):
    """Sorts plain-text names and returns them as plain text, to keep tests readable."""
    return [str(name) for name in sort_names(Name.parse(line) for line in lines)]


class SortNamesTests(unittest.TestCase):
    def test_orders_by_last_name_first(self):
        self.assertEqual(
            sort("Janet Parsons", "Marin Alvarez", "Leo Gardner"),
            ["Marin Alvarez", "Leo Gardner", "Janet Parsons"],
        )

    def test_orders_by_given_names_when_last_names_match(self):
        self.assertEqual(
            sort("Zoe Smith", "Adam Smith"),
            ["Adam Smith", "Zoe Smith"],
        )

    def test_compares_each_given_name_in_turn(self):
        self.assertEqual(
            sort("Adam Lee Smith", "Adam John Smith"),
            ["Adam John Smith", "Adam Lee Smith"],
        )

    def test_puts_fewer_given_names_first_when_the_rest_match(self):
        self.assertEqual(
            sort("Adam John Smith", "Adam Smith"),
            ["Adam Smith", "Adam John Smith"],
        )

    def test_ignores_letter_case(self):
        self.assertEqual(
            sort("Anna de Vries", "Anna Davis"),
            ["Anna Davis", "Anna de Vries"],
        )

    def test_keeps_duplicate_names(self):
        self.assertEqual(sort("Leo Gardner", "Leo Gardner"), ["Leo Gardner", "Leo Gardner"])

    def test_returns_empty_list_for_no_names(self):
        self.assertEqual(sort(), [])
