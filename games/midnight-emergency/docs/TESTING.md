# Testing Midnight Emergency

Start with [the build environment](BUILD.md). Run `make test` for 15 Python checks or `make check` for the broader gate. The original 4 tests were carried forward with current paths, versions and disposable save handling. Additional tests compare an original save, a full winning transcript and a shorter interaction against the preserved v1.0.0 Python port.

The historical [walkthrough](walkthroughs/Midnight-Emergency-solution.txt) contains spoilers. Tests read it as redirected input. The prefix exercises navigation and object interaction, followed by inventory, an invalid command and quit. The reference hashes in `tests/baseline.json` use SHA-512 of UTF-8 text with LF endings. Comparisons remove the new credit lines, normalize Boardwalk's relaunch hint and remove the machine-specific save path. They keep the original narrative and parser responses.

Run `make release` to build and qualify the packaged game, or `make verify` after packaging. Verification runs nine console tests on the extracted EXE plus two source-side safeguards for damaged identity data and interrupted saves. Tests create disposable profiles and working directories with spaces. Python and executable transcripts are compared directly and the complete solution must end in the original victory message.

## Independent Windows check

Use a standard Windows x64 account on a machine without Python, GNU Make or access to ETC drives. Verify the downloaded hashes, disconnect from the network, extract to a path with spaces and launch from a different folder. Read the introduction and try navigation, inventory, invalid input and saving. Quit, reopen and restore. Confirm the slot is in the user profile, repeat with the standalone EXE and verify that removal leaves only the player data you chose to keep. Record the OS build, filename, SHA-512, results and any security warnings. Independent verification is still pending.
