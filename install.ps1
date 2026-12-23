# Installs the latest arteria release for the current user. No administrator rights needed.
#   irm https://raw.githubusercontent.com/regueiroangel/arteria/main/install.ps1 | iex
& {
    $ErrorActionPreference = 'Stop'
    $ProgressPreference = 'SilentlyContinue'
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $base = 'https://github.com/regueiroangel/arteria/releases/latest/download'
    $name = 'arteria-windows-x86_64-setup.exe'
    $tmp = Join-Path $env:TEMP ([guid]::NewGuid())
    New-Item -ItemType Directory $tmp | Out-Null
    try {
        Write-Host "Downloading $name..."
        Invoke-WebRequest -UseBasicParsing "$base/$name" -OutFile "$tmp\$name"
        Invoke-WebRequest -UseBasicParsing "$base/SHA256SUMS.txt" -OutFile "$tmp\SHA256SUMS.txt"
        $line = Get-Content "$tmp\SHA256SUMS.txt" | Where-Object { $_.EndsWith("  $name") }
        if (-not $line -or (Get-FileHash "$tmp\$name" -Algorithm SHA256).Hash -ne $line.Split(' ')[0]) { throw "The checksum of $name does not match" }
        $setup = Start-Process "$tmp\$name" -ArgumentList '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART' -Wait -PassThru
        if ($setup.ExitCode -ne 0) { throw "The installer failed with code $($setup.ExitCode)" }
        if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
            if (Get-Command winget -ErrorAction SilentlyContinue) {
                Write-Host 'arteria needs ffmpeg for video. Installing it with winget...'
                winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements
            } else {
                Write-Host 'arteria needs ffmpeg for video: https://ffmpeg.org/download.html'
            }
        }
        Write-Host 'arteria is installed. Open a new terminal and run: arteria --help'
    } finally {
        Remove-Item -Recurse -Force $tmp
    }
}
