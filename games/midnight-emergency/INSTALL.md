# Installing Midnight Emergency v1.0.1

Windows x64 players can use [the private package](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/midnight-emergency-v1.0.1). Verify the file first, extract the Windows ZIP to a folder you control and start `midnight-emergency-v1.0.1-Windows-x64.exe`. This portable application needs no administrator rights, network drive, Python installation or installer. See the [player guide](docs/PLAYER.md) for controls, saved games, troubleshooting and removal.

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

For Python, use the [development instructions](docs/BUILD.md).
