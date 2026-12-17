# Verification plan and critical paths

| Boundary | Verification | Failure indication |
|---|---|---|
| Launch | Use the source and packaged EXE from unrelated working directories, with spaces in paths | Startup error, absent identity or missing resource |
| Console | Compare the original sample with movement, game-specific object interaction, inventory, invalid input and quit | Different normalized transcript digest |
| Completion | Replay the supplied solution and compare the full transcript with the original | No victory marker or changed output |
| Save and restart | Load an actual original-port fixture, then save and relaunch with a disposable profile | Wrong filename, changed state or player-directory write outside the temporary profile |
| Recovery | Reject an invalid room, block the save path and simulate failed replacement | Crash, changed invalid file or previous slot lost |
| Resources | Remove or duplicate identity fields in an isolated source copy | Traceback or startup with missing identity |
| Packaging | Compare every ZIP entry and both digest lists to the intended contents, inspect PE metadata and test the extracted program | Extra file, stale member, wrong architecture, digest mismatch or failing test |
| Independent build | Extract each prepared source ZIP, create a new environment and run each game's Make targets | Hidden dependency on the collection checkout |

Run `make check` and `make release` following the [build guide](BUILD.md). Full solutions and fixtures contain spoilers. SHA-512 comparisons normalize line endings, the maintenance credit, Boardwalk's relaunch hint and absolute save paths. They keep player-visible game content and command responses.

## Owner-assisted Windows validation

On a separate Windows x64 installation without Python, GNU Make or mapped ETC drives, sign in as an ordinary user. Download one release. Check the four payloads using [installation](../INSTALL.md) and all six files using the [independent ledger](RELEASE_ASSETS.csv). Disconnect, extract the player ZIP to a folder with spaces, open the EXE from a different directory and repeat with the individual EXE. Play through the initial prompts, move, try an invalid command, view inventory, save, exit and restore after relaunch. Check the slot location, file access and removal. Repeat for the other games. Record OS build, filename, SHA-512, warning text, result and date. Retain failed examples separately from player data.

The automated tests use redirected input and disposable profile folders. They do not establish physical keyboard usability, reputation behavior or operation on an independent clean machine.
