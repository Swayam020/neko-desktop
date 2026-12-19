#!/usr/bin/env bash
# Put the Neko desktop on (title bars, taskbar style, cat menu button, taller panel, clock pills, 4-icon tray) or take it off again.
# The wallpaper is never touched. Old values are saved once in ../backups/desktop-before.txt.
# Usage: apply-desktop.sh neko | revert        (run build.py first: PYTHONPATH=. python3 build.py)
set -euo pipefail
H=$(dirname "$(readlink -f "$0")"); O=$H/out; BK=$H/../backups; mkdir -p "$BK"; SAVE=$BK/desktop-before.txt
AU=~/.local/share/aurorae/themes/Neko; PT=~/.local/share/plasma/desktoptheme/neko; ICON=~/.local/share/icons/neko-cat.svg
plasma() { qdbus-qt6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$1"; }
kwin_reload() { qdbus-qt6 org.kde.KWin /KWin reconfigure; }
deco() { kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 "$@"; }
panel_set() {  # $1 height, $2 launcher icon
  plasma "var p = panels()[0]; p.height = $1; var w = p.widgets('org.kde.plasma.kickoff')[0];
          w.currentConfigGroup = ['General']; w.writeConfig('icon', '$2'); w.reloadConfig();"
}
CLOCK=org.neko.clockpills   # clockpills/: time + date pills; replaces the stock clock, pager (one desktop) and show-desktop
widgets_neko() {
  kpackagetool6 -t Plasma/Applet -u "$H/clockpills" >/dev/null 2>&1 || kpackagetool6 -t Plasma/Applet -i "$H/clockpills" >/dev/null
  plasma "var p = panels()[0]; ['org.kde.plasma.pager', 'org.kde.plasma.digitalclock', 'org.kde.plasma.showdesktop']
          .forEach(function (t) { p.widgets(t).forEach(function (w) { w.remove(); }); });
          if (p.widgets('$CLOCK').length == 0) p.addWidget('$CLOCK');"
  tray "$TRAY_SHOWN" "$TRAY_HIDDEN" false   # scale-to-fit (32 px box) tried 19 Dec: too big; the tray only has 22 or 32, nothing between
}
tray() {   # $1 always-shown items, $2 always-hidden ones, $3 scale icons to fit (JS arrays); both were empty before Neko
  plasma "var t = panels()[0].widgets('org.kde.plasma.systemtray')[0]; t.currentConfigGroup = ['General'];
          t.writeConfig('shownItems', $1); t.writeConfig('hiddenItems', $2); t.writeConfig('scaleIconsToFit', $3); t.reloadConfig();"   # $3 true = icons fill the panel (32 px box), false = 22 px box (stock and Neko)
}
TRAY_SHOWN="['org.kde.plasma.networkmanagement', 'org.kde.plasma.volume', 'org.kde.plasma.bluetooth', 'org.kde.plasma.battery']"
# everything else the tray knows goes under the ^ arrow (notifications still pop up)
TRAY_HIDDEN="['org.kde.kdeconnect', 'org.kde.plasma.vault', 'org.kde.kscreen', 'org.kde.plasma.brightness', 'org.kde.plasma.cameraindicator',
  'org.kde.plasma.clipboard', 'org.kde.plasma.devicenotifier', 'org.kde.plasma.keyboardindicator', 'org.kde.plasma.keyboardlayout',
  'org.kde.plasma.manage-inputmethod', 'org.kde.plasma.mediacontroller', 'org.kde.plasma.notifications', 'org.kde.plasma.printmanager',
  'org.kde.plasma.weather', 'org.kde.plasma.dwellclicker']"
widgets_revert() {   # stock widgets come back with default settings (they had no custom ones)
  plasma "var p = panels()[0]; p.widgets('$CLOCK').forEach(function (w) { w.remove(); });
          if (p.widgets('org.kde.plasma.pager').length == 0) p.addWidget('org.kde.plasma.pager').index = 1;
          if (p.widgets('org.kde.plasma.digitalclock').length == 0) p.addWidget('org.kde.plasma.digitalclock');
          if (p.widgets('org.kde.plasma.showdesktop').length == 0) p.addWidget('org.kde.plasma.showdesktop');"
  kpackagetool6 -t Plasma/Applet -r $CLOCK >/dev/null 2>&1 || true
  tray "[]" "[]" false
}

if [[ ! -f $SAVE ]]; then   # first run: remember what was there
  { echo "theme=$(kreadconfig6 --file plasmarc --group Theme --key name)"
    for k in library theme BorderSize BorderSizeAuto; do echo "deco_$k=$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key $k)"; done
    plasma "var p = panels()[0]; var w = p.widgets('org.kde.plasma.kickoff')[0]; w.currentConfigGroup = ['General'];
            print('height=' + p.height + '\nicon=' + w.readConfig('icon', 'start-here'));"; } > "$SAVE"
fi

if [[ ${1:-} == revert ]]; then
  get() { sed -n "s/^$1=//p" "$SAVE"; }
  for k in library theme BorderSize BorderSizeAuto; do v=$(get deco_$k); if [[ -n $v ]]; then deco --key $k "$v"; else deco --key $k --delete; fi; done
  kwin_reload; plasma-apply-desktoptheme "$(get theme)"; panel_set "$(get height)" "$(get icon)"; widgets_revert
  \rm -rf "$AU" "$PT" "$ICON"; echo "Desktop back to how it was (title bars, taskbar, menu button, clock)."; exit 0
fi
[[ ${1:-} == neko ]] || { echo "usage: $0 neko|revert"; exit 1; }
[[ -d $O/aurorae/Neko && -d $O/desktoptheme/neko ]] || { echo "run build.py first"; exit 1; }

mkdir -p "$(dirname "$AU")" "$(dirname "$PT")" "$(dirname "$ICON")"
\rm -rf "$AU" "$PT"; \cp -r "$O/aurorae/Neko" "$AU"; \cp -r "$O/desktoptheme/neko" "$PT"; \cp "$O/neko-cat.svg" "$ICON"
deco --key library org.kde.kwin.aurorae; deco --key theme __aurorae__svg__Neko
deco --key BorderSize NoSides; deco --key BorderSizeAuto false; kwin_reload   # NoSides: Breeze only paints the dark header behind menus/toolbars with None/NoSides (Tiny left light-on-light text)
# re-apply after a rebuild: leave the theme, drop Plasma's cached copies, come back
[[ $(kreadconfig6 --file plasmarc --group Theme --key name) == neko ]] && plasma-apply-desktoptheme default >/dev/null
\rm -f ~/.cache/plasma_theme_neko*.kcache ~/.cache/plasma-svgelements-neko*
plasma-apply-desktoptheme neko
panel_set 58 "$ICON"; widgets_neko   # 58 + 5 px task padding: apps and cat ~40 px, his pick 19 Dec (64/10 = 28 apps + 46 cat rejected)
echo "Neko desktop on. Undo: $0 revert"
