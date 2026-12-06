import sys
from pathlib import Path
from typing import Optional, Protocol, Sequence, TextIO

from .name import Name


class NameOutput(Protocol):
    """Somewhere the sorted names can be sent, such as the screen or a file."""

    def write(self, names: Sequence[Name]) -> None: ...


class ConsoleOutput:
    """Prints names to the screen, one per line."""

    def __init__(self, stream: Optional[TextIO] = None):
        self._stream = stream or sys.stdout

    def write(self, names: Sequence[Name]) -> None:
        for name in names:
            print(name, file=self._stream)


class FileOutput:
    """Writes names to a text file, one per line, replacing anything already there."""

    def __init__(self, path: Path):
        self._path = path

    def write(self, names: Sequence[Name]) -> None:
        lines = "".join(f"{name}\n" for name in names)
        self._path.write_text(lines, encoding="utf-8")
