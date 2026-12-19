"""Generate KDE colour schemes, Konsole schemes and a VS Code theme pack from palettes.py.
Output: out/Wallpaper<Name>.colors, out/wallpaper-<key>.colorscheme, out/wallpaper-themes.vsix (+ jetbrains.py, kate.py)"""
import configparser, json, zipfile
from pathlib import Path
from palettes import DIRECTIONS, contrast

VERSION = "0.1.16"   # bump on every theme change: VS Code keeps its cached theme while the version stays the same

OUT = Path(__file__).parent / "out"
RED, RED_LIGHT = "#B23A2E", "#D0574A"          # errors: the wallpaper has no red; kept recognisable
rgb = lambda h: ",".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))


def mix(a, b, t):
    pa, pb = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(pa, pb))


def kde(k, d):
    cp = configparser.ConfigParser(interpolation=None); cp.optionxform = str
    cp.read("/usr/share/color-schemes/BreezeLight.colors")        # keeps the effect sections as Breeze has them
    s = d["syn"]
    def group(sec, bg, alt, fg, inactive, active=None):
        cp[sec].update(BackgroundNormal=rgb(bg), BackgroundAlternate=rgb(alt), ForegroundNormal=rgb(fg),
                       ForegroundInactive=rgb(inactive), ForegroundActive=rgb(active or d["accent"]),
                       ForegroundLink=rgb(d["accent"]), ForegroundVisited=rgb(s["function"]),
                       ForegroundNegative=rgb(RED), ForegroundNeutral=rgb(s["number"]),
                       ForegroundPositive=rgb(s["string"]), DecorationFocus=rgb(d["accent"]),
                       DecorationHover=rgb(d["accent"]))
    dark_hdr = d["header"] == "#202828"
    hdr_accent = d.get("dark_accent", d["accent"])
    hdr_muted = mix(d["header_fg"], d["header"], 0.35)
    group("Colors:Window", d["window"], d["alt"], d["fg"], d["muted"])
    group("Colors:View", d["bg"], d["alt"], d["fg"], d["muted"])
    group("Colors:Button", d["alt"], d["header"] if not dark_hdr else d["window"], d["fg"], d["muted"])
    # 19 Dec contrast pass: the alternate selection was the light select_bg under white text (1.3:1), and the
    # link/state colours inside a selected row were near the selection colour itself, so they get light tints
    group("Colors:Selection", d["accent"], mix(d["accent"], "#000000", 0.12), "#FFFFFF",
          mix("#FFFFFF", d["accent"], 0.25), "#FFFFFF")
    cp["Colors:Selection"].update(ForegroundLink=rgb("#FFFFFF"), ForegroundVisited=rgb("#E4EDF1"),
                                  ForegroundNegative=rgb("#FFD2CC"), ForegroundNeutral=rgb("#FFE7B0"),
                                  ForegroundPositive=rgb("#E2F5C0"))
    for sec in ("Colors:Header", "Colors:Header][Inactive"):
        group(sec, d["header"], d["header"], d["header_fg"], hdr_muted, hdr_accent)
    group("Colors:Tooltip", "#202828", "#2A3434", "#E4EDF1", "#AFC0C4", "#B9D35A")
    group("Colors:Complementary", "#202828", "#2A3434", "#E4EDF1", "#AFC0C4", "#B9D35A")
    for sec in ("Colors:Header", "Colors:Header][Inactive", "Colors:Tooltip", "Colors:Complementary"):
        if dark_hdr or sec in ("Colors:Tooltip", "Colors:Complementary"):
            cp[sec].update(ForegroundLink=rgb("#8CC8F0"), ForegroundVisited=rgb("#B4BEEA"), ForegroundPositive=rgb("#9EB060"),
                           ForegroundNeutral=rgb("#E0B45A"), ForegroundNegative=rgb("#F07A6E"))
    cp["General"].update(ColorScheme=f"Wallpaper{d['name']}", Name=f"Wallpaper {d['name']}")
    cp["WM"].update(activeBackground=rgb(d["header"]), activeForeground=rgb(d["header_fg"]),
                    activeBlend=rgb(d["header_fg"]),   # Plasma derives Header][Inactive from inactive*
                    inactiveBackground=rgb(d["header"] if dark_hdr else d["window"]),
                    inactiveForeground=rgb(hdr_muted if dark_hdr else d["muted"]),
                    inactiveBlend=rgb(hdr_muted if dark_hdr else d["muted"]))
    with open(OUT / f"Wallpaper{d['name']}.colors", "w") as f:
        cp.write(f, space_around_delimiters=False)


