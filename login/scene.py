"""Backgrounds + avatars for the three login directions (the part a Plasma wallpaper plugin and the face icon can
change; the greeter's form on top is fixed Breeze, drawn by looks.py). Each returns HTML for a 1920x1080 page.
mode "login" = login screen, "lock" = lock screen after the form fades out (same plugin, its own config)."""
import math, random, sys
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "desktop"), str(H.parent / "pointer")]
from parts import M as DESK, cat_grid, pixels   # noqa: E402
from pixel import PAW, grid                      # noqa: E402

FUR, CLOUD, SKY, EYE, RED = "#202828", "#E4EDF1", "#309CDC", "#B9D35A", "#B23A2E"
SHADE = "#C3D7E2"   # underside of a pixel cloud
CLOUDS = ["........#####...........|......#########.........|...##############..####..|..######################.|"
          ".########################|########################|########################",
          "....###.........|..#######.###..|.##############|################|################",
          "...####..|.#######.|#########|#########"]


def layer(x, y, inner): return f'<div style="position:absolute;left:{x}px;top:{y}px">{inner}</div>'


def cloud(g, px, x, y):
    rows = grid(g); top, low = rows[:-1] + [[False] * len(rows[0])], [[False] * len(r) for r in rows[:-1]] + [rows[-1]]
    return layer(x, y, pixels(top, px, CLOUD, 'style="position:absolute"') + pixels(low, px, SHADE))


