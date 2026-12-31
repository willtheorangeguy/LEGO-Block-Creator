# Getting started

By the end of this page you will have LEGO Block Creator installed, a piece and
a set in your inventory, and both listed back to you.

## Prerequisites

| Requirement | Minimum version | Check with |
|---|---|---|
| Python | 3.9 | `python --version` |
| pip | any | `pip --version` |

Nothing else. The program has no runtime dependencies.

## Install

```bash
pip install lego-block-creator
```

Docker and source installs are covered in [Installation](installation.md).

## First run

1. Start the program.

    ```bash
    lego-block-creator
    ```

    ```text
    LEGO CMD:
    ```

    The program exits after each command. Start it again for every
    `LEGO CMD:` prompt below.

2. Add a colour. Every piece must reference a colour that already exists, so
    this comes first.

    ```text
    LEGO CMD: newcolour
    Name the colour you would like to add: Bright Red
    ```

3. Add a piece, giving the colour you just created.

    ```text
    LEGO CMD: newpiece
    Name the piece you would like to add: 2x4 Brick
    Piece colour (create it first with "newcolour"): Bright Red
    How many of that would you like to add? 12
    ```

4. List everything you have entered.

    ```text
    LEGO CMD: sortparts-all
    Piece | Colour | Quantity
    2x4 Brick | Bright Red | 12
    ```

5. Add a theme, then a set that belongs to it.

    ```text
    LEGO CMD: newtheme
    Name the theme you would like to add: City

    LEGO CMD: newset
    Name the set you would like to add: Fire Station
    What is the set number for the set you would like to add? 001-2
    Set theme (create it first with "newtheme"): City
    How many pieces are there in this set? 120
    How many of this set would you like to add? 2

    LEGO CMD: sortsets-all
    Set | Number | Theme | Pieces | Quantity
    Fire Station | 001-2 | City | 120 | 2
    ```

6. Ask for help at any time to see every command.

    ```text
    LEGO CMD: help
    ```

## What just happened

The program saved your entries to `~/.lego-block-creator/inventory.sqlite3`.
Try `removepiece` with `2x4 Brick`, `Bright Red` and `1`. Run `sortparts-all`
again and the quantity should read `11`.

## Next steps

- [Commands](api.md) — every command, with the prompts each one asks
- [Installation](installation.md) — Docker and source installs
- [Architecture](architecture.md) — how the CLI is put together

{{ support() }}
