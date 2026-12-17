#!/usr/bin/env sh
# Launch Boardwalk using the Python 3 interpreter available on PATH.
cd "$(dirname "$0")" || exit 1
exec python3 boardwalk.py
