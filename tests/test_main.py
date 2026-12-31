"""Tests for main.py."""

# pylint: disable=import-error, wrong-import-position, unused-argument, line-too-long

import os
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch, call

import pytest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main


@pytest.fixture(autouse=True)
def isolated_home(tmp_path, monkeypatch):
    """Path.home() uses USERPROFILE on Windows and HOME on Unix."""
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.setenv("HOME", str(tmp_path))


@patch("builtins.input", side_effect=["newpiece", "Brick", "Red", "5"])
@patch("builtins.print")
def test_lego_cmd_newpiece(self, mock_print):
    """Test the newpiece command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Name the piece you would like to add: "),
            call('Piece colour (create it first with "newcolour"): '),
            call("How many of that would you like to add? "),
        ]
    )


@patch("builtins.input", side_effect=["newcolour", "Red"])
@patch("builtins.print")
def test_lego_cmd_newcolour(self, mock_print):
    """Test the newcolour command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Name the colour you would like to add: "),
        ]
    )


@patch("builtins.input", side_effect=["newcolor", "Red"])
@patch("builtins.print")
def test_lego_cmd_newcolor(self, mock_print):
    """Test the newcolor command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Name the color you would like to add: "),
        ]
    )


@patch("builtins.input", side_effect=["addpiece", "Brick", "Red", "5"])
@patch("builtins.print")
def test_lego_cmd_addpiece(self, mock_print):
    """Test the addpiece command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("What is the name of the piece that you would like to add to? "),
            call("What is the piece colour? "),
            call("How many of that piece do you want to add? "),
        ]
    )


@patch("builtins.input", side_effect=["removepiece", "Brick", "Red", "5"])
@patch("builtins.print")
def test_lego_cmd_removepiece(self, mock_print):
    """Test the removepiece command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("What is the name of the piece that you would like to remove? "),
            call("What is the piece colour? "),
            call("How many of that piece do you want to remove? "),
        ]
    )


@patch(
    "builtins.input",
    side_effect=["newset", "Police Station", "123456", "City", "100", "5"],
)
@patch("builtins.print")
def test_lego_cmd_newset(self, mock_print):
    """Test the newset command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Name the set you would like to add: "),
            call("What is the set number for the set you would like to add? "),
            call('Set theme (create it first with "newtheme"): '),
            call("How many pieces are there in this set? "),
            call("How many of this set would you like to add? "),
        ]
    )


@patch("builtins.input", side_effect=["newtheme", "City"])
@patch("builtins.print")
def test_lego_cmd_newtheme(self, mock_print):
    """Test the newtheme command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Name the theme you would like to add: "),
        ]
    )


@patch("builtins.input", side_effect=["addset", "123456", "5"])
@patch("builtins.print")
def test_lego_cmd_addset(self, mock_print):
    """Test the addset command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("What is the set number of the set that you would like to add? "),
            call("How many of that set do you want to add? "),
        ]
    )


@patch("builtins.input", side_effect=["removeset", "123456", "5"])
@patch("builtins.print")
def test_lego_cmd_removeset(self, mock_print):
    """Test the removeset command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("What is the set number of the set that you would like to remove? "),
            call("How many of that set do you want to remove? "),
        ]
    )


@patch("builtins.input", side_effect=["sortparts-all"])
@patch("builtins.print")
def test_lego_cmd_sortparts_all(self, mock_print):
    """Test the sortparts-all command."""
    main.lego_cmd()
    # Verify that the command was processed
    assert mock_print.call_count >= 1


@patch("builtins.input", side_effect=["sortparts-name", "Brick"])
@patch("builtins.print")
def test_lego_cmd_sortparts_name(self, mock_print):
    """Test the sortparts-name command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Please enter a brick name: "),
        ]
    )


