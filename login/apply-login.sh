#!/usr/bin/env bash
# Neko Pixel login + lock screen. Run `python3 build.py` first.
#   apply-login.sh lock          lock screen: plugin into ~/.local/share/plasma/wallpapers, kscreenlockerrc mode=lock (no sudo)
#   apply-login.sh avatar        pixel-cat face as your account picture (AccountsService; the greeter reads it) (no sudo)
#   pkexec bash apply-login.sh login   login screen: plugin into /usr/share/plasma/wallpapers, /etc/plasmalogin.conf [Greeter]
#   apply-login.sh lock-revert | avatar-revert ;  pkexec bash apply-login.sh login-revert
# Old values: backups/login-before.txt (user parts), /etc/plasmalogin.conf.neko-bak (root part).
set -euo pipefail
HERE=$(dirname "$(readlink -f "$0")"); ID=org.neko.pixelsky; PKG=$HERE/out/$ID; BK=$HERE/../backups; mkdir -p "$BK"
LR=kscreenlockerrc; ACC=/org/freedesktop/Accounts/User$(id -u "${PKEXEC_UID:-$(id -u)}")

case ${1:-} in
lock)
  [[ -f $BK/login-before.txt ]] || { echo "lock_plugin=$(kreadconfig6 --file $LR --group Greeter --key WallpaperPlugin)" > "$BK/login-before.txt"
    echo "avatar=$(busctl get-property org.freedesktop.Accounts "$ACC" org.freedesktop.Accounts.User IconFile | cut -d'"' -f2)" >> "$BK/login-before.txt"; }
  D=~/.local/share/plasma/wallpapers/$ID; \rm -rf "$D"; mkdir -p "$(dirname "$D")"; \cp -r "$PKG" "$D"
  kwriteconfig6 --file $LR --group Greeter --key WallpaperPlugin $ID
  kwriteconfig6 --file $LR --group Greeter --group Wallpaper --group $ID --group General --key mode lock
  echo "Lock screen: Neko Pixel (napping cat). Try it: Meta+L." ;;
lock-revert)
  old=$(sed -n 's/^lock_plugin=//p' "$BK/login-before.txt")
  if [[ -n $old ]]; then kwriteconfig6 --file $LR --group Greeter --key WallpaperPlugin "$old"; else kwriteconfig6 --file $LR --group Greeter --key WallpaperPlugin --delete; fi
  kwriteconfig6 --file $LR --group Greeter --group Wallpaper --group $ID --group General --key mode --delete
  \rm -rf ~/.local/share/plasma/wallpapers/$ID; echo "Lock screen back to default." ;;
avatar)
  \cp "$HERE/out/face.png" ~/.face.icon
  busctl call org.freedesktop.Accounts "$ACC" org.freedesktop.Accounts.User SetIconFile s "$HOME/.face.icon"
  echo "Account picture: pixel cat." ;;
avatar-revert)
  busctl call org.freedesktop.Accounts "$ACC" org.freedesktop.Accounts.User SetIconFile s ""; \rm -f ~/.face.icon
  echo "Account picture removed (default silhouette)." ;;
login|login-revert)
  [[ $EUID -eq 0 ]] || { echo "Needs root: pkexec bash $0 $1"; exit 1; }
  C=/etc/plasmalogin.conf; S=/usr/share/plasma/wallpapers/$ID
  if [[ $1 == login ]]; then
    [[ -f $C.neko-bak ]] || \cp -p $C $C.neko-bak
    \rm -rf "$S"; \cp -r "$PKG" "$S"; chmod -R a+rX "$S"; restorecon -R "$S" 2>/dev/null || true
    kwriteconfig6 --file $C --group Greeter --key WallpaperPluginId $ID
    kwriteconfig6 --file $C --group Greeter --group Wallpaper --group $ID --group General --key mode login
    echo "Login screen: Neko Pixel (cat sitting). Shows at next login/logout."
  else
    [[ -f $C.neko-bak ]] && \cp -p $C.neko-bak $C; \rm -rf "$S"; echo "Login screen back to before."
  fi ;;
*) sed -n '2,7p' "$0"; exit 1 ;;
esac
