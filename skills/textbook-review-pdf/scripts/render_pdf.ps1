param(
    [Parameter(Mandatory = $true)]
    [string]$HtmlPath,

    [Parameter(Mandatory = $true)]
    [string]$OutputPdf,

    [int]$VirtualTimeBudgetMs = 12000
)

$ErrorActionPreference = "Stop"

$browserCandidates = @(
    "C:\Program Files\Google\Chrome\Application\chrome.exe",
    "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
)

$browser = $browserCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $browser) {
    throw "Neither Google Chrome nor Microsoft Edge was found."
}

$resolvedHtml = (Resolve-Path $HtmlPath).Path
$htmlUri = "file:///" + ($resolvedHtml -replace "\\", "/")

# Render to an ASCII temp file first to avoid Windows codepage issues with non-ASCII output paths.
$tempPdf = Join-Path ([System.IO.Path]::GetTempPath()) ("review_render_" + [System.Guid]::NewGuid().ToString("N") + ".pdf")

$argList = @(
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--virtual-time-budget=$VirtualTimeBudgetMs",
    "--no-pdf-header-footer",
    "--print-to-pdf=$tempPdf",
    $htmlUri
)

$proc = Start-Process -FilePath $browser -ArgumentList $argList -Wait -PassThru -NoNewWindow
if ($proc.ExitCode -ne 0 -or -not (Test-Path $tempPdf)) {
    throw "Browser PDF rendering failed (exit code: $($proc.ExitCode))."
}

$outDir = Split-Path -Parent $OutputPdf
if ($outDir -and -not (Test-Path $outDir)) {
    New-Item -ItemType Directory -Path $outDir -Force | Out-Null
}

Copy-Item -Path $tempPdf -Destination $OutputPdf -Force
Remove-Item -Path $tempPdf -Force -ErrorAction SilentlyContinue

$info = Get-Item $OutputPdf
Write-Output ("Rendered PDF OK: {0} ({1} bytes)" -f $info.FullName, $info.Length)
