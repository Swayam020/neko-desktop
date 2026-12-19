"""Build the Neko-Pixel cursor theme (he picked Pixel, 19 Dec) into out/theme/Neko-Pixel as Xcursor files only.
Why no SVG (cursors_scalable): a pixel is 1.5 units of the 32-unit canvas, so Plasma's smooth SVG scaling would blur
every edge. Instead each cursor is drawn once at 4x by Chrome (exact pixels), sliced, and scaled down with
nearest-neighbour to every size, so all apps (KWin, Qt, GTK, XWayland) get the same crisp cursor.
Names Breeze has that we don't draw (pencil, zoom, colour picker...) fall back to breeze_cursors via Inherits.
python3 build.py, then bash apply-pointer.sh pixel|revert."""
import shutil, struct, subprocess, sys
from pathlib import Path
from PIL import Image

H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from cursors import draw                    # noqa: E402
from pixel import BAR_FRAMES                # noqa: E402

THEME = H / "out/theme/Neko-Pixel"; WORK = H / "out/render"; CHROME = "/usr/bin/google-chrome"
BREEZE = Path("/usr/share/icons/breeze_cursors/cursors")
NOMINAL = [24, 30, 36, 48, 60, 72, 96]      # image = nominal * 4/3, like Breeze (size 24 -> 32 px canvas)
CELL, COLS = 128, 8                         # 4x render
HOT = dict(default=(5, 3), pointer=(5, 3), progress=(5, 3), help=(5, 3), copy=(5, 3), alias=(5, 3))
DELAY = 180                                 # ms per busy frame: the bar fills in 0.9 s
# our file for each Breeze file name; Breeze's own symlinks (hand2 -> pointer, ...) are copied as they are
MAP = {"default": "default", "context-menu": "default", "center_ptr": "default", "pointer": "pointer",
       "progress": "progress", "wait": "wait", "text": "text", "vertical-text": "text", "help": "help", "copy": "copy",
       "alias": "alias", "openhand": "openhand", "dnd-move": "closedhand", "fleur": "move", "all-scroll": "move",
       "not-allowed": "not-allowed", "no-drop": "not-allowed", "dnd-no-drop": "not-allowed", "crosshair": "crosshair",
       "cell": "crosshair", "size_hor": "size_hor", "left_side": "size_hor", "right_side": "size_hor",
       "col-resize": "size_hor", "size_ver": "size_ver", "top_side": "size_ver", "bottom_side": "size_ver",
       "row-resize": "size_ver", "size_fdiag": "size_fdiag", "top_left_corner": "size_fdiag",
       "bottom_right_corner": "size_fdiag", "size_bdiag": "size_bdiag", "top_right_corner": "size_bdiag",
       "bottom_left_corner": "size_bdiag"}


def render():
    """All frames on one transparent Chrome page at 4x, sliced back into {role: [RGBA 128px images]}."""
    frames = [(role, i, s) for role, v in draw("pixel").items() for i, s in enumerate(v if isinstance(v, list) else [v])]
    WORK.mkdir(parents=True, exist_ok=True); cells = []
    for n, (role, i, s) in enumerate(frames):
        f = WORK / f"{role}-{i}.svg"; f.write_text(s)
        cells.append(f'<img src="{f.as_uri()}" style="position:absolute;left:{n % COLS * CELL}px;top:{n // COLS * CELL}px;'
                     f'width:{CELL}px;height:{CELL}px">')
    rows = -(-len(frames) // COLS); page = WORK / "sheet.html"
    page.write_text(f'<!doctype html><html><body style="margin:0;background:transparent">{"".join(cells)}</body></html>')
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--default-background-color=00000000", f"--window-size={COLS * CELL},{rows * CELL}",
                    f"--screenshot={WORK / 'sheet.png'}", page.as_uri()], check=True, capture_output=True)
    sheet = Image.open(WORK / "sheet.png").convert("RGBA"); out = {}
    for n, (role, i, _) in enumerate(frames):
        x, y = n % COLS * CELL, n // COLS * CELL
        out.setdefault(role, []).append(sheet.crop((x, y, x + CELL, y + CELL)))
    return out


def xcursor(frames, hot):
    """Xcursor file bytes: every frame at every nominal size, premultiplied ARGB."""
    chunks = []
    for nom in NOMINAL:
        s = round(nom * 4 / 3); hx, hy = (round(v * s / 32) for v in hot)
        for im in frames:
            px = im.resize((s, s), Image.NEAREST).tobytes()
            argb = b"".join(struct.pack("<I", (a << 24) | (r * a // 255 << 16) | (g * a // 255 << 8) | (b * a // 255))
                            for r, g, b, a in zip(px[0::4], px[1::4], px[2::4], px[3::4]))
            chunks.append((nom, struct.pack("<9I", 36, 0xFFFD0002, nom, 1, s, s, hx, hy, DELAY if len(frames) > 1 else 0) + argb))
    pos = 16 + 12 * len(chunks); toc = b""; body = b""
    for nom, c in chunks:
        toc += struct.pack("<3I", 0xFFFD0002, nom, pos + len(body)); body += c
    return b"Xcur" + struct.pack("<3I", 16, 0x10000, len(chunks)) + toc + body


def build():
    if THEME.exists(): shutil.rmtree(THEME)
    cur = THEME / "cursors"; cur.mkdir(parents=True); imgs = render()
    for role, frames in imgs.items():
        (cur / role).write_bytes(xcursor(frames, HOT.get(role, (16, 16))))
    for name, role in MAP.items():                       # Breeze file names that point at one of ours
        if name != role and not (cur / name).exists(): (cur / name).symlink_to(role)
    for link in BREEZE.iterdir():                        # Breeze's alias links whose target we now provide
        if link.is_symlink() and (cur / link.readlink().name).exists() and not (cur / link.name).exists():
            (cur / link.name).symlink_to(link.readlink().name)
    (THEME / "index.theme").write_text("[Icon Theme]\nName=Neko Pixel\nComment=8-bit Kuroneko cursors\n"
                                       "Inherits=breeze_cursors\n")
    n = sum(1 for _ in cur.iterdir())
    print(f"built {THEME}: {len(imgs)} drawn, {n} names, frames busy={len(imgs['wait'])} (expect {BAR_FRAMES})")


if __name__ == "__main__":
    build()
