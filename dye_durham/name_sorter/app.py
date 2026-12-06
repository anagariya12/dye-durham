from pathlib import Path
from typing import Iterable

from .outputs import NameOutput
from .reader import read_names
from .sorter import sort_names


def run(input_path: Path, outputs: Iterable[NameOutput]) -> None:
    """Reads names from the input file, sorts them and sends them to every output."""
    sorted_names = sort_names(read_names(input_path))
    for output in outputs:
        output.write(sorted_names)
