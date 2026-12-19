"""Build the Kuro icon theme (picked 19 Dec) into out/theme/Kuro: a full symlink mirror of Papirus-Light (dark panel
icons for the light Neko panel) in which only folder-type names (folder*, user-*, inode-directory) are real files:
Papirus blue folders recoloured to the cat (fur body, darker back, cloud paper, sky glyph), ears from 32 px up.
Why a full mirror and not a small theme that inherits Papirus: KDE's icon loader shortens a missing name inside the
first theme before it looks at inherited ones (network-wireless-100-locked -> ... -> network), so a small theme that
has any short name (network.svg) catches whole families of icons (19 Dec: every network icon became a folder).
With a mirror the first theme has every exact name Papirus-Light has. Check: kiconfinder6 <name>.
Installed by apply-icons.sh."""
import re, shutil
from pathlib import Path
from icons import FUR, FUR_BACK, EAR, CLOUD, SEL

H = Path(__file__).resolve().parent; THEME = H / "out/theme/Kuro"; PAP = Path("/usr/share/icons/Papirus")
SIZES = ["16x16", "22x22", "24x24", "32x32", "48x48", "64x64", "96x96", "128x128"]
COLOURS = ("adwaita|black|blue|bluegrey|breeze|brown|carmine|cyan|darkcyan|deeporange|green|grey|indigo|magenta|nordic|"
           "orange|palebrown|paleorange|pink|red|teal|violet|white|yaru|yellow|custom")
VARIANT = re.compile(rf"-({COLOURS})(-|\.)")     # Papirus' per-colour copies; only the generic names are needed
RECOLOUR = {"#4877b1": FUR_BACK, "#5294e2": FUR, "#e4e4e4": CLOUD, "#1d344f": SEL}


def ears(svg):
    """Two cat ears on the top corners of the front body (<rect fill=FUR>), scaled from the 64 px design (body 56 wide)."""
    m = re.search(rf'<rect style="fill:{FUR}" width="([\d.]+)" height="[\d.]+" x="([\d.]+)" y="([\d.]+)"[^>]*/>', svg)
    if not m or int(re.search(r'width="(\d+)"', svg).group(1)) < 32: return svg   # none on 16-24 px or open folders
    w, x, y = map(float, m.groups()); u = w / 56; r = x + w
    pt = lambda dx, dy, right=False: f"{(r - dx * u if right else x + dx * u):.2f},{y + dy * u:.2f}"
    ear = lambda R: f"M{pt(0, 3, R)} L{pt(.6, -17.4, R)} Q{pt(.8, -19.4, R)} {pt(2.4, -18.2, R)} L{pt(17, .5, R)} Z"
    inner = lambda R: f"M{pt(3.6, -2.5, R)} L{pt(4, -12.5, R)} L{pt(11.5, -2.5, R)} Z"
    add = (f'<path style="fill:{FUR}" d="{ear(False)} {ear(True)}"/>'
           f'<path style="fill:{EAR}" d="{inner(False)} {inner(True)}"/>')
    return svg[:m.end()] + add + svg[m.end():]


def recolour(svg):
    for a, b in RECOLOUR.items(): svg = svg.replace(a, b)
    return ears(svg)


LIGHT = Path("/usr/share/icons/Papirus-Light")
FOLDERISH = re.compile(r"^(folder|user-|inode-directory)")


def build():
    if THEME.exists(): shutil.rmtree(THEME)
    THEME.mkdir(parents=True); n = 0
    for entry in sorted(LIGHT.iterdir()):
        if entry.name == "index.theme": continue
        if entry.is_symlink() and "@2x" in entry.name:                 # NxN@2x -> NxN, keep relative
            (THEME / entry.name).symlink_to(entry.readlink()); continue
        if entry.name not in SIZES:
            (THEME / entry.name).symlink_to(entry.resolve()); continue
        for sub in sorted(entry.resolve().iterdir()):                  # a size we change: mirror it dir by dir
            if sub.name != "places":
                (THEME / entry.name).mkdir(exist_ok=True); (THEME / entry.name / sub.name).symlink_to(sub.resolve()); continue
            dst = THEME / entry.name / "places"; dst.mkdir(parents=True)
            for f in sorted(sub.resolve().iterdir()):
                text = f.resolve().read_text() if f.suffix == ".svg" else ""
                if FOLDERISH.match(f.name) and not VARIANT.search(f.name) and "#5294e2" in text:
                    (dst / f.name).write_text(recolour(text)); n += 1
                else:
                    (dst / f.name).symlink_to(f.resolve())
    index = (LIGHT / "index.theme").read_text().replace("Name=Papirus-Light", "Name=Kuro", 1)
    index = re.sub(r"Comment=.*", "Comment=Papirus-Light with cat-ear folders (Kuroneko)", index, count=1)
    (THEME / "index.theme").write_text(index)
    print(f"built {THEME} ({n} cat folders, mirror of Papirus-Light)")


if __name__ == "__main__":
    build()
