#!/usr/bin/env bash
# Put the Neko-Pixel cursor theme on, or put the old one back.
# Usage: apply-pointer.sh pixel | revert        (run build.py first: python3 build.py)
set -euo pipefail
H=$(dirname "$(readlink -f "$0")"); BK=$H/../backups; mkdir -p "$BK"; SAVE=$BK/pointer-before.txt
DST=~/.local/share/icons/Neko-Pixel
LINK=~/.icons/Neko-Pixel   # Plasma's cursor list only scans ~/.icons, not ~/.local/share/icons
get() { sed -n "s/^$1=//p" "$SAVE"; }

if [[ ! -f $SAVE ]]; then   # first run: remember what was there
  { echo "theme=$(kreadconfig6 --file kcminputrc --group Mouse --key cursorTheme)"
    echo "size=$(kreadconfig6 --file kcminputrc --group Mouse --key cursorSize)"; } > "$SAVE"
fi

if [[ ${1:-} == revert ]]; then
  plasma-apply-cursortheme "$(get theme)"; \rm -rf "$DST"; \rm -f "$LINK"; echo "Pointer back to $(get theme)."; exit 0
fi
[[ ${1:-} == pixel ]] || { echo "usage: $0 pixel|revert"; exit 1; }
[[ -f $H/out/theme/Neko-Pixel/index.theme ]] || { echo "run build.py first"; exit 1; }

\rm -rf "$DST"; mkdir -p "$(dirname "$DST")"; \cp -r "$H/out/theme/Neko-Pixel" "$DST"
mkdir -p ~/.icons; ln -sfn "$DST" "$LINK"
plasma-apply-cursortheme Neko-Pixel
echo "Neko-Pixel pointer on (apps started before this may keep the old one until restarted). Undo: $0 revert"
