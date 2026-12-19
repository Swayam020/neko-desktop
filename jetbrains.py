"""IntelliJ + CLion theme plugin (Islands UI theme + editor colour scheme) from palettes.py.
Output: out/wallpaper-theme-jetbrains.jar, one theme per direction: themeId swayam.wallpaper.<key>,
editor scheme "Wallpaper <Name>". Installed by apply.sh.
Nekodo extras: side panels lighter than the page (d["side"]), paused-line colour (d["exec"]), pixel-paw breakpoint
icons (theme.json "icons"), and out/nekodo-cat.png, which apply.sh hands to IntelliJ's editor background image."""
import json, sys, zipfile
from pathlib import Path
from gen import OUT, RED, mix, ansi
from palettes import DIRECTIONS, contrast

sys.path += [str(Path(__file__).parent / "pointer"), str(Path(__file__).parent / "desktop")]   # appended: no shadowing

PATH = "#DFD3AC"   # sunlit stone path: search hits


def ui(d):
    dark = d["header"] == "#202828"
    frame = mix(d["window"], d["muted"], 0.12)
    hdr, hfg = d["header"], d["header_fg"]
    sel_inactive = mix(d["select_bg"], d["bg"], 0.5)
    sb = d.get("side", d["bg"])   # tool windows / tree; the editor page stays d["bg"]
    # grey info text also sits on the darker frame (status strip): darken it just enough for 4.5:1 there (19 Dec)
    info = next(mix(d["muted"], d["fg"], t / 100) for t in range(101) if contrast(mix(d["muted"], d["fg"], t / 100), frame) >= 4.5)
    return {
        "*": {"background": d["bg"], "foreground": d["fg"], "infoForeground": info,
              "selectionBackground": d["select_bg"], "selectionForeground": d["fg"],
              "selectionInactiveBackground": sel_inactive, "selectionInactiveForeground": d["fg"],
              "inactiveBackground": d["window"], "disabledBackground": d["window"],
              "borderColor": mix(d["muted"], d["bg"], 0.75), "separatorColor": mix(d["muted"], d["bg"], 0.75),
              "focusColor": d["accent"]},
        "MainWindow.background": frame, "ToolWindow.Stripe.background": frame, "StatusBar.background": frame,
        "StatusBar.borderColor": frame, "Island.borderColor": d["bg"],
        "MainToolbar": {"background": hdr, "inactiveBackground": hdr, "foreground": hfg, "borderColor": hdr,
                        "Icon": {"background": hdr, "hoverBackground": mix(hdr, hfg, 0.15),
                                 "pressedBackground": mix(hdr, hfg, 0.25)},
                        "Dropdown": {"foreground": hfg, "background": hdr, "hoverBackground": mix(hdr, hfg, 0.15),
                                     "transparentHoverBackground": mix(hdr, hfg, 0.15),
                                     "pressedBackground": mix(hdr, hfg, 0.25)}},
        "ToolWindow": {"background": sb, "Header.background": sb, "Header.inactiveBackground": sb,
                       "HeaderTab.underlineColor": d["accent"], "Button.selectedBackground": d["select_bg"],
                       "Button.selectedForeground": d["fg"], "Button.hoverBackground": mix(d["select_bg"], frame, 0.5)},
        "Editor.background": d["bg"], "EditorTabs": {"background": sb, "underlinedTabBackground": d["bg"],
                                                     "underlineColor": d["accent"], "hoverBackground": d["line"]},
        "Tree": {"background": sb, "foreground": d["fg"], "selectionBackground": d["select_bg"],
                 "selectionInactiveBackground": sel_inactive, "hoverBackground": d["line"]},
        "List": {"background": sb, "hoverBackground": d["line"], "selectionInactiveBackground": sel_inactive},
        "Panel.background": sb, "Popup.Header.activeBackground": d["window"],
        "Popup.Header.inactiveBackground": d["window"], "Popup.borderColor": mix(d["muted"], d["bg"], 0.6),
        "Button": {"default.startBackground": d["accent"], "default.endBackground": d["accent"],
                   "default.foreground": "#FFFFFF", "default.focusedBorderColor": d["accent"],
                   "default.startBorderColor": d["accent"], "default.endBorderColor": d["accent"]},
        "Component": {"focusColor": d["accent"], "focusedBorderColor": d["accent"]},
        "Link": {"activeForeground": d["accent"], "hoverForeground": d["accent"], "pressedForeground": d["accent"]},
        "Counter.background": d.get("dark_accent", d["accent"]), "Counter.foreground": "#202828" if dark else "#FFFFFF",
        "ProgressBar.progressColor": d["accent"], "ProgressBar.passedColor": d["syn"]["string"],
        "ProgressBar.failedColor": RED, "CompletionPopup.selectionBackground": d["select_bg"],
        "CompletionPopup.matchForeground": d["accent"], "SearchMatch.startBackground": PATH,
        "SearchMatch.endBackground": PATH, "ScrollBar.thumbColor": mix(d["muted"], d["bg"], 0.65),
        "ScrollBar.hoverThumbColor": mix(d["muted"], d["bg"], 0.45),
    }


