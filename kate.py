"""Kate / KWrite editor colour theme (KSyntaxHighlighting JSON) from palettes.py, same syntax roles as VS Code and
JetBrains. Output: out/Wallpaper<Name>.theme; apply.sh copies it to ~/.local/share/org.kde.syntax-highlighting/themes/."""
import json
from palettes import DIRECTIONS
from gen import OUT, RED, mix


def theme(d):
    s, fg, bg = d["syn"], d["fg"], d["bg"]
    st = lambda c, **kw: {"text-color": c, "selected-text-color": c, **kw}
    roles = dict(Normal=fg, Variable=fg, Operator=fg, Others=fg, Keyword=s["keyword"], ControlFlow=s["keyword"],
                 Function=s["function"], BuiltIn=s["type"], DataType=s["type"], Extension=s["type"],
                 Import=s["keyword"], Preprocessor=s["annotation"], Attribute=s["annotation"], Annotation=s["annotation"],
                 String=s["string"], VerbatimString=s["string"], SpecialString=s["string"], Char=s["string"],
                 SpecialChar=s["number"], DecVal=s["number"], BaseN=s["number"], Float=s["number"],
                 Constant=s["constant"], Comment=s["comment"], Documentation=s["comment"], CommentVar=s["annotation"],
                 RegionMarker=d["accent"], Information=s["comment"], Warning=s["annotation"], Alert=RED, Error=RED)
    styles = {}
    for name, c in roles.items():
        kw = {}
        if name in ("Keyword", "ControlFlow") and "keyword" in d["bold"] or name == "Function" and "function" in d["bold"]:
            kw["bold"] = True
        if name in ("Comment", "Documentation") and "comment" in d["italic"]:
            kw["italic"] = True
        if name in ("Alert", "Error"):
            kw["underline"] = True
        styles[name] = st(c, **kw)
    line = d["line"]; edge = mix(bg, d["muted"], .25)
    ed = dict(BackgroundColor=bg, CodeFolding=d["select_bg"], BracketMatching=d["select_bg"], CurrentLine=line,
              IconBorder=d["window"], IndentationLine=edge, LineNumbers=d["muted"], CurrentLineNumber=fg,
              MarkBookmark=d["accent"], MarkBreakpointActive=RED, MarkBreakpointReached=s["annotation"],
              MarkBreakpointDisabled=d["muted"], MarkExecution=s["string"], MarkWarning=s["annotation"], MarkError=RED,
              ModifiedLines=s["annotation"], ReplaceHighlight=mix(bg, s["string"], .25), SavedLines=s["string"],
              SearchHighlight=mix(bg, "#E8C547", .55), TextSelection=d["select_bg"], Separator=edge,
              SpellChecking=RED, TabMarker=edge, TemplateBackground=d["window"], TemplatePlaceholder=d["select_bg"],
              TemplateFocusedPlaceholder=d["select_bg"], TemplateReadOnlyPlaceholder=d["window"], WordWrapMarker=edge)
    # Kate files Java's modifiers and primitives (static, final, int) under "Data Type" and bolds the Javadoc first
    # sentence (JavadocFS); override both so Java reads as in IntelliJ / VS Code (checked on screen 19 Dec)
    doc = {k: v for k, v in styles["Documentation"].items()} | {"bold": False}
    custom = {"Java": {"Data Type": styles["Keyword"]}, "Javadoc": {"JavadocFS": doc, "Javadoc": doc}}
    return {"metadata": {"name": f"Wallpaper {d['name']}", "revision": 2, "license": "MIT", "author": "swayam"},
            "text-styles": styles, "editor-colors": ed, "custom-styles": custom}


def build():
    for d in DIRECTIONS.values():
        (OUT / f"Wallpaper{d['name']}.theme").write_text(json.dumps(theme(d), indent=2) + "\n")


if __name__ == "__main__":
    build()
