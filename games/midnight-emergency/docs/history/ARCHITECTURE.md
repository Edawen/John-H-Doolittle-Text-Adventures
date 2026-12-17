# Architecture — Midnight Emergency by John H Doolittle

## Overview

The port is intentionally small and dependency-free. `midnight_emergency.py` owns all game-specific data and puzzle logic. `adventure_engine.py` provides only mechanics common to the supplied Doolittle adventures.

## Runtime model

The original BASIC room numbering is retained exactly by leaving Python list index 0 unused. Every room has six movement entries in the order **NORTH, SOUTH, EAST, WEST, UP, DOWN**. A destination of `0` means no exit.

Each room has 15 object slots and the inventory has five slots, matching the fixed BASIC arrays. An object whose name begins with `EMPTY` is a hidden placeholder. A trailing `*` identifies scenery/non-carryable objects. Some games use a trailing `!` for scoreable treasure.

`AdventureBase.run()` performs the turn loop. The game module supplies `game_starter()`, `describe_events()`, `evaluate()`, and `closing()` as needed. `describe_events()` is where automatic BASIC `DESCRIBE` behavior lives; `evaluate()` is the game-specific verb/puzzle state machine.

## Parser

The parser retains the original one- or two-word command model. Input is uppercased and object aliases normalize forms such as `SIGN` -> `SIGN*`. Redirection works because all interactive reads use standard input.

## Save system

The BASIC character-shifted save format was replaced by readable JSON. Saved state includes room, inventory, room-object slots, gameplay flags, room-description state, and game-specific `extra` state. It does **not** include classroom/session-analysis fields or the current session's turn counter.

## Independence

`adventure_engine.py` is duplicated in every released project on purpose. Each ZIP can therefore be unpacked, moved, archived, or modified without depending on a shared installation.
