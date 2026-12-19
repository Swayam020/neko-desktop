#!/usr/bin/env bash
# Make one terminal look real: its starship prompt, its greeting (fastfetch config + logo) and the Konsole profile
# touches (cursor, line spacing, margin). ~/.bashrc already runs `fastfetch` and `starship init bash` with the
# default config paths, so it is not edited. Only the neko look has a fastfetch greeting.
# Usage: apply-terminal.sh neko | bg sora|seigaiha|washi|off | revert
#   bg   = Konsole background picture (bg/<name>.png + its colour scheme, copied into ~/.local/share/konsole)
#   revert = the starship + fastfetch configs from before the first apply, and no background picture
set -euo pipefail
T=$(dirname "$(readlink -f "$0")"); BK=$T/../backups; mkdir -p "$BK"
SS=~/.config/starship.toml; FF=~/.config/fastfetch; KD=~/.local/share/konsole; KP=$KD/Wallpaper.profile
bg_off() { sed -i 's/^ColorScheme=.*/ColorScheme=wallpaper-kuroneko/' "$KP"; \rm -rf "$KD"/wallpaper-kuroneko-*.colorscheme "$KD/backgrounds"; }
[[ -f $BK/starship.toml ]] || \cp "$SS" "$BK/starship.toml"
[[ -f $BK/fastfetch-config.jsonc ]] || \cp "$FF/config.jsonc" "$BK/fastfetch-config.jsonc"

if [[ ${1:-} == revert ]]; then
  \cp "$BK/starship.toml" "$SS"; \cp "$BK/fastfetch-config.jsonc" "$FF/config.jsonc"; \rm -f "$FF/neko-logo.txt"; bg_off
  echo "Reverted the prompt and greeting. Open a new Konsole window to see it."; exit 0
fi
if [[ ${1:-} == bg ]]; then
  B=${2:-}; [[ $B == off ]] && { bg_off; echo "Background picture removed. Open a new Konsole window to see it."; exit 0; }
  [[ -f $T/bg/$B.png ]] || { echo "usage: $0 bg sora|seigaiha|washi|off"; exit 1; }
  bg_off; mkdir -p "$KD/backgrounds"; \cp "$T/bg/$B.png" "$KD/backgrounds/$B.png"
  sed "s|^Wallpaper=.*|Wallpaper=$KD/backgrounds/$B.png|" "$T/bg/wallpaper-kuroneko-$B.colorscheme" > "$KD/wallpaper-kuroneko-$B.colorscheme"
  sed -i "s/^ColorScheme=.*/ColorScheme=wallpaper-kuroneko-$B/" "$KP"
  echo "Applied the $B background. Open a new Konsole window to see it."; exit 0
fi
[[ ${1:-} == neko ]] || { echo "usage: $0 neko | bg <name>|off | revert"; exit 1; }

\cp "$T/neko.toml" "$SS"
\cp "$T/neko-logo.txt" "$FF/neko-logo.txt"
sed "s|\"source\": \"[^\"]*neko-logo.txt\"|\"source\": \"$FF/neko-logo.txt\"|" "$T/neko-fastfetch.jsonc" > "$FF/config.jsonc"
# Konsole: cat-black cursor (his pick 19 Dec; sky-blue before, a Nord grey before that), a little line spacing and margin, as in the preview
sed -i -E 's/^CustomCursorColor=.*/CustomCursorColor=32,40,40/; s/^LineSpacing=.*/LineSpacing=2/; s/^TerminalMargin=.*/TerminalMargin=26/' "$KP"
echo "Applied the neko terminal. Open a new Konsole window to see it."
