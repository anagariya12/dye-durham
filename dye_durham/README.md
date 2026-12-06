# Name Sorter

Sorts a list of names by **last name**, then by **given names**, prints the result,
and writes it to `sorted-names-list.txt` in the current directory.

Each name has 1 to 3 given names followed by a last name, one name per line:

```
Hunter Uriah Mathew Clarke
Leo Gardner
```

## Usage

Requires Python 3.9+ and nothing else.

```sh
pip install .
name-sorter ./unsorted-names-list.txt
```

Or without installing:

```sh
python -m name_sorter ./unsorted-names-list.txt
```

The sorted names are printed to the screen and written to `sorted-names-list.txt`
in the current directory, replacing that file if it already exists.

## Sorting rules

Names are compared using these rules, in order:

1. **Last name** (the last word on the line).
2. **First given name**, then the **second**, then the **third**.
3. **Shorter name first.** If one person's given names are the same as the start of
   another's, the one with fewer given names comes first
   (`Leo Gardner` comes before `Leo James Gardner`).

Letter case is ignored, so `de Vries` sorts the same as `De Vries`.
The output keeps the original casing. Duplicate names are kept.

Example:

```
Input              Sorted
Zoe Smith          Anna Davis         Davis before Smith        (rule 1)
Adam Lee Smith     Adam Smith         Fewer given names first   (rule 3)
Anna Davis         Adam John Smith    John before Lee           (rule 2)
Adam Smith         Adam Lee Smith
Adam John Smith    Zoe Smith          Adam before Zoe           (rule 2)
```

## Input rules

- One name per line: **1 to 3 given names**, then a **last name**, separated by spaces.
- Extra spaces and blank lines are ignored.
- If a line has no given names or more than 3, the program stops with the line
  number (for example `Line 2: "Cher" must have 1 to 3 given names followed by a last name`).
  It writes no output file in that case.

| Exit code | Meaning                          |
|-----------|----------------------------------|
| 0         | Success                          |
| 1         | Missing file or invalid name     |
| 2         | Wrong number of arguments        |

## Running the tests

```sh
python -m unittest -v
```

The tests also run on every push through GitHub Actions (`.github/workflows/ci.yml`).

## Design

The program reads names, sorts them, and sends them to one or more outputs:

| Module            | Responsibility                                         |
|-------------------|--------------------------------------------------------|
| `name.py`         | `Name` value: parsing, validation and sort order       |
| `sorter.py`       | Sorting a list of names                                |
| `reader.py`       | Reading names from a file                              |
| `outputs.py`      | Writing names to the screen or a file                  |
| `app.py`          | Connecting the reader, sorter and outputs              |
| `__main__.py`     | Command-line arguments, exit codes and error messages  |

`app.run` depends only on the `NameOutput` interface. To add a new destination
(for example JSON or a database), write a class with a `write(names)` method
and pass it in. No existing code needs to change.

## Note

The assessment's example input contains `Vaugh Lewis`, but its expected output
shows `Vaughn Lewis`. The sample file here uses `Vaughn` so the two match.