def ansi(d):
    """Terminal colours 0-7 (black red green yellow blue magenta cyan grey); blue is the sky accent, since
    keyword is near-black in Kuroneko and folders/links would lose their colour."""
    s = d["syn"]
    return [d["fg"], RED, s["string"], s["number"], d["accent"], s["function"], s["type"], d["muted"]]


def konsole(k, d):
    base = ansi(d)
    bright = [mix(c, "#FFFFFF", 0.0) if i == 0 else mix(c, "#000000", 0.15) for i, c in enumerate(base)]
    lines = []
    def block(name, c, bold=False):
        lines.append(f"[{name}]\nColor={rgb(c)}\n" + ("Bold=true\n" if bold else ""))
    block("Background", d["bg"]); block("BackgroundIntense", d["alt"]); block("BackgroundFaint", d["bg"])
    block("Foreground", d["fg"]); block("ForegroundIntense", d["fg"], True); block("ForegroundFaint", d["muted"])
    for i, c in enumerate(base):
        block(f"Color{i}", c); block(f"Color{i}Intense", bright[i], i == 0); block(f"Color{i}Faint", mix(c, d["bg"], 0.2))   # 0.35 fell under 3:1 (19 Dec)
    lines.append(f"[General]\nBlur=false\nColorRandomization=false\nDescription=Wallpaper {d['name']}\nOpacity=1\nWallpaper=\n")
    (OUT / f"wallpaper-{k}.colorscheme").write_text("\n".join(lines))