def scheme(d):
    s, bg = d["syn"], d["bg"]
    colors = {"CARET_COLOR": d["accent"], "CARET_ROW_COLOR": d["line"], "SELECTION_BACKGROUND": d["select_bg"],
              "LINE_NUMBERS_COLOR": mix(d["muted"], bg, 0.35), "LINE_NUMBER_ON_CARET_ROW_COLOR": d["fg"],
              "GUTTER_BACKGROUND": bg, "INDENT_GUIDE": mix(d["muted"], bg, 0.8), "VISUAL_INDENT_GUIDE": mix(d["muted"], bg, 0.8),
              "SELECTED_INDENT_GUIDE": mix(d["muted"], bg, 0.5), "WHITESPACES": mix(d["muted"], bg, 0.7),
              "RIGHT_MARGIN_COLOR": mix(d["muted"], bg, 0.8), "METHOD_SEPARATORS_COLOR": mix(d["muted"], bg, 0.8),
              "TEARLINE_COLOR": mix(d["muted"], bg, 0.8), "CONSOLE_BACKGROUND_KEY": bg, "TAB_UNDERLINE": d["accent"],
              "ANNOTATIONS_COLOR": d["muted"], "ADDED_LINES_COLOR": mix(s["string"], bg, 0.45),
              "MODIFIED_LINES_COLOR": mix(d["accent"], bg, 0.45), "DELETED_LINES_COLOR": mix(RED, bg, 0.45)}
    style = lambda k: (1 if k in d["bold"] else 0) + (2 if k in d["italic"] else 0)
    syn = lambda k, extra=0: {"FOREGROUND": s[k], "FONT_TYPE": style(k) | extra}
    a = {"TEXT": {"FOREGROUND": d["fg"], "BACKGROUND": bg},
         "DEFAULT_KEYWORD": syn("keyword"), "DEFAULT_STRING": syn("string"), "DEFAULT_NUMBER": syn("number"),
         "DEFAULT_VALID_STRING_ESCAPE": syn("number", 1), "DEFAULT_LINE_COMMENT": syn("comment"),
         "DEFAULT_BLOCK_COMMENT": syn("comment"), "DEFAULT_DOC_COMMENT": syn("comment"),
         "DEFAULT_DOC_COMMENT_TAG": syn("comment", 1), "DEFAULT_CLASS_NAME": syn("type"),
         "DEFAULT_CLASS_REFERENCE": syn("type"), "DEFAULT_INTERFACE_NAME": syn("type"),
         "TYPE_PARAMETER_NAME_ATTRIBUTES": syn("type"), "DEFAULT_FUNCTION_DECLARATION": syn("function"),
         "DEFAULT_FUNCTION_CALL": syn("function"), "DEFAULT_INSTANCE_FIELD": syn("field"),
         "DEFAULT_STATIC_FIELD": syn("field", 2), "DEFAULT_CONSTANT": syn("constant", 2), "ENUM_CONST": syn("constant", 2),
         "DEFAULT_METADATA": syn("annotation"), "ANNOTATION_ATTRIBUTE_NAME_ATTRIBUTES": syn("field"),
         "DEFAULT_PARAMETER": {"FOREGROUND": d["fg"]}, "DEFAULT_LOCAL_VARIABLE": {"FOREGROUND": d["fg"]},
         "ERRORS_ATTRIBUTES": {"EFFECT_COLOR": RED, "EFFECT_TYPE": 2},
         "WARNING_ATTRIBUTES": {"BACKGROUND": mix(s["number"], bg, 0.88), "EFFECT_COLOR": s["number"], "EFFECT_TYPE": 2},
         "DEPRECATED_ATTRIBUTES": {"EFFECT_COLOR": d["muted"], "EFFECT_TYPE": 3},
         "TODO_DEFAULT_ATTRIBUTES": {"FOREGROUND": s["annotation"], "FONT_TYPE": 3},
         "IDENTIFIER_UNDER_CARET_ATTRIBUTES": {"BACKGROUND": mix(d["select_bg"], bg, 0.4)},
         "WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES": {"BACKGROUND": mix(s["string"], bg, 0.82)},
         "SEARCH_RESULT_ATTRIBUTES": {"BACKGROUND": PATH}, "TEXT_SEARCH_RESULT_ATTRIBUTES": {"BACKGROUND": PATH},
         "WRITE_SEARCH_RESULT_ATTRIBUTES": {"BACKGROUND": PATH},
         "HYPERLINK_ATTRIBUTES": {"FOREGROUND": d["accent"], "EFFECT_COLOR": d["accent"], "EFFECT_TYPE": 1},
         "MATCHED_BRACE_ATTRIBUTES": {"BACKGROUND": d["select_bg"], "FONT_TYPE": 1},
         "UNMATCHED_BRACE_ATTRIBUTES": {"BACKGROUND": mix(RED, bg, 0.8)},
         "FOLDED_TEXT_ATTRIBUTES": {"FOREGROUND": d["muted"], "BACKGROUND": d["alt"]}}
    if "exec" in d:   # paused line in the debugger
        a["EXECUTIONPOINT_ATTRIBUTES"] = {"BACKGROUND": d["exec"], "ERROR_STRIPE_COLOR": d.get("dark_accent", d["accent"])}
    for name, c in zip(("BLACK", "RED", "GREEN", "YELLOW", "BLUE", "MAGENTA", "CYAN", "GRAY"), ansi(d)):
        a[f"CONSOLE_{name}_OUTPUT"] = {"FOREGROUND": c}
    a["CONSOLE_NORMAL_OUTPUT"] = {"FOREGROUND": d["fg"]}; a["CONSOLE_ERROR_OUTPUT"] = {"FOREGROUND": RED}
    hexv = lambda v: v.lstrip("#") if isinstance(v, str) else str(v)
    opt = lambda k, v: f'    <option name="{k}" value="{hexv(v)}"/>'
    xml = [f'<scheme name="Wallpaper {d["name"]}" version="142" parent_scheme="Default">', "  <colors>"]
    xml += [opt(k, v) for k, v in colors.items()] + ["  </colors>", "  <attributes>"]
    for k, vals in a.items():
        xml += [f'    <option name="{k}">', "      <value>"] + ["  " + opt(x, y) for x, y in vals.items()] + \
               ["      </value>", "    </option>"]
    return "\n".join(xml + ["  </attributes>", "</scheme>", ""])


