"""
LEGO Block Creator
Copyright (C) 2016-2026 @willtheorangeguy
"""

import sqlite3
from contextlib import closing
from pathlib import Path

_SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS colours (name TEXT PRIMARY KEY COLLATE NOCASE);
CREATE TABLE IF NOT EXISTS themes (name TEXT PRIMARY KEY COLLATE NOCASE);
CREATE TABLE IF NOT EXISTS pieces (
    name TEXT NOT NULL COLLATE NOCASE,
    colour TEXT NOT NULL COLLATE NOCASE REFERENCES colours(name),
    quantity INTEGER NOT NULL CHECK (typeof(quantity) = 'integer' AND quantity >= 0),
    PRIMARY KEY (name, colour)
);
CREATE TABLE IF NOT EXISTS sets (
    name TEXT NOT NULL,
    number TEXT PRIMARY KEY COLLATE NOCASE,
    theme TEXT NOT NULL COLLATE NOCASE REFERENCES themes(name),
    pieces INTEGER NOT NULL CHECK (pieces > 0),
    quantity INTEGER NOT NULL CHECK (typeof(quantity) = 'integer' AND quantity >= 0)
);
"""

# Command -> (prompt, result column). Searches use literal substrings.
_FILTERS = {
    "sortparts-name": ("Please enter a brick name: ", 0),
    "sortparts-colour": ("Please enter a brick colour: ", 1),
    "sortparts-color": ("Please enter a brick color: ", 1),
    "sortsets-name": ("Please enter a set name (NOT number): ", 0),
    "sortsets-number": ("Please enter a set number (NOT name): ", 1),
    "sortsets-theme": ("Please enter a set theme: ", 2),
}


def _text(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError("Please enter a non-empty value.")
    return value


def _count(prompt):
    value = _text(prompt)
    if not value.isdecimal() or len(value) > 19 or not 0 < int(value) <= 2**63 - 1:
        raise ValueError("Enter a positive whole number up to 9223372036854775807.")
    return int(value)


def _new_category(db, command):
    category = command[3:]
    name = _text(f"Name the {category} you would like to add: ")
    query = (
        "INSERT OR IGNORE INTO themes VALUES (?)"
        if category == "theme"
        else "INSERT OR IGNORE INTO colours VALUES (?)"
    )
    if not db.execute(query, (name,)).rowcount:
        raise ValueError(f"{category.capitalize()} already exists.")
    return f"Created {category}: {name}"


def _new_piece(db, _command):
    name = _text("Name the piece you would like to add: ")
    colour = _text('Piece colour (create it first with "newcolour"): ')
    quantity = _count("How many of that would you like to add? ")
    row = db.execute("SELECT name FROM colours WHERE name = ?", (colour,)).fetchone()
    if not row:
        raise ValueError("Unknown colour. Run newcolour first.")
    if not db.execute(
        "INSERT OR IGNORE INTO pieces (name, colour, quantity) VALUES (?, ?, ?)",
        (name, row[0], quantity),
    ).rowcount:
        raise ValueError("Piece already exists. Use addpiece to increase its quantity.")
    return f"Created piece: {name} | {row[0]} | {quantity}"


def _new_set(db, _command):
    name = _text("Name the set you would like to add: ")
    number = _text("What is the set number for the set you would like to add? ")
    theme = _text('Set theme (create it first with "newtheme"): ')
    pieces = _count("How many pieces are there in this set? ")
    quantity = _count("How many of this set would you like to add? ")
    row = db.execute("SELECT name FROM themes WHERE name = ?", (theme,)).fetchone()
    if not row:
        raise ValueError("Unknown theme. Run newtheme first.")
    if not db.execute(
        "INSERT OR IGNORE INTO sets (name, number, theme, pieces, quantity) "
        "VALUES (?, ?, ?, ?, ?)",
        (name, number, row[0], pieces, quantity),
    ).rowcount:
        raise ValueError(
            "Set number already exists. Use addset to increase its quantity."
        )
    return f"Created set: {name} | {number} | {row[0]} | {pieces} | {quantity}"


def _adjust(db, command):
    adding = command.startswith("add")
    action = "add" if adding else "remove"
    if command.endswith("piece"):
        verb = "add to" if adding else "remove"
        name = _text(f"What is the name of the piece that you would like to {verb}? ")
        colour = _text("What is the piece colour? ")
        count = _count(f"How many of that piece do you want to {action}? ")
        query = (
            "UPDATE pieces SET quantity = quantity + ? WHERE name = ? AND colour = ?"
        )
        key = (name, colour)
    else:
        number = _text(
            f"What is the set number of the set that you would like to {action}? "
        )
        count = _count(f"How many of that set do you want to {action}? ")
        query = "UPDATE sets SET quantity = quantity + ? WHERE number = ?"
        key = (number,)

    # A single UPDATE and the table constraint protect concurrent adjustments.
    try:
        updated = db.execute(query, (count if adding else -count, *key))
    except sqlite3.IntegrityError as error:
        message = "Quantity too large." if adding else "Insufficient stock."
        raise ValueError(message) from error
    if not updated.rowcount:
        raise ValueError("No matching inventory entry.")
    return f"{'Added' if adding else 'Removed'} {count}: {' | '.join(key)}"


def _search(db, command):
    term, column = "", 0
    if command in _FILTERS:
        prompt, column = _FILTERS[command]
        term = _text(prompt).casefold()
    if command.startswith("sortparts-"):
        heading = "Piece | Colour | Quantity"
        query = "SELECT name, colour, quantity FROM pieces ORDER BY name, colour"
    else:
        heading = "Set | Number | Theme | Pieces | Quantity"
        query = (
            "SELECT name, number, theme, pieces, quantity FROM sets "
            "ORDER BY name COLLATE NOCASE, number"
        )
    rows = [
        " | ".join(map(str, row))
        for row in db.execute(query)
        if term in row[column].casefold()
    ]
    return "\n".join([heading, *rows]) if rows else "No matches."


_COMMANDS = {
    "newpiece": _new_piece,
    "newset": _new_set,
    "newcolour": _new_category,
    "newcolor": _new_category,
    "newtheme": _new_category,
    "addpiece": _adjust,
    "removepiece": _adjust,
    "addset": _adjust,
    "removeset": _adjust,
    "sortparts-all": _search,
    "sortsets-all": _search,
    **dict.fromkeys(_FILTERS, _search),
}


def _inventory(command):
    folder = Path.home() / ".lego-block-creator"
    folder.mkdir(exist_ok=True)
    with closing(sqlite3.connect(folder / "inventory.sqlite3")) as db:
        db.executescript(_SCHEMA)
        with db:
            return _COMMANDS[command](db, command)


def lego_cmd():
    """Read and execute one command, reporting writes only after commit."""
    command = input("LEGO CMD: ")
    if command in _COMMANDS:
        try:
            print(_inventory(command))
        except ValueError as error:
            print(error)
        except (OSError, sqlite3.Error) as error:
            print(f"Cannot access inventory: {error}")
    elif command == "help":
        print(
            "You have entered the help area! Here is a list of commands for your reference:"
        )
        print("newpiece - creates a new piece in the database.")
        print("newcolour/newcolor - creates a new colour in the database.")
        print("addpiece - adds a quantity of your selected piece to the database.")
        print("removepiece - \
                removes a quantity of your selected piece from the database.")
        print(
            "sortparts-all - \
                prints all pieces and their respective colours and quantities to the screen."
        )
        print("sortparts-name - \
                prints all pieces related to the search query entered, \
                    as well as their respective colours and quantities to the screen.")
        print("sortparts-colour/sortparts-color - \
                prints all pieces in that colour, \
                    as well as their respective names and quantities.")
        print("newset - creates a new set in the database.")
        print("newtheme - creates a new theme in the database. ")
        print("addset - adds a quantity of your selected set to the database.")
        print("removeset - \
              removes a quantity of your selected set from the database.")
        print("sortsets-all - \
                prints all sets and their respective set numbers, \
                    themes, piece count and quantity to the screen.")
        print("sortsets-name - \
                prints all the sets related to the set name entered, \
                    as well as their respective set numbers, \
                        themes, piece count and quantity to the screen.")
        print("sortsets-number - \
                prints all the sets related to the set number entered, \
                    as well as their respective set names, \
                        themes, piece count and quantity to the screen.")
        print("sortsets-theme - \
                prints all the sets related to the set theme entered, \
                    as well as their respective set names, \
                        numbers, piece count and quantity to the screen.")
        print('copyright/license"- \
                prints license and copyright information \
                    and opens the license in default text editor.')
        print("help - prints this help text")

    elif command in ("copyright", "license"):  # the 'copyright command'
        print(
            "Copyright (C) 2018-2023 Dog Face Development Co. \
                \nUse is subject to the terms and conditions outlined in the LICENSE.md document."
        )  # copyright info

    else:
        print(
            'Sorry, try again! \nType "help" for a list of commands.'
        )  # helpful error message


if __name__ == "__main__":
    lego_cmd()
