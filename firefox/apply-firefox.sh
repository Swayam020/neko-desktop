#!/usr/bin/env bash
# Neko for Firefox. Run `python3 build.py` first, then close Firefox and:
#   apply-firefox.sh neko     copies out/chrome/ into the profile + user.js pref (stylesheets on)
#   apply-firefox.sh revert   removes the profile's chrome/ folder and our user.js line (Firefox back to its own look)
#   apply-firefox.sh test     opens a throwaway profile with the theme (your real Firefox untouched)
set -euo pipefail
HERE=$(dirname "$(readlink -f "$0")"); SRC=$HERE/out/chrome
PROF=~/.config/mozilla/firefox/$(sed -n '/^\[Install/,/^$/s/^Default=//p' ~/.config/mozilla/firefox/profiles.ini)
PREF='user_pref("toolkit.legacyUserProfileCustomizations.stylesheets", true);   // Neko theme (custom-theme/firefox)'
[[ -d $SRC ]] || { echo "run build.py first"; exit 1; }

case ${1:-} in
neko)
  pgrep -x firefox >/dev/null && { echo "Close Firefox first (it rewrites the profile on exit)."; exit 1; }
  [[ -e $PROF/chrome ]] && { echo "$PROF/chrome exists, not ours? move it away first"; exit 1; }
  \cp -r "$SRC" "$PROF/chrome"; grep -qF "$PREF" "$PROF/user.js" 2>/dev/null || echo "$PREF" >> "$PROF/user.js"
  echo "Firefox: Neko on. Start Firefox." ;;
revert)
  pgrep -x firefox >/dev/null && { echo "Close Firefox first."; exit 1; }
  \rm -rf "$PROF/chrome"; [[ -f $PROF/user.js ]] && sed -i '/Neko theme (custom-theme\/firefox)/d' "$PROF/user.js"
  [[ -s $PROF/user.js ]] || \rm -f "$PROF/user.js"; echo "Firefox: back to its own look." ;;
test)
  T=$(mktemp -d "${XDG_RUNTIME_DIR:-/tmp}/ff-neko.XXXX"); \cp -r "$SRC" "$T/chrome"; echo "$PREF" > "$T/user.js"
  firefox -no-remote -profile "$T" "${2:-about:home}" & echo "test profile: $T (delete when done)" ;;
*) sed -n '2,5p' "$0"; exit 1 ;;
esac
