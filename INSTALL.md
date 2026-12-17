# Installing an adventure

1. Choose a game in the [master index](README.md#master-game-index). Open its private release while signed into an authorized GitHub account.
2. Download that title's Windows x64 ZIP, `SHA512SUMS.txt` and `SHA256SUMS.txt` to their own folder. The two checksum filenames repeat across titles. Use the prepared ZIP rather than GitHub's automatic repository snapshot.
3. In PowerShell, change to that folder. Replace the example filename with the one shown on the release. Both hashes must match.

```powershell
$file = 'boardwalk-v1.0.4-Windows-x64.zip'
foreach ($algorithm in 'SHA512','SHA256') {
    $matchesForFile = @(Get-Content -LiteralPath ($algorithm + 'SUMS.txt') | Where-Object { $_.EndsWith('  ' + $file) })
    $actual = (Get-FileHash -LiteralPath $file -Algorithm $algorithm).Hash
    if ($matchesForFile.Count -ne 1 -or $matchesForFile[0] -ine ($actual + '  ' + $file)) { throw 'Stop. Download mismatch.' }
    Write-Output "$algorithm verified"
}
```

4. Choose **Extract All**, then open the EXE in the extracted folder. No installer or system Python is needed. Windows may warn about an unsigned application. Keep security controls enabled. If a warning or hash is unexpected, stop and contact the owner.
5. Follow `docs/PLAYER.md` in the package. Each game keeps one slot under `%APPDATA%\Edward Teach Computing\<Game>`. Back up your slot before importing an older Python save. To remove the game, close it and remove its extracted folder. To remove its data as well, remove only that game's profile folder after backing it up.

For the Python edition or source archive see [building the collection](docs/BUILD.md).
