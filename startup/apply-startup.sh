#!/usr/bin/env bash
# Put the Neko Pixel startup on, or put the old one back. Two parts (run build.py first: python3 build.py):
#   apply-startup.sh splash | splash-revert    Plasma splash after login (per-user, no sudo)
#   sudo apply-startup.sh boot | boot-revert   boot splash (Plymouth): installs the script plugin, rebuilds the
#                                              boot image with dracut (about a minute)
set -euo pipefail
H=$(dirname "$(readlink -f "$0")"); BK=$H/../backups; SAVE=$BK/startup-before.txt
LNF=org.neko.pixel; PLY=neko-pixel; PLYDIR=/usr/share/plymouth/themes/$PLY
get() { sed -n "s/^$1=//p" "$SAVE"; }

case ${1:-} in
splash|splash-revert)
  [[ $EUID -ne 0 ]] || { echo "run the splash part as yourself, not sudo"; exit 1; }
  DST=~/.local/share/plasma/look-and-feel/$LNF; mkdir -p "$BK"
  if [[ ! -f $SAVE ]] || ! grep -q '^splash=' "$SAVE"; then   # first run: remember what was there
    { echo "splash=$(kreadconfig6 --file ksplashrc --group KSplash --key Theme)"
      echo "engine=$(kreadconfig6 --file ksplashrc --group KSplash --key Engine)"; } >> "$SAVE"
  fi
  if [[ $1 == splash-revert ]]; then
    kwriteconfig6 --file ksplashrc --group KSplash --key Theme "$(get splash)"
    kwriteconfig6 --file ksplashrc --group KSplash --key Engine "$(get engine)"
    \rm -rf "$DST"; echo "Plasma splash back to $(get splash)."; exit 0
  fi
  [[ -f $H/out/ksplash/$LNF/contents/splash/Splash.qml ]] || { echo "run build.py first"; exit 1; }
  \rm -rf "$DST"; mkdir -p "$(dirname "$DST")"; \cp -r "$H/out/ksplash/$LNF" "$DST"
  kwriteconfig6 --file ksplashrc --group KSplash --key Theme $LNF
  kwriteconfig6 --file ksplashrc --group KSplash --key Engine KSplashQML
  echo "Neko Pixel Plasma splash on (shows at next login). Test now: ksplashqml $DST --test. Undo: $0 splash-revert" ;;
boot|boot-revert)
  [[ $EUID -eq 0 ]] || { echo "the boot part needs sudo: sudo $0 $1"; exit 1; }
  if [[ $1 == boot-revert ]]; then
    old=$(get boot); plymouth-set-default-theme -R "${old:-bgrt}"; \rm -rf "$PLYDIR"; echo "Boot splash back to ${old:-bgrt}."; exit 0
  fi
  [[ -f $H/out/plymouth/$PLY/$PLY.script ]] || { echo "run build.py first"; exit 1; }
  grep -q '^boot=' "$SAVE" 2>/dev/null || echo "boot=$(plymouth-set-default-theme)" >> "$SAVE"
  rpm -q plymouth-plugin-script >/dev/null || dnf install -y plymouth-plugin-script
  \rm -rf "$PLYDIR"; \cp -r "$H/out/plymouth/$PLY" "$PLYDIR"; chmod -R a+rX "$PLYDIR"; restorecon -R "$PLYDIR"
  plymouth-set-default-theme -R $PLY
  echo "Neko Pixel boot splash on (shows at next boot). Undo: sudo $0 boot-revert" ;;
*) echo "usage: $0 splash|splash-revert   or   sudo $0 boot|boot-revert"; exit 1 ;;
esac
