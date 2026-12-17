# Conversion Notes — Midnight Emergency by John H Doolittle

## Conversion approach

The conversion was performed from the supplied `MIDNIGHT.BAS` source rather than by redesigning the adventure. Room tables, movement, initial object locations, aliases, inventory limits, flags, automatic room events, verbs, puzzle prerequisites and win condition were translated into explicit Python data/state transitions.

The Python code intentionally keeps original room numbers and recognizable object strings so maintainers can compare the port with the BASIC source. Hidden BASIC strings such as `EMPTY...`, scenery `*`, and treasure `!` conventions remain visible in the code.

## Verification

`docs/Midnight-Emergency-solution.txt` is a complete command transcript designed for stdin redirection. The automated tests run the actual game executable with that file and require the normal win marker. This catches parser, room-map, inventory and puzzle-regression errors that unit-level state tests alone would miss.

## What was not reconstructed

The external classroom data ecosystem was not reconstructed. The supplied game contains code that assumes a pre-existing `REPORT.DTA` schema and appends to `TOWNDATA.TXT`, but the complete external dataset/schema and classroom analysis workflow were not supplied. Implementing guessed replacements would risk inventing behavior. The active Python port therefore omits that subsystem entirely while documenting it historically.
