[![Python Tests](https://github.com/Nnegar/import_toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/Nnegar/import_toolkit/actions/workflows/tests.yml)

Client user lists usually arrive as CSV files with formatting errors, duplicate rows,
conflicting data and their own column names. Imported as-is, they create wrong users
with wrong permissions. This toolkit checks a file before import and reports every
problem with the line number where it happens, so it can be fixed at the source.

## What it does

| Step | What happens | In the CLI today |
|---|---|---|
| Validate | Cleans each row (trims spaces, lowercases emails and roles) and checks it: valid email, known role, required names. Invalid rows are reported with their file line number. | Yes |
| Deduplicate | Same email, same data: kept once. Same email, different data: a conflict, so neither row is imported and the report names the differing fields. | Yes |
| Report | Writes every rejected row to `errors.csv` (line, reason), sorted by line. | Yes |
| Map columns | Renames client headers to the target fields from a mapping config. Reports unmapped columns, missing required fields (stops) and missing optional fields (warns). | Module, not yet wired in |
| Merge groups | Joins a separate groups file to the users by email. Reports users without a group, conflicting groups and emails that are not users. | Module, not yet wired in |
| Store | Writes validated users to SQLite with email as the primary key. | Module, not yet wired in |

## Run it

Requires Python 3.12.

    git clone https://github.com/Nnegar/import_toolkit.git
    cd import_toolkit
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-dev.txt

    python -m toolkit samples/users.csv
    # Valid: 1, invalid: 1, duplicates: 3, conflicts: 3
    # There are conflicts or errors

Rejected rows go to `errors.csv`. Use `--out path.csv` to write them somewhere else.

| Exit code | Meaning |
|---|---|
| 0 | Every row can be imported (exact duplicates are fine) |
| 1 | At least one invalid or conflicting row |
| 2 | Usage error, for example the input file argument is missing |
| 3 | Input file not found |

## Tests

    python -m pytest

24 tests with pytest, covering the readers, deduplication, the error report, the CLI
(including a test that runs the real program and checks its exit code), column mapping,
the group merge and the SQLite store. GitHub Actions runs them on every push and pull request.

## Design decisions

- **Conflicts are not imported.** When the same email appears with different data (for example
  admin in one row and viewer in another), picking one would silently give someone the wrong
  permissions. Both rows are reported instead, with the fields that differ.
- **Every error has a file line number.** The report is read by whoever has to fix the file,
  so it has to point to the exact line. A bug where line numbers shifted after a blank line
  was found and fixed, and is now covered by a test.
- **Two readers, one set of rules.** The file can be read with the csv module or with pandas.
  Both use the same row-cleaning function, and a parity test checks they return the same
  result. Because parity alone would copy a shared bug, the tests also check exact,
  hand-checked values.

## Status

Done: the modules above, each with tests, and CI on every push.
In progress: wiring mapping, merge and SQLite into the CLI, safe re-imports (the same file
twice changes nothing), and sending records to a REST API.

All sample data is synthetic.