def vscode(k, d):
    s, dark = d["syn"], d["header"] == "#202828"
    side_bg = "#26302F" if dark else d["window"]; side_fg = "#E4EDF1" if dark else d["fg"]
    chrome = dict(bg=d["header"], fg=d["header_fg"])
    c = {
        "editor.background": d["bg"], "editor.foreground": d["fg"], "editor.lineHighlightBackground": d["line"],
        "editor.selectionBackground": d["select_bg"], "editor.inactiveSelectionBackground": mix(d["select_bg"], d["bg"], 0.5),
        "editorLineNumber.foreground": mix(d["muted"], d["bg"], 0.35), "editorLineNumber.activeForeground": d["fg"],
        "editorCursor.foreground": d["accent"], "editorIndentGuide.background1": mix(d["muted"], d["bg"], 0.8),
        "editorWhitespace.foreground": mix(d["muted"], d["bg"], 0.7), "editorGutter.background": d["bg"],
        "activityBar.background": side_bg if dark else d["header"], "activityBar.foreground": side_fg if dark else d["fg"],
        "activityBar.inactiveForeground": mix(side_fg if dark else d["fg"], side_bg if dark else d["header"], 0.45),
        "activityBarBadge.background": d.get("dark_accent", d["accent"]), "activityBarBadge.foreground": "#202828" if dark else "#FFFFFF",
        "sideBar.background": side_bg, "sideBar.foreground": side_fg, "sideBarTitle.foreground": side_fg,
        "sideBarSectionHeader.background": side_bg, "sideBarSectionHeader.foreground": side_fg,
        "list.activeSelectionBackground": d["accent"], "list.activeSelectionForeground": "#FFFFFF",
        # VS Code 1.151 also colours the active editor tab label with list.inactiveSelectionForeground, so it must
        # read on the light tab too: dark sidebar gets a light sky selection pill with dark text
        "list.inactiveSelectionBackground": d["select_bg"] if dark else mix(d["accent"], side_bg, 0.75),
        "list.inactiveSelectionForeground": d["fg"],
        # 19 Dec: 1.151 also paints the focused row of light pop-up menus (agent mode picker) and secondary buttons
        # with the hover colour, so it is a translucent tint that reads on the dark sidebar and on light pop-ups
        "list.hoverBackground": d.get("dark_accent", d["accent"]) + "38",
        "button.secondaryBackground": mix(d["accent"], d["bg"], 0.82), "button.secondaryForeground": d["fg"],
        "button.secondaryHoverBackground": mix(d["accent"], d["bg"], 0.7),
        "titleBar.activeBackground": chrome["bg"], "titleBar.activeForeground": chrome["fg"],
        # unfocused: the same bar, not the light window colour. 1.151 dims the unfocused bar to 60% and the agent label
        # by 60% again, so its text (titleBar.inactiveForeground, and commandCenter.foreground for the label) is the bar's
        # extreme (white on ink) to stay over 3:1 after both (19 Dec)
        "titleBar.inactiveBackground": chrome["bg"],
        "titleBar.inactiveForeground": max(("#FFFFFF", "#000000"), key=lambda x: contrast(x, chrome["bg"])),
        "commandCenter.foreground": max(("#FFFFFF", "#000000"), key=lambda x: contrast(x, chrome["bg"])),  # agent label
        "statusBar.background": chrome["bg"], "statusBar.foreground": chrome["fg"],
        # 19 Dec: with no folder open VS Code fell back to its own purple status bar
        "statusBar.noFolderBackground": chrome["bg"], "statusBar.noFolderForeground": chrome["fg"],
        # bracket pairs in the palette's ink colours instead of VS Code's gold/purple/blue
        "editorBracketHighlight.foreground1": d["fg"], "editorBracketHighlight.foreground2": s["type"],
        "editorBracketHighlight.foreground3": s["field"],
        "tab.activeBackground": d["bg"], "tab.activeForeground": d["fg"], "tab.inactiveBackground": d["window"],
        "tab.inactiveForeground": d["muted"], "tab.activeBorderTop": d.get("dark_accent", d["accent"]),
        "tab.selectedBackground": d["bg"], "tab.selectedForeground": d["fg"],   # else derived from the dark list colours
        "tab.unfocusedActiveForeground": d["fg"], "tab.unfocusedInactiveForeground": d["muted"],
        "foreground": d["fg"], "descriptionForeground": d["muted"],
        "editorGroupHeader.tabsBackground": d["window"], "panel.background": d["bg"], "panel.border": d["header"],
        "terminal.background": d["bg"], "terminal.foreground": d["fg"], "focusBorder": d["accent"],
        "button.background": d["accent"], "button.foreground": "#FFFFFF", "textLink.foreground": d["accent"],
        "input.background": d["bg"], "dropdown.background": d["bg"], "widget.shadow": "#20282826",
        "editorError.foreground": RED, "editorWarning.foreground": s["number"], "editorInfo.foreground": d["accent"],
    }
    if dark:
        # 19 Dec, his pick: keep dark side bars beside the light editor and panel. VS Code 1.151 colours some text
        # with one key on both surfaces (active panel/Chat tab, git file names, descriptions), so those get the
        # mid tone of their hue that reads best on both (about 3.6:1 each side)
        def both(a, b, *more):
            return max((mix(a, b, t / 100) for t in range(101)),
                       key=lambda x: min(contrast(x, bg) for bg in (side_bg, d["bg"], *more)))
        # active tabs and selected git-coloured files also sit on the selection tint (Settings' User tab, Explorer)
        tab = both(d.get("dark_accent", d["accent"]), d["accent"], d["select_bg"])
        c.update({"modernSideBar.foreground": side_fg,          # chat welcome title in the Chat bar
                  "surface.foreground": d["fg"],                # floating bottom panel text, else sideBar.foreground
                  "modernTab.activeForeground": tab, "modernTab.hoverForeground": tab,
                  "textLink.foreground": tab, "textLink.activeForeground": tab,   # links sit in the side bar too
                  "gitDecoration.modifiedResourceForeground": both("#E0B45A", s["annotation"], d["select_bg"]),
                  "gitDecoration.untrackedResourceForeground": both("#9EB060", s["string"], d["select_bg"]),
                  "gitDecoration.addedResourceForeground": both("#9EB060", s["string"], d["select_bg"]),
                  "gitDecoration.ignoredResourceForeground": both("#AFC0C4", d["muted"], d["select_bg"]),
                  "descriptionForeground": both("#AFC0C4", d["muted"]),
                  # toolbar labels (branch picker, Chat footer) use the icon colour on the dark bars too
                  "icon.foreground": both("#AFC0C4", d["muted"]),
                  # text boxes are dark ink (his pick 19 Dec): the file chip in the Chat input inherits the bar's
                  # light text and has no key of its own. Find + palette fields go dark too; Settings keeps light boxes
                  "input.background": mix(side_bg, "#FFFFFF", 0.06), "input.foreground": side_fg,
                  "input.placeholderForeground": "#AFC0C4",
                  "settings.textInputBackground": d["bg"], "settings.textInputForeground": d["fg"],
                  "settings.numberInputBackground": d["bg"], "settings.numberInputForeground": d["fg"],
                  # commit/Chat boxes show their placeholder in the editor key, which empty editors use too; notices
                  # inside the Chat input take agentsChatInput.background, so they stay light where their text reads
                  "editor.placeholder.foreground": both("#AFC0C4", d["muted"], mix(side_bg, "#FFFFFF", 0.06)),
                  "agentsChatInput.background": d["bg"], "agentsChatInput.foreground": d["fg"]})
    def st(key):
        return " ".join(x for x, on in (("bold", key in d["bold"]), ("italic", key in d["italic"])) if on) or ""
    tok = lambda scope, key: {"scope": scope, "settings": {"foreground": s[key], "fontStyle": st(key)}}
    t = [tok(["keyword", "storage", "storage.modifier", "keyword.control", "keyword.other"], "keyword"),
         tok(["string", "string.quoted"], "string"), tok(["constant.numeric"], "number"),
         tok(["comment", "punctuation.definition.comment"], "comment"),
         tok(["entity.name.type", "entity.name.class", "support.class", "storage.type.java"], "type"),
         tok(["entity.name.function", "support.function", "meta.method-call"], "function"),
         tok(["storage.type.annotation", "meta.declaration.annotation", "punctuation.definition.annotation"], "annotation"),
         tok(["variable.other.object.property", "variable.other.member"], "field"),
         tok(["constant.language", "constant.other", "variable.other.constant"], "constant")]
    sem = {"class": s["type"], "interface": s["type"], "enum": s["type"], "type": s["type"], "typeParameter": s["type"],
           "method": {"foreground": s["function"], "bold": "function" in d["bold"]}, "function": s["function"],
           "property": s["field"], "annotation": s["annotation"], "enumMember": s["constant"],
           "*.static": {"italic": True}, "keyword": {"foreground": s["keyword"], "bold": "keyword" in d["bold"]}}
    return {"name": f"Wallpaper {d['name']}", "type": "light", "semanticHighlighting": True,
            "colors": c, "tokenColors": t, "semanticTokenColors": sem}


