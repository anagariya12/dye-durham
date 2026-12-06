from typing import Iterable, List

from .name import Name


def sort_names(names: Iterable[Name]) -> List[Name]:
    """Returns the names ordered by last name, then by given names."""
    return sorted(names, key=lambda name: name.sort_key)
