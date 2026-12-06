from pathlib import Path
from typing import List

from .name import Name


class InvalidNameError(ValueError):
    """Raised when a line in the input file is not a valid name."""

    def __init__(self, line_number: int, reason: str):
        super().__init__(f"Line {line_number}: {reason}")


def read_names(path: Path) -> List[Name]:
    """Reads one name per line from a text file, skipping blank lines."""
    names = []
    lines = path.read_text(encoding="utf-8").splitlines()

    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            names.append(Name.parse(line))
        except ValueError as error:
            raise InvalidNameError(line_number, str(error)) from error

    return names