def vsix():
    pkg = {"name": "wallpaper-themes", "displayName": "Wallpaper Themes", "publisher": "swayam", "version": VERSION,
           "engines": {"vscode": "^1.80.0"}, "categories": ["Themes"],
           "contributes": {"themes": [{"label": f"Wallpaper {d['name']}", "uiTheme": "vs", "path": f"./themes/{k}.json"}
                                      for k, d in DIRECTIONS.items()]}}
    man = ('<?xml version="1.0" encoding="utf-8"?><PackageManifest Version="2.0.0" '
           'xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata>'
           f'<Identity Language="en-US" Id="wallpaper-themes" Version="{VERSION}" Publisher="swayam"/>'
           '<DisplayName>Wallpaper Themes</DisplayName><Description xml:space="preserve">Swayam wallpaper themes</Description>'
           '<Categories>Themes</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.80.0"/>'
           '</Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>'
           '<Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" '
           'Addressable="true"/></Assets></PackageManifest>')
    ct = ('<?xml version="1.0" encoding="utf-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension=".json" ContentType="application/json"/><Default Extension=".vsixmanifest" ContentType="text/xml"/></Types>')
    with zipfile.ZipFile(OUT / "wallpaper-themes.vsix", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct); z.writestr("extension.vsixmanifest", man)
        z.writestr("extension/package.json", json.dumps(pkg, indent=2))
        for k, d in DIRECTIONS.items():
            z.writestr(f"extension/themes/{k}.json", json.dumps(vscode(k, d), indent=2))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for k, d in DIRECTIONS.items():
        kde(k, d); konsole(k, d)
    vsix()
    import jetbrains; jetbrains.build()
    import kate; kate.build()
    print("\n".join(sorted(p.name for p in OUT.iterdir())))
