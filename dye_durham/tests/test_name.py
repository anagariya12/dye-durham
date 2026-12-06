import unittest

from name_sorter.name import Name


class ParseTests(unittest.TestCase):
    def test_last_word_is_the_last_name(self):
        name = Name.parse("Hunter Uriah Mathew Clarke")

        self.assertEqual(name.given_names, ("Hunter", "Uriah", "Mathew"))
        self.assertEqual(name.last_name, "Clarke")

    def test_accepts_one_given_name(self):
        self.assertEqual(Name.parse("Leo Gardner").given_names, ("Leo",))

    def test_ignores_extra_whitespace(self):
        self.assertEqual(Name.parse("  Leo   Gardner \t"), Name(("Leo",), "Gardner"))

    def test_rejects_a_name_without_given_names(self):
        with self.assertRaises(ValueError):
            Name.parse("Gardner")

    def test_rejects_more_than_three_given_names(self):
        with self.assertRaises(ValueError):
            Name.parse("One Two Three Four Gardner")

    def test_rejects_empty_text(self):
        with self.assertRaises(ValueError):
            Name.parse("   ")


class FormatTests(unittest.TestCase):
    def test_prints_given_names_then_last_name(self):
        self.assertEqual(str(Name(("Adonis", "Julius"), "Archer")), "Adonis Julius Archer")
