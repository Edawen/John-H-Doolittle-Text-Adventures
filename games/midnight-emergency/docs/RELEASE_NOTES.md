# Midnight Emergency v1.0.1

**Private Windows x64 prerelease** · 2026-12-16 · `midnight-emergency-v1.0.1`

An unsettling dream sends a babysitter searching a quiet townhouse at night.

John H. Doolittle created the original game in Turbo BASIC. Edward Teach Computing maintains the Windows packaging and compatibility changes to the supplied Python adaptation. The project has no established license for public redistribution.

This maintenance release follows v1.0.0. It provides a portable console executable, independent source build, verified release archives and per-user JSON saves. Existing Python saves can be copied from beside the old script into `%APPDATA%\Edward Teach Computing\Midnight Emergency\midnight_emergency_by_john_h_doolittle_save.json`. Keep a backup. The original command vocabulary, narrative and puzzles are unchanged.

Download `midnight-emergency-v1.0.1-Windows-x64.zip`, `SHA512SUMS.txt` and `SHA256SUMS.txt` from [this release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/midnight-emergency-v1.0.1). Verify the ZIP with PowerShell `Get-FileHash` using each algorithm and compare both results to the matching entries. Extract all files, then start `midnight-emergency-v1.0.1-Windows-x64.exe`. For a copy of the build inputs, use `midnight-emergency-v1.0.1-Source.zip`. No network service or Python installation is required for the Windows game.

The binary is unsigned. Keep Windows security protections enabled. Automated qualification covers Windows 11 x64, including legacy saves and a winning walkthrough. A separate clean Windows host without Python remains unverified. See the [installation and verification guide](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/blob/midnight-emergency-v1.0.1/games/midnight-emergency/INSTALL.md).