def bank(px=8, seed=3):
    """Cloud bank along the bottom: overlapping pixel half-discs, flat underside off-screen."""
    random.seed(seed); cols = 1920 // px + 1; h = [0] * cols; x = 560 // px   # starts right of the session label
    while x < cols:
        r = random.randint(5, 11)
        for c in range(max(560 // px - 6, x - r), min(cols, x + r + 1)): h[c] = max(h[c], 8 + int(math.sqrt(max(0, r * r - (c - x) ** 2))))
        x += r + random.randint(2, 6)
    rows = max(h); g = [[rows - r <= h[c] for c in range(cols)] for r in range(rows)]
    return g, rows, h




SLEEP = [".#...#..............", ".##.##..............", ".#####...########...", "#######.##########..",
         "###################.", "####################", "####################", ".##################.", "..################.."]
ZED = ["###", "..#", ".#.", "#..", "###"]


def pixel(mode):
    px = 8; g, rows, h = bank(px); bank_y = 1080 - rows * px
    out = (cloud(CLOUDS[0], 10, 90, 120) + cloud(CLOUDS[1], 9, 1440, 200) + cloud(CLOUDS[2], 8, 330, 560) +
           cloud(CLOUDS[0], 6, 1530, 600) + cloud(CLOUDS[2], 5, 1250, 420) + cloud(CLOUDS[1], 5, 120, 830))
    out += layer(0, bank_y, pixels(g, px, CLOUD))
    top = lambda x: 1080 - h[x // px] * px            # surface of the bank under pixel x
    if mode == "login":
        cx = 1530; out += layer(cx, top(cx + 80) - 22 * 7 + 10, pixels(cat_grid(), 7, FUR))
        for i in range(6):                             # the boot's paw trail ends at the cat
            x = 1000 + i * 82; out += layer(x, top(x + 20) + 22 + (12 if i % 2 else 0), pixels(grid(PAW), 3, SHADE))
    else:
        cx = 1460; y = top(cx + 100) - 9 * 10 + 16
        out += layer(cx, y, pixels(grid("|".join(SLEEP)), 10, FUR).replace("</g></svg>", '</g><rect x="2" y="4" width="2" height="1" fill="#5A6B6B"/></svg>'))
        for i, (dx, dy, s) in enumerate([(190, -120, 5), (240, -185, 6), (300, -265, 8)]):
            out += layer(cx + dx, top(cx + 70) + dy, pixels(grid("|".join(ZED)), s, CLOUD))
    return f'<div style="position:absolute;inset:0;background:{SKY}">{out}</div>'


def pixel_avatar(d):   # the whole cat at a big scale: head centred, body runs off the bottom like a portrait
    s = 10
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{SKY};position:relative;overflow:hidden">'
            f'<div style="position:absolute;left:{d / 2 - 7.5 * s:.0f}px;top:{d * .2:.0f}px">{pixels(cat_grid(), s, FUR)}</div></div>').replace(
        "</g></svg>", f'</g><g fill="{EYE}"><rect x="4" y="4" width="2" height="1"/><rect x="9" y="4" width="2" height="1"/></g></svg>', 1)


def sora(mode):
    wall = (DESK / "wallpaper.png").as_uri(); blur = 14 if mode == "login" else 0
    return (f'<div style="position:absolute;inset:-40px;background:url({wall}) center/cover;filter:blur({blur}px) '
            f'brightness({.92 if blur else 1})"></div>')


def sora_avatar(d):   # the wallpaper's own cat, cropped round its head and shoulders
    wall = (DESK / "wallpaper.png").as_uri(); k = d / 190
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:url({wall}) no-repeat;'
            f'background-size:{1920 * k}px {1080 * k}px;background-position:{-525 * k}px {-680 * k}px"></div>')


def ink_cat(eyes):
    e = ('<g fill="#B9D35A"><path d="M205,215 Q240,185 275,215 Q240,240 205,215Z"/><path d="M325,215 Q360,185 395,215 Q360,240 325,215Z"/></g>'
         '<g fill="#101414"><ellipse cx="240" cy="214" rx="6" ry="17"/><ellipse cx="360" cy="214" rx="6" ry="17"/></g>' if eyes else
         '<g fill="none" stroke="#4A5A5A" stroke-width="7" stroke-linecap="round"><path d="M210,215 Q240,232 270,215"/><path d="M330,215 Q360,232 390,215"/></g>')
    return (f'<svg width="600" height="900" viewBox="0 0 640 900" style="overflow:visible"><defs><filter id="ink"><feTurbulence '
            f'baseFrequency=".035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="14"/></filter></defs>'
            f'<g fill="#2E3A3A" filter="url(#ink)"><path d="M150,190 L185,40 L255,130Z M450,190 L415,40 L345,130Z"/>'
            f'<ellipse cx="300" cy="215" rx="165" ry="140"/><path d="M190,310 C120,430 90,650 110,800 C125,865 205,885 300,885 '
            f'C395,885 475,865 490,800 C510,650 480,430 410,310Z"/><path d="M480,830 C610,810 640,650 570,600 C535,575 505,605 528,635" '
            f'fill="none" stroke="#2E3A3A" stroke-width="46" stroke-linecap="round"/></g>{e}</svg>')


def sumi(mode):
    tex = ('<svg width="1920" height="1080" style="position:absolute;opacity:.35"><filter id="w"><feTurbulence baseFrequency=".9" '
           'numOctaves="2"/><feColorMatrix values="0 0 0 0 .9  0 0 0 0 .93  0 0 0 0 .95  0 0 0 .08 0"/></filter>'
           '<rect width="1920" height="1080" filter="url(#w)"/></svg>')
    line = ('<svg width="1920" height="60" style="position:absolute;top:1010px"><filter id="b"><feTurbulence baseFrequency=".02 .4" '
            'numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="10"/></filter>'
            f'<path d="M-20,30 C500,18 1300,40 1940,24" stroke="{SKY}" stroke-width="7" fill="none" filter="url(#b)" opacity=".85"/></svg>')
    kanji = ('<div style="position:absolute;left:90px;top:150px;writing-mode:vertical-rl;font:150px \'Noto Serif CJK JP\',serif;'
             f'font-weight:900;color:{CLOUD};opacity:.1">{"黒猫" if mode == "login" else "留守番"}</div>')
    seal = (f'<div style="position:absolute;left:118px;top:660px;width:92px;height:92px;border-radius:12px;background:{RED};'
            'transform:rotate(-4deg);display:flex;align-items:center;justify-content:center;font:900 44px \'Noto Serif CJK JP\',serif;'
            f'color:{CLOUD};line-height:1;writing-mode:vertical-rl">黒猫</div>')
    return (f'<div style="position:absolute;inset:0;background:#1B2222">{tex}{kanji}'
            f'<div style="position:absolute;left:1270px;top:160px">{ink_cat(mode == "lock")}</div>{line}{seal}</div>')


def sumi_avatar(d):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{RED};display:flex;align-items:center;'
            f'justify-content:center;font:900 {d * .5:.0f}px \'Noto Serif CJK JP\',serif;color:{CLOUD}">猫</div>')


SCENES = {"pixel": (pixel, pixel_avatar), "sora": (sora, sora_avatar), "sumi": (sumi, sumi_avatar)}
