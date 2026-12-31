# Architecture

The `lego-block-creator` console script, `main.py` and `__main__.py` all call
`lego_cmd()`. Each invocation handles one command and exits.

## Data flow

1. `lego_cmd()` reads a command. Help, licence and invalid commands need no database.
2. `_inventory()` opens the user's database, ensures the tables exist and
   dispatches to the matching handler in `_COMMANDS`.
3. The handler collects the remaining inputs and validates them. Writes run in
   a transaction. The caller prints confirmation after the commit succeeds.
4. Search handlers read rows in name order and compare case-folded text.
   Characters such as `%` and `_` are literal search terms.

## State and persistence

`~/.lego-block-creator/inventory.sqlite3` contains four tables. Pieces reference
colours and sets reference themes. The piece key is the pair `(name, colour)`.
Set numbers are text keys so `001` and `1` stay distinct. SQLite's `NOCASE`
collation ignores ASCII case when matching keys.

Each stock adjustment uses a single parameterised `UPDATE`. A database check
keeps the quantity an integer at or above zero, including when two processes
adjust the same entry. A row with quantity zero can be restocked.

## Directory layout

```text
.
├── main.py            The entire program: lego_cmd()
├── __main__.py        Enables `python -m`
├── setup.py           Legacy setup metadata
├── pyproject.toml     Console script, metadata and test config
├── Dockerfile         Python 3 base, non-root user
├── requirements.txt   Test dependencies only
├── tests/             Prompt tests and cross-process checks
└── docs/              Source for this site
```

{{ support() }}
