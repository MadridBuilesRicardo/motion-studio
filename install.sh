#!/usr/bin/env bash
# Install / check motion-studio on a Mac.
#   bash ~/.claude/skills/motion-studio/install.sh            check tools + prepare the keys folder
#   bash ~/.claude/skills/motion-studio/install.sh --kits     also download the public kits (library/_repos)
#   bash ~/.claude/skills/motion-studio/install.sh --whisper  also install the local transcriber (one time)
set -uo pipefail
# On Windows (Git Bash / MSYS) delegate to the PowerShell installer.
case "${OSTYPE:-}" in msys*|cygwin*|win32*)
  exec powershell.exe -ExecutionPolicy Bypass -File "$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)/install.ps1" $( [[ " $* " == *" --kits "* ]] && echo -Kits );;
esac
HERE="$(cd "$(dirname "$0")" && pwd)"
ok=1
need() { # name, check command, how to install
  if eval "$2" >/dev/null 2>&1; then echo "  ✓ $1"; else echo "  ✗ $1  →  $3"; ok=0; fi
}

echo "motion-studio · revisión del equipo"
[ "$HERE" = "$HOME/.claude/skills/motion-studio" ] || echo "  ! la skill debe quedar en ~/.claude/skills/motion-studio (está en $HERE)"
need "Homebrew" "command -v brew" "https://brew.sh"
need "ffmpeg" "command -v ffmpeg" "brew install ffmpeg"
need "yt-dlp" "command -v yt-dlp" "brew install yt-dlp"
need "Python 3" "command -v python3" "brew install python"
need "uv" "command -v uv" "brew install uv"
need "Node 22 (nvm)" "source \$HOME/.nvm/nvm.sh && nvm ls 22" "brew install nvm && nvm install 22"
need "GitHub CLI" "command -v gh" "brew install gh && gh auth login"

mkdir -p "$HOME/.config/motion-studio" && chmod 700 "$HOME/.config/motion-studio"
for k in fal elevenlabs; do
  f="$HOME/.config/motion-studio/$k.key"
  if [ -s "$f" ]; then chmod 600 "$f"; echo "  ✓ llave $k"; else echo "  · llave $k: opcional, solo para pasos pagos → guárdala en $f (chmod 600)"; fi
done

if [[ " $* " == *" --kits "* ]]; then
  mkdir -p "$HERE/library/_repos"
  clone() { [ -d "$HERE/library/_repos/$1" ] && { echo "  ✓ kit $1"; return; }; git clone --depth 1 "$2" "$HERE/library/_repos/$1" >/dev/null 2>&1 && echo "  ✓ kit $1" || echo "  ✗ kit $1 ($2)"; }
  clone hyperframes-student-kit https://github.com/nateherkai/herk-edit-kit.git   # MIT (renamed from hyperframes-student-kit)
  clone motion-video-kit https://github.com/echris6/motion-video-kit.git                    # MIT
  clone awesome-opus-5-5-videos https://github.com/athemeroy/awesome-claude-5-5-videos.git    # CC BY 4.0
fi
if [[ " $* " == *" --whisper "* ]]; then bash "$HERE/scripts/setup_whisper.sh"; fi

[ $ok = 1 ] && echo "Listo. Abre Claude Code y pide un video: la skill se activa sola." || echo "Instala lo marcado con ✗ y vuelve a correr este comando."