PAWS = {"breakpoint": ("#B23A2E", 1), "breakpointValid": ("#B23A2E", 1), "breakpointDisabled": ("#5D6A6C", .45),
        "breakpointMuted": ("#8D9696", 1), "breakpointMutedDisabled": ("#8D9696", .45)}


def paw_svg(col, op):
    from pixel import PAW, grid
    rects = "".join(f'<rect x="{c + 1}" y="{r + 2}" width="1" height="1"/>' for r, row in enumerate(grid(PAW))
                    for c, on in enumerate(row) if on)
    return (f'<svg width="14" height="14" viewBox="0 0 14 14" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges">'
            f'<g fill="{col}" fill-opacity="{op}">{rects}</g></svg>')


def cat_png():
    """Pixel cat for the editor background (apply.sh sets it at 10% opacity: every syntax colour stays >= 4.5:1 over it)."""
    from PIL import Image
    from parts import cat_grid
    g = cat_grid(); px = 8; im = Image.new("RGBA", (max(map(len, g)) * px + 24, len(g) * px + 24))
    for r, row in enumerate(g):
        for c, on in enumerate(row):
            if on: im.paste((0x20, 0x28, 0x28, 255), (c * px, r * px, (c + 1) * px, (r + 1) * px))
    im.save(OUT / "nekodo-cat.png")


def build():
    ext = "".join(f'\n    <themeProvider id="swayam.wallpaper.{k}" path="/themes/{k}.theme.json" targetUi="islands"/>'
                  f'\n    <bundledColorScheme path="/themes/{k}"/>' for k in DIRECTIONS)
    plugin = f"""<idea-plugin>
  <id>swayam.wallpaper-theme</id>
  <name>Wallpaper Themes</name>
  <version>0.1.0</version>
  <vendor>swayam</vendor>
  <description>Light themes made from the Black Cat Blue Sky wallpaper: Aozora, Komorebi, Kuroneko, Nekodo.</description>
  <idea-version since-build="262"/>
  <depends>com.intellij.modules.platform</depends>
  <extensions defaultExtensionNs="com.intellij">{ext}
  </extensions>
</idea-plugin>
"""
    with zipfile.ZipFile(OUT / "wallpaper-theme-jetbrains.jar", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("META-INF/plugin.xml", plugin)
        for k, d in DIRECTIONS.items():
            theme = {"name": f"Wallpaper {d['name']}", "dark": False, "author": "swayam",
                     "parentTheme": "Islands Light", "editorScheme": f"/themes/{k}.xml", "ui": ui(d)}
            if k == "nekodo":
                theme["icons"] = {f"/expui/breakpoints/{n}.svg": f"/themes/nekodo/{n}.svg" for n in PAWS}
                for n, (col, op) in PAWS.items(): z.writestr(f"themes/nekodo/{n}.svg", paw_svg(col, op))
            z.writestr(f"themes/{k}.theme.json", json.dumps(theme, indent=2))
            z.writestr(f"themes/{k}.xml", scheme(d))
    cat_png(); print(OUT / "wallpaper-theme-jetbrains.jar")


if __name__ == "__main__":
    build()
