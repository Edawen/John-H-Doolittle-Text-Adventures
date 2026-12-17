# Playing Midnight Emergency

An unsettling dream sends a babysitter searching a quiet townhouse at night.

John H. Doolittle wrote the original game. This Python adaptation is packaged for Windows x64 by Edward Teach Computing.

## Start a session

1. Verify the download using the instructions below. In File Explorer choose **Extract All** on `midnight-emergency-v1.0.1-Windows-x64.zip`.
2. Open the extracted `midnight-emergency-v1.0.1-Windows-x64` folder and double-click `midnight-emergency-v1.0.1-Windows-x64.exe`. Keep the notices with the program. The individual EXE also runs on its own.
3. Read the opening text. Press Enter at each introductory prompt. At the command prompt, enter one command per line. Try a direction such as `N` or `S`, a verb followed by an object name, or `I` for inventory. Read each response for clues.
4. Use `SAVE GAME` to replace the current save. Use `RESTORE GAME` to resume. Use `QUIT` to end a session. Launch again for a new game. Restoring a save keeps the current session's turn count.

## Your save

Each Windows account has one JSON slot for this game. Its location is `%APPDATA%\Edward Teach Computing\Midnight Emergency\midnight_emergency_by_john_h_doolittle_save.json`. The folder is created on the first successful save. Back up the file before replacing it. Avoid saving from multiple instances at once.

To import a save from the original Python port, close the game, make a backup, create this folder if needed and copy the old `midnight_emergency_by_john_h_doolittle_save.json` from beside the old script. Keep the exact filename. Restart and use `RESTORE GAME`. Old BASIC files have a different format.

## Troubleshooting and removal

If the window closes immediately, open PowerShell in the extracted folder and run `.\midnight-emergency-v1.0.1-Windows-x64.exe`. Use `.\midnight-emergency-v1.0.1-Windows-x64.exe --help` to display the save directory or `.\midnight-emergency-v1.0.1-Windows-x64.exe --version` to see the version. If the file is missing, extract the verified archive again. A save error usually means the profile folder is unavailable or unwritable. A restore error can indicate the wrong game, a damaged file or no previous save. Keep a copy before trying another file.

To uninstall, close the game and remove its extracted folder. Keep the save folder to resume later. For full removal, back up the slot and remove only this game's folder under `%APPDATA%\Edward Teach Computing`.

## Verify before running

Download `SHA512SUMS.txt` and `SHA256SUMS.txt` from the [same private release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/midnight-emergency-v1.0.1) as the program. In PowerShell, change to the download folder. For the Windows ZIP run the following. Change `$file` to the exact filename for the EXE, source ZIP or notes.

```powershell
$file = 'midnight-emergency-v1.0.1-Windows-x64.zip'
foreach ($algorithm in 'SHA512','SHA256') {
    $lines = @(Get-Content -LiteralPath ($algorithm + 'SUMS.txt') | Where-Object { $_.EndsWith('  ' + $file) })
    if ($lines.Count -ne 1) { throw 'Missing or duplicate checksum' }
    $actual = (Get-FileHash -LiteralPath $file -Algorithm $algorithm).Hash
    if ($lines[0] -ine ($actual + '  ' + $file)) { throw 'Checksum mismatch' }
    Write-Output "$algorithm verified"
}
```

Stop if either check fails. Use only the official private release. Matching checksums confirm agreement with those files. They do not authenticate the publisher independently. The EXE is unsigned. Windows may show a reputation warning. Keep protection enabled and consult the owner if the origin or warning is unclear.
