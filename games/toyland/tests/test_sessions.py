"""Black-box qualification for interpreted and packaged games, Edward Teach Computing, 2026.

The fixture contains hashes and a disposable save from the original Python port.
Never regenerate it from a post-maintenance build. Keep all commands and saves
in temporary profiles, including when a maintainer runs unittest directly.
"""
import hashlib
import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
INFO = json.loads((ROOT / "etc-identity.json").read_text(encoding="utf-8"))
REF = json.loads((ROOT / "tests/baseline.json").read_text(encoding="utf-8"))
MODULE = INFO["module"]
SCRIPT = ROOT / "src" / (MODULE + ".py")
WALK = (ROOT / "docs/walkthroughs" / REF["solution"]).read_text(encoding="utf-8")
INTRO = "\n" * REF["intro"]
SAMPLE = "\n".join(WALK.splitlines()[:REF["sample_lines"]]) + "\n"
sys.path.insert(0, str(ROOT / "src"))
from etc_runtime import write_save  # noqa: E402


class Sessions(unittest.TestCase):
    """Make every test independent of persistent player data and the caller's directory."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="ETC test profile ")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.cwd = self.root / "another working folder"
        self.cwd.mkdir()
        self.data = self.root / "player data"
        self.exe = os.environ.get("ETC_TEST_EXE")
        vendor = INFO["ETC_ORGANIZATION_NAME"]
        if os.name != "nt":
            vendor = vendor.lower().replace(" ", "-")
        self.slot = self.data / vendor / INFO["title"] / (MODULE + "_by_john_h_doolittle_save.json")

    def invoke(self, commands, *options, binary=None):
        """Run without developer environment variables or Python on the child's search path."""
        env = {k: v for k, v in os.environ.items()
               if k.upper() in {"SYSTEMROOT", "WINDIR", "SYSTEMDRIVE", "COMSPEC", "PATHEXT"}}
        env.update(APPDATA=str(self.data), LOCALAPPDATA=str(self.root / "local"),
                   XDG_DATA_HOME=str(self.data), HOME=str(self.root), USERPROFILE=str(self.root),
                   TEMP=str(self.root), TMP=str(self.root))
        if os.name == "nt":
            env["PATH"] = str(Path(env["SYSTEMROOT"]) / "System32")
        else:
            env["PATH"] = "/usr/bin:/bin"
        cmd = [binary] if binary else [sys.executable, "-B", "-X", "utf8", str(SCRIPT)]
        result = subprocess.run([*cmd, *options], cwd=self.cwd, env=env, input=commands,
                                text=True, encoding="utf-8", capture_output=True, timeout=45)
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout[-300:])
        self.assertEqual(result.stderr, "")
        self.assertFalse(list(self.cwd.iterdir()))
        return result.stdout

    def play(self, commands):
        """Compare complete Python and EXE output. Only strip the documented maintenance framing."""
        result = self.invoke(commands, binary=self.exe)
        if self.exe:
            self.assertEqual(result, self.invoke(commands))
        header, credit, rest = result.split("\n", 2)
        self.assertIn(REF["legacy_save"]["program"], header)
        self.assertEqual(credit, "ETC maintenance only | " + INFO["ETC_COPYRIGHT_NOTICE"].upper())
        self.assertTrue(rest.endswith(credit + "\n"))
        body = rest.removesuffix(credit + "\n")
        if MODULE == "boardwalk":
            body = body.replace("restart the program to play", "run boardwalk.py to play")
        return body.replace(str(self.slot), self.slot.name)

    def compare(self, name, text):
        """Match SHA-512 of UTF-8 text with universal newlines to the preserved original."""
        self.assertEqual(hashlib.sha512(text.encode()).hexdigest(), REF[name])

    def test_intro_movement_interaction_inventory_invalid_quit(self):
        self.compare("sample", self.play(SAMPLE + "i\nxyzzy\nquit\n"))

    def test_solution_matches_original_and_wins(self):
        output = self.play(WALK)
        self.assertIn("HOORAY FOR YOU", output)
        self.compare("win", output)

    def test_original_slot_restores_in_new_process(self):
        write_save(self.slot, REF["legacy_save"])
        self.compare("restore", self.play(INTRO + "restore game\ni\nquit\n"))

    def test_save_and_restart(self):
        # Check the binary's own file before a Python comparison could replace it.
        output = self.invoke(SAMPLE + "save game\nquit\n", binary=self.exe)
        self.assertIn("OK - saved", output)
        state = json.loads(self.slot.read_text(encoding="utf-8"))
        original = REF["legacy_save"].copy()
        original["version"] = state["version"]
        self.assertEqual(state, original)
        self.assertEqual(list(self.data.rglob("*.json")), [self.slot])
        self.compare("restore", self.play(INTRO + "restore game\ni\nquit\n"))

    def test_bad_slot_rejected_without_changing_it(self):
        bad = dict(REF["legacy_save"], room=9999)
        write_save(self.slot, bad)
        self.assertIn("Unable to restore game", self.play(INTRO + "restore game\ni\nquit\n"))
        self.assertEqual(json.loads(self.slot.read_text()), bad)

    def test_unwritable_slot_does_not_crash(self):
        self.data.write_text("blocked", encoding="ascii")
        self.assertIn("Unable to save game", self.play(INTRO + "save game\nquit\n"))

    def test_eof(self):
        self.play("")

    def test_identity(self):
        result = self.invoke("", "--version", binary=self.exe)
        self.assertIn(INFO["title"], result)
        self.assertIn(INFO["ETC_COPYRIGHT_NOTICE"].upper(), result)
        if self.exe:
            self.assertEqual(result, self.invoke("", "--version"))

    def test_usage(self):
        self.assertIn(str(self.slot.parent), self.invoke("", "--help", binary=self.exe))


class MissingIdentity(unittest.TestCase):
    """Exercise a damaged source installation away from the maintained checkout."""

    def test_missing_or_duplicate_identity_stops_before_startup(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            shutil.copytree(ROOT / "src", home / "src")
            for invalid in (None, '{"title": "first", "title": "second"}'):
                if invalid:
                    (home / "etc-identity.json").write_text(invalid, encoding="utf-8")
                result = subprocess.run([sys.executable, "-B", str(home / "src" / SCRIPT.name)],
                                        cwd=tmp, capture_output=True, text=True, input="", timeout=10)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Cannot load etc-identity.json", result.stderr)
                self.assertNotIn("Traceback", result.stderr)


class AtomicSave(unittest.TestCase):
    """Exercise a failed replacement without denying access to a real user's profile."""

    def test_failed_replace_keeps_previous_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            slot = Path(tmp) / "save.json"
            slot.write_bytes(b"previous")
            with patch("etc_runtime.os.replace", side_effect=PermissionError), self.assertRaises(OSError):
                write_save(slot, {})
            self.assertEqual(slot.read_bytes(), b"previous")
            self.assertEqual(list(Path(tmp).iterdir()), [slot])
