from dataclasses import dataclass
from typing import Tuple

MIN_GIVEN_NAMES = 1
MAX_GIVEN_NAMES = 3


@dataclass(frozen=True)
class Name:
    """A person's name: one to three given names followed by a last name."""

    given_names: Tuple[str, ...]
    last_name: str

    @classmethod
    def parse(cls, text: str) -> "Name":
        """Builds a Name from text such as "Hunter Uriah Mathew Clarke".

        The last word is the last name; every word before it is a given name.
        """
        words = text.split()
        given_name_count = len(words) - 1

        if not MIN_GIVEN_NAMES <= given_name_count <= MAX_GIVEN_NAMES:
            raise ValueError(
                f'"{text.strip()}" must have {MIN_GIVEN_NAMES} to {MAX_GIVEN_NAMES} '
                "given names followed by a last name"
            )
        return cls(given_names=tuple(words[:-1]), last_name=words[-1])

    @property
    def sort_key(self) -> Tuple[str, Tuple[str, ...]]:
        """Orders by last name, then by each given name in turn, ignoring case."""
        return (
            self.last_name.casefold(),
            tuple(given.casefold() for given in self.given_names),
        )

    def __str__(self) -> str:
        return " ".join((*self.given_names, self.last_name))
