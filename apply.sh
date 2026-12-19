#!/usr/bin/env bash
# Apply one wallpaper-theme direction to KDE colours, Konsole (colours + font), VS Code (theme + font) and
# IntelliJ + CLion (UI theme + editor scheme; editor font stays the bundled JetBrains Mono), Kate + KWrite (editor colours),
# GTK 3/4 apps + LibreOffice (gtk/: stylesheets on KDE's colors.css, LibreOffice on its GTK3 backend).
# Run `python3 gen.py` first.
# Usage: apply.sh aozora|komorebi|kuroneko | revert   (revert = Breeze Light + every other setting as before the first apply)
#        apply.sh ide nekodo|kuroneko|…   only VS Code, IntelliJ, CLion, Kate, KWrite (+ their editor font); KDE + Konsole untouched.
#        In ide mode Nekodo also sets IntelliJ/CLion's editor background image (pixel cat, 10%) via a -D line in *64.vmoptions.
set -euo pipefail
HERE=$(dirname "$(readlink -f "$0")"); OUT=$HERE/out; BK=$HERE/backups; mkdir -p "$BK"
K=${1:-}; IDE_ONLY=0; [[ $K == ide ]] && { IDE_ONLY=1; K=${2:-}; }; VS=~/.config/Code/User/settings.json; IDES=(IntelliJIdea2026.2 CLion2026.2)
pgrep -f '/opt/(idea|clion)/' >/dev/null && { echo "Close IntelliJ and CLion first."; exit 1; }
pgrep -x 'kate|kwrite' >/dev/null && { echo "Close Kate and KWrite first."; exit 1; }
KT=~/.local/share/org.kde.syntax-highlighting/themes
for i in "${IDES[@]}"; do for f in laf.xml colors.scheme.xml editor-font.xml; do
  [[ -f $BK/$i-$f ]] || \cp ~/.config/JetBrains/$i/options/$f "$BK/$i-$f"; done; done
