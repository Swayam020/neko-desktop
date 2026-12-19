"""Icon directions for the Kuroneko desktop. Each direction = an app-icon base theme + its own folder colour.
  kuro  Papirus apps; charcoal (cat-fur) folders with two cat ears, sky glyphs   (recoloured Papirus folders)
  sora  Tela-circle apps, every app in a round badge; folders in wallpaper sky  (recoloured Tela-circle)
  mori  Breeze apps as now; leaf-green folders with a small leaf on the tab      (recoloured Breeze folders)
get(direction, kind, key) returns a file for the mockups; recoloured copies are written to out/<direction>/.
Every colour is a sampled wallpaper colour (../palettes.py)."""
from pathlib import Path

H = Path(__file__).resolve().parent; OUT = H / "out"
PAP = Path("/usr/share/icons/Papirus/64x64"); TELA = Path.home() / ".local/share/icons/Tela-circle-purple/scalable"
BRZ = Path("/usr/share/icons/breeze"); HICOLOR = [Path(p) for p in (
    "/usr/share/icons/hicolor/scalable/apps", "/usr/share/icons/hicolor/256x256/apps", "/usr/share/icons/hicolor/128x128/apps",
    "/usr/share/icons/hicolor/48x48/apps", str(Path.home() / ".local/share/icons/hicolor/256x256/apps"),
    str(Path.home() / ".local/share/flatpak/exports/share/icons/hicolor/scalable/apps"),
    str(Path.home() / ".local/share/flatpak/exports/share/icons/hicolor/128x128/apps"), "/usr/share/pixmaps")]
FUR, FUR_BACK, EAR, CLOUD, SEL = "#202828", "#334040", "#4C5B5C", "#E4EDF1", "#CBE4F6"
SKY, LEAF, LEAF_DARK = "#309CDC", "#57915B", "#396649"

# pinned taskbar apps, in panel order: label, icon names to try, the app's own icon (used when no theme has one)
APPS = [("Settings", ["preferences-system", "systemsettings"], None),
        ("Dolphin", ["org.kde.dolphin", "system-file-manager"], None), ("Firefox", ["firefox"], None),
        ("Chrome", ["google-chrome"], "/opt/google/chrome/product_logo_256.png"),
        ("IntelliJ", ["intellij-idea", "idea"], "/opt/idea/bin/idea.svg"), ("CLion", ["clion"], "/opt/clion/bin/clion.svg"),
        ("Discover", ["plasmadiscover", "org.kde.discover"], None),
        ("Docker", ["docker-desktop", "docker"], "/opt/docker-desktop/share/icon.original.png"),
        ("Konsole", ["utilities-terminal", "org.kde.konsole"], None),
        ("Workbench", ["mysql-workbench"], "/var/lib/snapd/snap/mysql-workbench-community/current/meta/gui/icon.png"),
        ("Postman", ["com.getpostman.Postman", "postman"], None), ("Steam", ["steam"], None),
        ("Claude", ["claude-desktop", "claude"], None)]
FOLDERS = [("Desktop", "desktop"), ("Documents", "documents"), ("Downloads", "download"), ("Music", "music"),
           ("Pictures", "pictures"), ("Videos", "videos"), ("Templates", "templates"), ("Public", "public"),
           ("work", ""), ("hub", ""), ("projects", "development")]
FILES = [("Main.java", "text-x-java"), ("notes.md", "text-markdown"), ("report.pdf", "application-pdf"),
         ("backup.tar.gz", "application-x-compressed-tar"), ("build.sh", "application-x-shellscript"),
         ("wallpaper.png", "image-png")]

APP_DIRS = {"kuro": [PAP / "apps"], "sora": [TELA / "apps"], "mori": [BRZ / "apps/48"]}
MIME_DIRS = {"kuro": [PAP / "mimetypes"], "sora": [TELA / "mimetypes"], "mori": [BRZ / "mimetypes/64"]}


def find(dirs, names):
    for name in names:
        for d in dirs:
            for ext in (".svg", ".png"):
                if (p := d / f"{name}{ext}").exists(): return p.resolve()
    return None


def kuro_folder(svg):
    """Papirus folder -> cat head: fur body with two ears on its top corners, darker back, cloud paper, sky glyph."""
    ears = (f'<path style="fill:{FUR}" d="M4,24 L4.6,3.6 Q4.8,1.6 6.4,2.8 L21,21.5 Z M60,24 L59.4,3.6 Q59.2,1.6 57.6,2.8 L43,21.5 Z"/>'
            f'<path style="fill:{EAR}" d="M7.6,18.5 L8,8.5 L15.5,18.5 Z M56.4,18.5 L56,8.5 L48.5,18.5 Z"/>')
    svg = svg.replace("#4877b1", FUR_BACK).replace("#5294e2", FUR).replace("#e4e4e4", CLOUD).replace("#1d344f", SEL)
    if FUR_BACK not in svg: return svg                    # not folder-shaped (Papirus draws Desktop as a monitor)
    i = svg.index("/>", svg.index(f"fill:{FUR}")) + 2     # right after the front body, under the glyph
    return svg[:i] + ears + svg[i:]


def mori_folder(svg):
    """Breeze folder (draws in the KDE accent colour) -> fixed leaf green, plus a leaf on the back tab."""
    leaf = (f'<path style="fill:{LEAF_DARK}" d="M46,15 C46,8.5 51,4 58.5,4 C58.5,10.5 53.5,15 46,15 Z"/>'
            f'<path style="fill:none;stroke:#ffffff;stroke-opacity:.55;stroke-width:1.1" d="M47.5,13.5 L56.5,5.8"/>')
    svg = svg.replace("#3daee9", LEAF)
    return svg.replace("</svg>", leaf + "</svg>")


def folder(direction, key):
    name = f"folder-{key}" if key else "folder"
    if direction == "kuro":
        src = find([PAP / "places"], [f"folder-blue-{key}" if key else "folder-blue", "folder-blue"]); fix = kuro_folder
    elif direction == "sora":
        src = find([TELA / "places"], [name, "folder"]); fix = lambda s: s.replace("#7e57c2", SKY)
    else:
        src = find([BRZ / "places/64"], [name, "folder"]); fix = mori_folder
    out = OUT / direction / f"{name}.svg"; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(fix(src.read_text())); return out


def get(direction, kind, key):
    if kind == "folder": return folder(direction, key)
    if kind == "mime": return find(MIME_DIRS[direction] + [BRZ / "mimetypes/64"], [key])
    names, own = next((n, o) for label, n, o in APPS if label == key)
    p = find(APP_DIRS[direction], names) or (Path(own) if own and Path(own).exists() else None)
    if direction == "sora" and p and p.suffix == ".svg" and "#7e57c2" in (t := p.read_text()):   # Tela's theme colour
        p = OUT / "sora/apps" / p.name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t.replace("#7e57c2", SKY))
    return p or find(HICOLOR + [BRZ / "apps/48"], names)


if __name__ == "__main__":
    for d in ("kuro", "sora", "mori"):
        miss = [f"{k}:{x}" for k, xs in (("app", [a[0] for a in APPS]), ("folder", [f[1] for f in FOLDERS]),
                                          ("mime", [f[1] for f in FILES])) for x in xs if not get(d, k, x)]
        print(d, "missing:", miss or "none")