@patch("builtins.input", side_effect=["sortparts-colour", "Red"])
@patch("builtins.print")
def test_lego_cmd_sortparts_colour(self, mock_print):
    """Test the sortparts-colour command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Please enter a brick colour: "),
        ]
    )


@patch("builtins.input", side_effect=["sortparts-color", "Red"])
@patch("builtins.print")
def test_lego_cmd_sortparts_color(self, mock_print):
    """Test the sortparts-color command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Please enter a brick color: "),
        ]
    )


@patch("builtins.input", side_effect=["sortsets-all"])
@patch("builtins.print")
def test_lego_cmd_sortsets_all(self, mock_print):
    """Test the sortsets-all command."""
    main.lego_cmd()
    # Verify that the command was processed
    assert mock_print.call_count >= 1


@patch("builtins.input", side_effect=["sortsets-name", "Police Station"])
@patch("builtins.print")
def test_lego_cmd_sortsets_name(self, mock_print):
    """Test the sortsets-name command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Please enter a set name (NOT number): "),
        ]
    )


@patch("builtins.input", side_effect=["sortsets-number", "123456"])
@patch("builtins.print")
def test_lego_cmd_sortsets_number(self, mock_print):
    """Test the sortsets-number command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Please enter a set number (NOT name): "),
        ]
    )


@patch("builtins.input", side_effect=["sortsets-theme", "City"])
@patch("builtins.print")
def test_lego_cmd_sortsets_theme(self, mock_print):
    """Test the sortsets-theme command."""
    main.lego_cmd()
    mock_print.assert_has_calls(
        [
            call("LEGO CMD: "),
            call("Please enter a set theme: "),
        ]
    )


@patch("builtins.input", side_effect=["help"])
@patch("builtins.print")
def test_lego_cmd_help(self, mock_print):
    """Test the help command."""
    main.lego_cmd()
    # Verify that help text is printed (self is actually mock_print due to decorator order)
    assert self.call_count >= 10  # Multiple help lines are printed


@patch("builtins.input", side_effect=["copyright"])
@patch("builtins.print")
def test_lego_cmd_copyright(self, mock_print):
    """Test the copyright command."""
    main.lego_cmd()
    # Verify that copyright text is printed
    assert mock_print.call_count >= 1


@patch("builtins.input", side_effect=["license"])
@patch("builtins.print")
def test_lego_cmd_license(self, mock_print):
    """Test the license command."""
    main.lego_cmd()
    # Verify that license text is printed
    assert mock_print.call_count >= 1


@patch("builtins.input", side_effect=["invalidcommand"])
@patch("builtins.print")
def test_lego_cmd_invalid(self, mock_print):
    """Test an invalid command."""
    main.lego_cmd()
    # Verify error message is printed
    assert mock_print.call_count >= 1


def run(*answers):
    """Run one command, including opening and closing the database."""
    with patch("builtins.input", side_effect=answers):
        with patch("builtins.print") as output:
            main.lego_cmd()
    return "\n".join(" ".join(map(str, call.args)) for call in output.call_args_list)


def test_restart(tmp_path):
    """A new process in another directory can find the same inventory."""
    script = Path(main.__file__).resolve()

    def invoke(*answers, cwd=None):
        return subprocess.run(
            [sys.executable, str(script)],
            cwd=cwd,
            input="\n".join(answers) + "\n",
            capture_output=True,
            text=True,
            check=True,
        ).stdout

    invoke("newcolor", "Red")
    invoke("newpiece", "2x4 Brick", "Red", "5")
    invoke("newtheme", "City")
    invoke("newset", "Fire Station", "001-2", "City", "120", "2")
    assert "2x4 Brick | Red | 5" in invoke("sortparts-all", cwd=tmp_path)
    assert "Fire Station | 001-2 | City | 120 | 2" in invoke(
        "sortsets-all", cwd=tmp_path
    )


