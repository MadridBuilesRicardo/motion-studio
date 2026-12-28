# Install / check motion-studio on Windows (PowerShell). Untested on a real Windows machine as of 2026-12-28.
#   powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\motion-studio\install.ps1"            check tools + keys folder
#   ... install.ps1 -Kits      also download the public kits (library\_repos)
param([switch]$Kits)
$ErrorActionPreference = "Continue"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$ok = $true

function Need($name, $test, $how) {
  if (& $test) { Write-Host "  OK  $name" } else { Write-Host "  --  $name  ->  $how"; $script:ok = $false }
}
function Has($cmd) { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }

Write-Host "motion-studio - revision del equipo (Windows)"
$expected = Join-Path $HOME ".claude\skills\motion-studio"
if ($here -ne $expected) { Write-Host "  !  la skill debe quedar en $expected (esta en $here)" }
Need "winget"     { Has winget } "viene con Windows 11 (App Installer en Microsoft Store)"
Need "Git"        { Has git }    "winget install Git.Git"
Need "ffmpeg"     { Has ffmpeg } "winget install Gyan.FFmpeg"
Need "yt-dlp"     { Has yt-dlp } "winget install yt-dlp.yt-dlp"
Need "Python 3"   { (Has python) -or (Has py) } "winget install Python.Python.3.12"
Need "uv"         { Has uv }     "winget install astral-sh.uv"
Need "Node 22+"   { (Has node) -and ([int]((node -v) -replace '^v(\d+).*','$1') -ge 22) } "winget install OpenJS.NodeJS.LTS"
Need "psutil (tope de memoria de heavy.py)" { (Has python) -and ((python -c "import psutil" 2>$null; $LASTEXITCODE) -eq 0) } "python -m pip install psutil"

$cfg = Join-Path $HOME ".config\motion-studio"
New-Item -ItemType Directory -Force -Path $cfg | Out-Null
foreach ($k in @("fal", "elevenlabs")) {
  $f = Join-Path $cfg "$k.key"
  if ((Test-Path $f) -and ((Get-Item $f).Length -gt 0)) { Write-Host "  OK  llave $k" }
  else { Write-Host "  .   llave ${k}: opcional, solo para pasos pagos -> guardala en $f" }
}

if ($Kits) {
  $repos = Join-Path $here "library\_repos"
  New-Item -ItemType Directory -Force -Path $repos | Out-Null
  $list = @(
    @("hyperframes-student-kit", "https://github.com/nateherkai/herk-edit-kit.git"),   # MIT
    @("motion-video-kit", "https://github.com/echris6/motion-video-kit.git"),          # MIT
    @("awesome-opus-5-5-videos", "https://github.com/athemeroy/awesome-claude-5-5-videos.git")  # CC BY 4.0
  )
  foreach ($r in $list) {
    $dst = Join-Path $repos $r[0]
    if (Test-Path $dst) { Write-Host "  OK  kit $($r[0])" }
    else { git clone --depth 1 $r[1] $dst 2>$null; if ($LASTEXITCODE -eq 0) { Write-Host "  OK  kit $($r[0])" } else { Write-Host "  --  kit $($r[0]) ($($r[1]))" } }
  }
}

if ($ok) { Write-Host "Listo. Pidele un video a Claude: la skill se activa sola." }
else { Write-Host "Instala lo marcado con -- y vuelve a correr este comando." }
