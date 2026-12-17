# Windows prerelease qualification

**2026-12-16** · Windows 11 x64 build 26300 · CPython 3.12.10 x64 · GNU Make 4.4.1 · PyInstaller 6.22.3 · Ruff 0.17.7

All nine supplied Python solutions reached a victory message before maintenance. The same recorded solutions and short transcripts matched after maintenance and in the final extracted Windows packages.

| Title | Original tests | Current Python | Packaged console tests | Walkthrough | Both hashes and ZIPs | Isolated source rebuild |
|---|---:|---:|---:|---|---|---|
| [Boardwalk](../games/boardwalk/docs/TESTING.md) | 10/10 | 21/21 | 9/9 | Win | Pass | Pass |
| [Cave of the Troll](../games/cave-of-the-troll/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |
| [Cursed Castle](../games/cursed-castle/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |
| [Farmtown](../games/farmtown/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |
| [Hangtown](../games/hangtown/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |
| [Midnight Emergency](../games/midnight-emergency/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |
| [Pirate Island](../games/pirate-island/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |
| [Toyland](../games/toyland/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |
| [Uptown](../games/uptown/docs/TESTING.md) | 4/4 | 15/15 | 9/9 | Win | Pass | Pass |

The current Python total is **141**, including the 42 carried-forward tests. The packaged console total is **81**. Each package verification also reruns two source-only safeguards. Those 18 repeats are excluded from the console count.

## Evidence scope

- Each game passed the collection release target with its own GAME selector. The complete collection check preserved all 363 maintained game files. Root and individual run targets started all titles and accepted redirected quit commands.
- Nine ZIPs were extracted into independent working folders. Each source project passed setup, check, build, package, verify and clean with a fresh environment and a local cache of the pinned wheels.
- Each player executable was extracted into a path with spaces and tested from a separate working directory. Its search path was restricted to Windows System32 with no Python configuration or ETC drive in the child environment. All images had x64 console headers and matching version and identity metadata.
- ZIP membership and bytes were compared with the intended inputs. Each title uses two matching manifests for the four payloads. The source README uses absolute collection backlinks in the standalone archive.
- The Sacramento State page returned HTTP 200. The DOI redirected to SAGE and Crossref matched the title, DOI and pages. SAGE returned HTTP 403 to the automated reader. No journal content was copied.

## Remaining qualification

The host had Python installed. No separate clean Windows environment was available. The owner-assisted [independent check](TESTING.md#owner-assisted-windows-validation) and any later public rights clearance are outstanding. This evidence supports private prereleases only.