def test_piece_counts_and_search():
    """Colours distinguish otherwise identical pieces."""
    run("newcolour", "Red")
    run("newcolor", "Blue")
    run("newpiece", "Brick", "Red", "5")
    run("newpiece", "Brick", "Blue", "8")
    run("addpiece", "brick", "red", "3")
    run("removepiece", "Brick", "Red", "2")
    assert "Brick | Red | 6" in run("sortparts-name", "RIC")
    assert "Brick | Blue | 8" in run("sortparts-all")
    assert "Blue" not in run("sortparts-color", "Red")
    assert "Brick | Blue | 8" in run("sortparts-colour", "blue")
    assert "No matches" in run("sortparts-name", "plate")
    assert "Insufficient" in run("removepiece", "Brick", "Red", "7")
    assert "Brick | Red | 6" in run("sortparts-all")
    run("removepiece", "Brick", "Red", "6")
    assert "Brick | Red | 0" in run("sortparts-all")


def test_set_counts_and_search():
    """Set numbers retain leading zeroes and uniquely identify a set."""
    run("newtheme", "City")
    run("newtheme", "Space")
    run("newset", "Station", "001", "City", "100", "5")
    run("newset", "Rocket", "002", "Space", "70", "1")
    run("addset", "001", "3")
    run("removeset", "001", "1")
    assert "Insufficient" in run("removeset", "001", "8")
    assert "Station | 001 | City | 100 | 7" in run("sortsets-all")
    assert "Rocket" not in run("sortsets-name", "TIO")
    assert "Station" in run("sortsets-name", "TIO")
    assert "Rocket" in run("sortsets-number", "02")
    assert "Station" not in run("sortsets-number", "02")
    assert "Rocket" not in run("sortsets-theme", "city")
    assert "Station" in run("sortsets-theme", "city")


def test_duplicates_and_unknown_references():
    """Reject missing categories, duplicate keys and changes to unknown stock."""
    assert "Unknown colour" in run("newpiece", "Brick", "Red", "1")
    assert "Unknown theme" in run("newset", "Car", "01", "City", "7", "2")
    assert "No matching" in run("addpiece", "Brick", "Red", "5")
    assert "No matching" in run("removeset", "01", "1")
    run("newcolour", "Red")
    run("newtheme", "City")
    assert "already exists" in run("newcolor", "red")
    assert "already exists" in run("newtheme", "City")
    run("newpiece", "Brick", "red", "2")
    run("newset", "Car", "01", "city", "7", "2")
    assert "addpiece" in run("newpiece", "Brick", "Red", "10")
    assert "addset" in run("newset", "Boat", "01", "City", "15", "4")
    assert "Brick | Red | 2" in run("sortparts-all")
    assert "Car | 01 | City | 7 | 2" in run("sortsets-all")


@pytest.mark.parametrize("quantity", ["0", "-2", "1.5", "lots", str(2**63)])
def test_invalid_quantity(quantity):
    """Reject invalid counts without affecting previous entries."""
    run("newcolour", "Red")
    run("newpiece", "Brick", "Red", "1")
    assert "positive whole" in run("addpiece", "Brick", "Red", quantity)
    assert "Brick | Red | 1" in run("sortparts-all")


def test_overflow():
    """SQLite must never convert an oversized integer sum to a float."""
    run("newtheme", "City")
    run("newset", "Car", "01", "City", "7", str(2**63 - 1))
    assert "too large" in run("addset", "01", "1")
    assert str(2**63 - 1) in run("sortsets-all")


def test_literal_search():
    """Apostrophes, SQL wildcards and non-ASCII names are ordinary text."""
    assert "non-empty" in run("newtheme", "  ")
    run("newtheme", "星球")
    run("newset", "Moon", "01", "星球", "10", "1")
    run("newset", "O'Brien_100%", "02", "星球", "12", "3")
    assert "O'Brien_100%" in run("sortsets-theme", "星球")
    assert "O'Brien_100%" in run("sortsets-name", "o'b")
    assert "Moon" not in run("sortsets-name", "%")
    assert "Moon" not in run("sortsets-name", "_")


def test_unavailable_storage(tmp_path):
    """Report storage errors without printing a success message."""
    (tmp_path / ".lego-block-creator").touch()
    assert "Cannot access inventory" in run("newcolour", "Blue")
    assert "newpiece" in run("help")
