"""Regression tests for Boardwalk by John H Doolittle.

The tests deliberately avoid a full interactive session.  They exercise game-state
methods directly so failures identify the affected subsystem quickly.
"""

from __future__ import annotations

import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

# Allow the tests to import boardwalk.py from src when unittest
# discovery is launched with ``python -m unittest discover -s tests``.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import boardwalk  # noqa: E402


class BoardwalkTests(unittest.TestCase):
    def setUp(self) -> None:
        self.game = boardwalk.BoardwalkGame()

    def test_initial_state(self) -> None:
        self.assertEqual(self.game.room, 7)
        self.assertIn("SURFBOARD", self.game.inventory)
        self.assertEqual(len(self.game.inventory), 5)
        self.assertEqual(len(self.game.room_objects[7]), 15)

    def test_initial_movement_table(self) -> None:
        # Room 7 can move south to room 14 after the hiccups restriction clears.
        self.assertEqual(boardwalk.MOVEMENT[7][1], 14)

    def test_drink_typo_is_corrected(self) -> None:
        stream = io.StringIO()
        with redirect_stdout(stream):
            self.game.evaluate("DRINK", "")
        self.assertIn("not thirsty", stream.getvalue())

    def test_imbibe_still_works(self) -> None:
        stream = io.StringIO()
        with redirect_stdout(stream):
            self.game.evaluate("IMBIBE", "")
        self.assertIn("not thirsty", stream.getvalue())

    def test_save_filename_is_game_specific(self) -> None:
        self.assertEqual(
            boardwalk.SAVE_FILE.name,
            "boardwalk_by_john_h_doolittle_save.json",
        )

    def test_save_omits_turn_counter_and_reporting_data(self) -> None:
        self.game.room = 10
        self.game.turn_number = 123
        with tempfile.TemporaryDirectory() as temp_dir:
            save_path = Path(temp_dir) / "boardwalk_by_john_h_doolittle_save.json"
            with patch.object(boardwalk, "SAVE_FILE", save_path):
                self.game.save_game()
                data = json.loads(save_path.read_text(encoding="utf-8"))
        self.assertEqual(data["room"], 10)
        self.assertNotIn("turn_number", data)
        for forbidden in ("answer", "commands", "report", "guess_count", "try_count"):
            self.assertNotIn(forbidden, data)

    def test_restore_leaves_session_turn_counter_unchanged(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            save_path = Path(temp_dir) / "boardwalk_by_john_h_doolittle_save.json"
            with patch.object(boardwalk, "SAVE_FILE", save_path):
                self.game.room = 18
                self.game.total_paid = 15
                self.game.save_game()
                restored = boardwalk.BoardwalkGame()
                restored.turn_number = 2
                restored.restore_game()
        self.assertEqual(restored.room, 18)
        self.assertEqual(restored.total_paid, 15)
        self.assertEqual(restored.turn_number, 2)

    def test_roller_coaster_cures_hiccups_and_reveals_basketball(self) -> None:
        self.game.room = 7
        self.game.evaluate("RIDE", "ROLLER-COASTER*")
        self.assertEqual(self.game.flags[11], 1)
        self.assertEqual(self.game.room_objects[4][0], "BASKETBALL")

    def test_bridge_consumes_surfboard(self) -> None:
        self.game.room = 32
        self.game.evaluate("MAKE", "BRIDGE")
        self.assertEqual(self.game.flags[2], 1)
        self.assertNotIn("SURFBOARD", self.game.inventory)
        self.assertEqual(self.game.room_objects[32][0], "BRIDGE*")

    def test_documented_redirected_solution_wins_game(self) -> None:
        """The distributed solution must remain usable through stdin redirection."""
        solution_path = PROJECT_ROOT / "docs" / "walkthroughs" / "Boardwalk-solution.txt"
        solution = solution_path.read_text(encoding="utf-8")
        self.assertTrue(solution.startswith("\n"))

        completed = subprocess.run(
            [sys.executable, str(PROJECT_ROOT / "src" / "boardwalk.py")],
            input=solution,
            text=True,
            capture_output=True,
            cwd=PROJECT_ROOT,
            timeout=20,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("HOORAY FOR YOU!!  YOU'VE WON THE GAME", completed.stdout)


if __name__ == "__main__":
    unittest.main()
