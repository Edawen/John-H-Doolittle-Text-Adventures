import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from midnight_emergency import MidnightEmergencyGame, VERSION, SAVE_FILENAME


class PortRegressionTests(unittest.TestCase):
    def test_version(self):
        self.assertEqual(VERSION, "1.0.0")

    def test_unique_save_filename(self):
        self.assertEqual(SAVE_FILENAME, "midnight_emergency_by_john_h_doolittle_save.json")
        self.assertTrue(SAVE_FILENAME.endswith("_save.json"))

    def test_json_save_excludes_session_turn_and_reporting(self):
        game = MidnightEmergencyGame()
        game.turn_number = 123
        path = game.save_file
        try:
            game.save_game()
            payload = json.loads(path.read_text(encoding="utf-8"))
            self.assertNotIn("turn_number", payload)
            self.assertNotIn("command_history", payload)
            self.assertEqual(payload["program"], game.program_title)
        finally:
            if path.exists():
                path.unlink()

    def test_redirected_solution_wins(self):
        solution = ROOT / "docs" / "Midnight-Emergency-solution.txt"
        proc = subprocess.run(
            [sys.executable, str(ROOT / "midnight_emergency.py")],
            input=solution.read_text(encoding="utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            cwd=ROOT,
            timeout=20,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("YOU'VE WON THE GAME", proc.stdout)


if __name__ == "__main__":
    unittest.main()