vmopts() { ls ~/.config/JetBrains/$1/*64.vmoptions; }   # user vmoptions: holds the background-image -D line
[[ -f $BK/vscode-settings.json ]] || \cp "$VS" "$BK/vscode-settings.json"
[[ -f $BK/konsolerc ]] || \cp ~/.config/konsolerc "$BK/konsolerc"
for f in katerc kwriterc; do [[ -f $BK/$f ]] || \cp ~/.config/$f "$BK/$f"; done
for v in 3 4; do [[ -f $BK/gtk$v-gtk.css ]] || \cp ~/.config/gtk-$v.0/gtk.css "$BK/gtk$v-gtk.css"; done

if [[ $K == revert ]]; then
  plasma-apply-colorscheme BreezeLight
  kwriteconfig6 --file konsolerc --group "Desktop Entry" --key DefaultProfile "Titus Light.profile"
  \cp "$BK/vscode-settings.json" "$VS"
  for i in "${IDES[@]}"; do
    for f in laf.xml colors.scheme.xml editor-font.xml; do \cp "$BK/$i-$f" ~/.config/JetBrains/$i/options/$f; done
    sed -i '/idea.background.editor/d' "$(vmopts $i)"
    \rm -rf ~/.local/share/JetBrains/$i/wallpaper-theme
  done
  for f in katerc kwriterc; do \cp "$BK/$f" ~/.config/$f; done; \rm -f "$KT"/Wallpaper*.theme
  for v in 3 4; do \cp "$BK/gtk$v-gtk.css" ~/.config/gtk-$v.0/gtk.css; done; \rm -f ~/.config/environment.d/libreoffice.conf
  echo "Reverted KDE, Konsole, VS Code, IntelliJ, CLion, Kate, KWrite, GTK and LibreOffice."; exit 0
fi
read -r NAME FONT < <(cd "$HERE" && python3 -c "from palettes import DIRECTIONS as D; d=D['$K']; print(d['name'], d.get('family', d['font']))") \
  || { echo "usage: $0 aozora|komorebi|kuroneko|revert"; exit 1; }

if (( ! IDE_ONLY )); then
# KDE
mkdir -p ~/.local/share/color-schemes
\cp "$OUT/Wallpaper$NAME.colors" ~/.local/share/color-schemes/
plasma-apply-colorscheme BreezeLight >/dev/null   # same-name re-apply is a no-op, so an edited scheme would not load
plasma-apply-colorscheme "Wallpaper$NAME"
# The applier derives [Colors:Header][Inactive] from Window colours; copy the scheme's own one in, then reload
while IFS='=' read -r key val; do
  kwriteconfig6 --notify --file kdeglobals --group Colors:Header --group Inactive --key "$key" "$val"
done < <(sed -n '/^\[Colors:Header\]\[Inactive\]/,/^$/{/=/p}' "$OUT/Wallpaper$NAME.colors")
dbus-send --session --type=signal /KGlobalSettings org.kde.KGlobalSettings.notifyChange int32:0 int32:0
qdbus-qt6 org.kde.KWin /KWin reconfigure
# GTK: Breeze theme + our stylesheets (they only use KDE's colors.css names) + LibreOffice on its GTK3 backend (gtk/*)
gdbus call --session --dest org.kde.GtkConfig --object-path /GtkConfig --method org.kde.GtkConfig.setGtkTheme Breeze >/dev/null
for v in 3 4; do \cp "$HERE/gtk/gtk$v.css" ~/.config/gtk-$v.0/gtk.css; done
mkdir -p ~/.config/environment.d; \cp "$HERE/gtk/libreoffice.conf" ~/.config/environment.d/
# snaps (MySQL Workbench): snapd links the host gtk.css + settings.ini into the snap's home, not the colors.css it imports
for d in ~/snap/*/current/.config/gtk-3.0; do [[ -L $d/gtk.css ]] && ln -sfn ~/.config/gtk-3.0/colors.css "$d/colors.css"; done

# Konsole: profile "Wallpaper" = Titus Light + this colour scheme + this font
\cp "$OUT/wallpaper-$K.colorscheme" ~/.local/share/konsole/
P=~/.local/share/konsole/Wallpaper.profile
\cp ~/.local/share/konsole/"Titus Light.profile" "$P"
sed -i -E "s/^ColorScheme=.*/ColorScheme=wallpaper-$K/; s/^Name=.*/Name=Wallpaper/; s/^Font=[^,]*,/Font=$FONT,/" "$P"
# cursor in the palette's cursor colour (else the accent), spacing + margin as chosen for the neko terminal (terminal/apply-terminal.sh)
ACC=$(cd "$HERE" && python3 -c "from palettes import DIRECTIONS as D; h=D['$K'].get('cursor', D['$K']['accent']); print(','.join(str(int(h[i:i+2],16)) for i in (1,3,5)))")
sed -i -E "s/^CustomCursorColor=.*/CustomCursorColor=$ACC/; s/^LineSpacing=.*/LineSpacing=2/; s/^TerminalMargin=.*/TerminalMargin=26/" "$P"
kwriteconfig6 --file konsolerc --group "Desktop Entry" --key DefaultProfile "Wallpaper.profile"
fi

# VS Code: (re)install the theme pack, then select theme + font
code --install-extension "$OUT/wallpaper-themes.vsix" --force >/dev/null 2>&1
python3 -I - "$VS" "Wallpaper $NAME" "$FONT" <<'PY'
import re, sys
p, theme, font = sys.argv[1:]
s = open(p).read()
s = re.sub(r'("workbench.colorTheme":\s*)"[^"]*"', lambda m: f'{m.group(1)}"{theme}"', s)
fam = f"'{font}', monospace"
if '"editor.fontFamily"' in s:
    s = re.sub(r'("editor.fontFamily":\s*)"[^"]*"', lambda m: f'{m.group(1)}"{fam}"', s)
else:
    s = re.sub(r'\{', '{\n  "editor.fontFamily": "' + fam + '",', s, count=1)
open(p, "w").write(s)
PY
# IntelliJ + CLion: plugin jar into each IDE's plugins dir, then select its UI theme and editor scheme
for i in "${IDES[@]}"; do
  mkdir -p ~/.local/share/JetBrains/$i/wallpaper-theme/lib
  \cp "$OUT/wallpaper-theme-jetbrains.jar" ~/.local/share/JetBrains/$i/wallpaper-theme/lib/
  O=~/.config/JetBrains/$i/options
  printf '<application>\n  <component name="LafManager">\n    <laf themeId="swayam.wallpaper.%s" />\n  </component>\n</application>' "$K" > "$O/laf.xml"
  printf '<application>\n  <component name="EditorColorsManagerImpl">\n    <global_color_scheme name="Wallpaper %s" />\n  </component>\n</application>' "$NAME" > "$O/colors.scheme.xml"
  if (( IDE_ONLY )); then   # editor font follows the look (JetBrains Mono = the IDE default, so restore the backup)
    if [[ $FONT == JetBrains* ]]; then \cp "$BK/$i-editor-font.xml" "$O/editor-font.xml"
    else printf '<application>\n  <component name="DefaultFont">\n    <option name="VERSION" value="1" />\n    <option name="FONT_FAMILY" value="%s" />\n  </component>\n</application>' "$FONT" > "$O/editor-font.xml"; fi
    VM=$(vmopts $i); sed -i '/idea.background.editor/d' "$VM"
    if [[ $K == nekodo ]]; then
      CAT=~/.local/share/JetBrains/$i/wallpaper-theme/nekodo-cat.png; \cp "$OUT/nekodo-cat.png" "$CAT"
      echo "-Didea.background.editor=$CAT,10,PLAIN,BOTTOM_RIGHT" >> "$VM"
    fi
  fi
done
# Kate + KWrite: editor colour theme (KSyntaxHighlighting), auto light/dark pick off
mkdir -p "$KT"; \cp "$OUT/Wallpaper$NAME.theme" "$KT/"
for f in katerc kwriterc; do
  kwriteconfig6 --file $f --group "KTextEditor Renderer" --key "Auto Color Theme Selection" false
  kwriteconfig6 --file $f --group "KTextEditor Renderer" --key "Color Theme" "Wallpaper $NAME"
  if (( IDE_ONLY )); then   # same editor font as the IDEs (Kate's default otherwise)
    if [[ $FONT == JetBrains* ]]; then kwriteconfig6 --file $f --group "KTextEditor Renderer" --key "Text Font" --delete
    else kwriteconfig6 --file $f --group "KTextEditor Renderer" --key "Text Font" "$FONT,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; fi
  fi
done
echo "Applied Wallpaper $NAME (font: $FONT)."

