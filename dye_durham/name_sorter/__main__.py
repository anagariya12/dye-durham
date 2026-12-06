"""Command-line entry point: name-sorter ./unsorted-names-list.txt"""

import sys
from pathlib import Path
from typing import List, Optional

from .app import run
from .outputs import ConsoleOutput, FileOutput
from .reader import InvalidNameError

SORTED_NAMES_FILE = Path("sorted-names-list.txt")
USAGE = "Usage: name-sorter <path-to-unsorted-names-file>"


def main(args: Optional[List[str]] = None) -> int:
    args = sys.argv[1:] if args is None else args
    if len(args) != 1:
        print(USAGE, file=sys.stderr)
        return 2

    try:
        run(Path(args[0]), outputs=[ConsoleOutput(), FileOutput(SORTED_NAMES_FILE)])
    except (OSError, InvalidNameError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
