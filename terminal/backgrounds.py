"""Konsole background pictures for the Kuroneko terminal (pixel style, like the neko greeting cat).
  sora      sky wash + pixel clouds at the top, pale grass + the pixel cat bottom-right
  seigaiha  faint 青海波 wave pattern, small cat stamp bottom-right
  washi     warm 和紙 paper fibres + a trail of faint paw prints
Writes bg/<name>.png (2560x1440) and bg/wallpaper-kuroneko-<name>.colorscheme. Every decoration stays light enough
that all terminal colours keep >= 4.5:1 on the darkest pixel (checked at the end; exit 1 if not)."""
import math, random, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from palettes import DIRECTIONS, contrast, lum
from gen import ansi

T = Path(__file__).parent; BG = T / "bg"; W, H = 2560, 1440
K = DIRECTIONS["kuroneko"]; BASE = K["bg"]
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def cat_grid():  # the greeting logo -> pixel rows (half-block characters = 2 pixel rows per text line)
    rows = []
    for line in (T / "neko-logo.txt").read_text().splitlines():
        if not line.startswith("$1"): continue
        s = line[2:]; top = [c in "█▀" for c in s]; bot = [c in "█▄" for c in s]; rows += [top, bot]
    return rows


def blocks(d, grid, x0, y0, px, col):
    for r, row in enumerate(grid):
        for c, on in enumerate(row):
            if on if isinstance(on, bool) else on != ".":
                d.rectangle([x0 + c * px, y0 + r * px, x0 + (c + 1) * px - 1, y0 + (r + 1) * px - 1], fill=col)


def cat(d, col, px=14, margin=70, ground=0):
    g = cat_grid(); w = max(map(len, g)) * px
    blocks(d, g, W - w - margin, H - len(g) * px - margin - ground, px, col)


CLOUD = ["....XXXX.......", "..XXXXXXXX.XXX.", ".XXXXXXXXXXXXXX", "XXXXXXXXXXXXXXX", ".XXXXXXXXXXXXX."]


def sora():
    im = Image.new("RGB", (W, H), BASE); d = ImageDraw.Draw(im); top, base = rgb("#DDEFFA"), rgb(BASE)
    for y in range(int(H * 0.45)):  # sky wash fading into the cloud-white page
        t = (y / (H * 0.45)) ** 1.6; d.line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, base)))
    random.seed(7)
    for x, y, px in ((160, 70, 16), (900, 150, 12), (1650, 60, 18), (2250, 190, 11)):
        blocks(d, CLOUD, x, y, px, "#FFFFFF"); blocks(d, [CLOUD[-1]], x, y + 4 * px, px, "#EAF4FA")
    gy = H - 70  # pixel grass strip
    for x in range(0, W, 12):
        h = 24 + int(10 * math.sin(x / 90)) + random.choice((0, 0, 12))
        d.rectangle([x, gy - h, x + 11, H], fill="#E3EEDB")
    cat(d, "#E0E8EB", ground=12)
    return im


def seigaiha():
    im = Image.new("RGB", (W, H), BASE); d = ImageDraw.Draw(im); R = 56
    for row in range(-1, int(H / (R / 2)) + 2):
        y = row * R / 2
        for col in range(-1, int(W / (2 * R)) + 2):
            x = col * 2 * R + (R if row % 2 else 0)
            for i, rr in enumerate((R, R * .78, R * .56, R * .34)):
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=BASE, outline="#E3EDF3" if i else "#E0EAF1", width=3)
    cat(d, "#E0E8EB")
    return im


def paw(size, col):
    p = Image.new("RGBA", (size, size)); d = ImageDraw.Draw(p); s = size
    d.ellipse([s * .25, s * .45, s * .75, s * .9], fill=col)
    for cx, cy in ((.18, .38), (.38, .2), (.62, .2), (.82, .38)):
        d.ellipse([s * (cx - .1), s * (cy - .11), s * (cx + .1), s * (cy + .11)], fill=col)
    return p


def washi():
    base = "#F6F2E8"; im = Image.new("RGB", (W, H), base); d = ImageDraw.Draw(im); random.seed(3)
    for _ in range(2600):  # paper fibres
        x, y, a, L = random.uniform(0, W), random.uniform(0, H), random.uniform(0, math.pi), random.uniform(20, 90)
        pts = [(x + math.cos(a + .3 * math.sin(t)) * t, y + math.sin(a + .3 * math.sin(t)) * t) for t in range(0, int(L), 6)]
        d.line(pts, fill=random.choice(("#EFE9DB", "#FBF8F1", "#F1ECE0")), width=random.choice((1, 1, 2)))
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    for i in range(14):  # paw trail from bottom-left to top-right, alternating feet
        t = i / 13; x = 120 + t * (W - 420); y = H - 160 - t * (H - 360) + 40 * math.sin(t * 6)
        side = 34 if i % 2 else -34; ang = math.degrees(math.atan2(H - 360, W - 420))
        p = paw(78, "#EDE7D9").rotate(ang - 90, expand=True)   # toes face the way it walks
        im.paste(p, (int(x + side * math.sin(math.radians(ang))), int(y + side * math.cos(math.radians(ang)))), p)
    return im, base


BLUE = "#13649F"


def term_colours():
    c = ansi(K); c[4] = BLUE; return c + [K["fg"]]


def scheme(name, base):
    s = (T.parents[0] / "out/wallpaper-kuroneko.colorscheme").read_text()
    s = re.sub(r"\[Color4\]\nColor=[^\n]*", f"[Color4]\nColor={','.join(map(str, rgb(BLUE)))}", s)
    s = re.sub(r"\[Background\]\nColor=[^\n]*", f"[Background]\nColor={','.join(map(str, rgb(base)))}", s)
    s = re.sub(r"Description=[^\n]*", f"Description=Wallpaper Kuroneko {name.title()}", s)
    s = re.sub(r"Wallpaper=[^\n]*", f"Wallpaper={BG / (name + '.png')}\nFillStyle=Crop\nAnchor=1,1\nWallpaperOpacity=1", s)
    (BG / f"wallpaper-kuroneko-{name}.colorscheme").write_text(s)


if __name__ == "__main__":
    BG.mkdir(exist_ok=True); bad = 0
    for name, fn in (("sora", sora), ("seigaiha", seigaiha), ("washi", washi)):
        r = fn(); im, base = r if isinstance(r, tuple) else (r, BASE)
        im.save(BG / f"{name}.png", optimize=True); scheme(name, base)
        darkest = "#%02X%02X%02X" % min((c for _, c in im.getcolors(1 << 24)), key=lambda c: lum("#%02X%02X%02X" % c))
        worst = min((contrast(c, darkest), c) for c in term_colours())
        bad += worst[0] < 4.5
        print(f"{name:9} darkest {darkest}  weakest text {worst[1]} {worst[0]:.2f}  {'OK' if worst[0] >= 4.5 else 'LOW'}")
    raise SystemExit(1 if bad else 0)
