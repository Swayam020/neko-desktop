#!/usr/bin/env bash
# Put the Kuro icon theme on (Papirus + cat-ear folders) or take it off again.
# Also points IntelliJ, CLion, Docker Desktop and MySQL Workbench at theme icons (they use fixed icon files otherwise):
# the two JetBrains launchers are his own files (old Icon= lines saved), the other two get user-level copies.
# Usage: apply-icons.sh kuro | revert        (run build.py first: python3 build.py)
set -euo pipefail
H=$(dirname "$(readlink -f "$0")"); BK=$H/../backups; mkdir -p "$BK"; SAVE=$BK/icons-before.txt
DST=~/.local/share/icons/Kuro; APPS=~/.local/share/applications
OWN=(jetbrains-idea:intellij-idea jetbrains-clion:clion)                    # his launchers: change the Icon= line
COPY=(/usr/share/applications/docker-desktop.desktop:docker-desktop           # system launchers: user copy overrides
      /var/lib/snapd/desktop/applications/mysql-workbench-community_mysql-workbench-community.desktop:mysql-workbench)
get() { sed -n "s/^$1=//p" "$SAVE"; }

if [[ ! -f $SAVE ]]; then   # first run: remember what was there
  { echo "theme=$(kreadconfig6 --file kdeglobals --group Icons --key Theme)"
    for e in "${OWN[@]}"; do f=${e%%:*}; echo "icon_$f=$(sed -n 's/^Icon=//p' "$APPS/$f.desktop")"; done
    for e in "${COPY[@]}"; do f=$(basename "${e%%:*}"); [[ -e $APPS/$f ]] && echo "had_$f=1"; done; } > "$SAVE"
fi

if [[ ${1:-} == revert ]]; then
  /usr/libexec/plasma-changeicons "$(get theme)"
  for e in "${OWN[@]}"; do f=${e%%:*}; sed -i "s|^Icon=.*|Icon=$(get "icon_$f")|" "$APPS/$f.desktop"; done
  for e in "${COPY[@]}"; do f=$(basename "${e%%:*}"); [[ -n $(get "had_$f") ]] || \rm -f "$APPS/$f"; done
  \rm -rf "$DST"; kbuildsycoca6 >/dev/null 2>&1; echo "Icons back to $(get theme)."; exit 0
fi
[[ ${1:-} == kuro ]] || { echo "usage: $0 kuro|revert"; exit 1; }
[[ -f $H/out/theme/Kuro/index.theme ]] || { echo "run build.py first"; exit 1; }

\rm -rf "$DST"; mkdir -p "$(dirname "$DST")"; \cp -r "$H/out/theme/Kuro" "$DST"
for e in "${OWN[@]}"; do sed -i "s|^Icon=.*|Icon=${e##*:}|" "$APPS/${e%%:*}.desktop"; done
for e in "${COPY[@]}"; do src=${e%%:*}; [[ -f $src ]] || continue
  sed "s|^Icon=.*|Icon=${e##*:}|" "$src" > "$APPS/$(basename "$src")"; done
kbuildsycoca6 >/dev/null 2>&1
/usr/libexec/plasma-changeicons Kuro
# Kuro -> Kuro is no change to Plasma, so the panel would keep its cached icons after a rebuild: restart it
systemctl --user restart plasma-plasmashell.service
echo "Kuro icons on. Undo: $0 revert"
