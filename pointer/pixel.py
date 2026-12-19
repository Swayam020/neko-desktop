"""Pixel direction: 8-bit cursors in fur black with a 1-pixel cloud edge, 1.5 canvas units per pixel.
Busy = the pixel cat from the menu button (desktop/parts.py cat_grid) over a sky loading bar."""
import sys
from pathlib import Path

from cursors import FUR, CLOUD, SKY, RED, FRAMES, svg

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "desktop"))
from parts import cat_grid   # noqa: E402

ARROW = """#|##|###|####|#####|######|#######|########|#########|##########|######|###.###|##..###|#....###|.....###|......#"""
PAW = """...##.##...|...##.##...|.##.....##.|.##.....##.|...........|...#####...|..#######..|.#########.|.#########.|..#######.."""
PAW_CLOSED = """....#.#....|..#.....#..|...........|...#####...|..#######..|.#########.|.#########.|..#######.."""
IBEAM = """###.###|...#...|...#...|...#...|...#...|...#...|...#...|...#...|...#...|...#...|...#...|...#...|...#...|...#...|###.###"""
HOR = """...#.......#...|..##.......##..|.#############.|###############|.#############.|..##.......##..|...#.......#..."""
QUESTION = """.###.|#...#|....#|..##.|..#..|.....|..#.."""
PLUS = """..#..|..#..|#####|..#..|..#.."""
LINK = """.####|...##|..#.#|.#..#|#...."""
BAR_FRAMES = 5   # the loading bar fills one block per frame, then starts again
CROSS = """....#....|....#....|....#....|.........|###...###|.........|....#....|....#....|....#...."""


def grid(s):
    rows = s.split("|"); w = max(map(len, rows)); return [[c == "#" for c in r.ljust(w, ".")] for r in rows]


def transpose(g): return [list(r) for r in zip(*g)]


def diag(n=11):
    return [[abs(r - c) <= 0 and 1 < r < n - 2 or r + c <= 4 or (n - 1 - r) + (n - 1 - c) <= 4 for c in range(n)] for r in range(n)]


def move():
    """4-way arrow, 15 x 15: one-pixel cross with a 3-step head at each end."""
    g = [[r == 7 or c == 7 for c in range(15)] for r in range(15)]
    for k in range(3):   # head rows/columns: widths 1, 3, 5 from each tip inward
        for i in range(7 - k, 8 + k):
            g[k][i] = g[14 - k][i] = g[i][k] = g[i][14 - k] = True
    return g


def no(n=13):
    """Not-allowed: 2-pixel ring and a 2-pixel slash from top-left to bottom-right."""
    c = (n - 1) / 2
    return [[3.9 <= ((r - c) ** 2 + (q - c) ** 2) ** .5 <= 6.1 or (0 <= r - q <= 1 and ((r - c) ** 2 + (q - c) ** 2) ** .5 < 4.6)
             for q in range(n)] for r in range(n)]


def rects(g, x0, y0, u, col):
    return f'<g fill="{col}" shape-rendering="crispEdges">' + "".join(f'<rect x="{x0 + c * u:.2f}" y="{y0 + r * u:.2f}" width="{u + .03:.2f}" height="{u + .03:.2f}"/>'
                                         for r, row in enumerate(g) for c, on in enumerate(row) if on) + "</g>"


def edge(g):
    """The 1-pixel cloud outline: every empty cell next to (8 ways) a filled one, on a grid padded by one."""
    n = max(map(len, g)); g = [list(r) + [False] * (n - len(r)) for r in g]   # rows may be ragged (cat_grid)
    h, w = len(g) + 2, n + 2
    pad = [[False] * w] + [[False] + r + [False] for r in g] + [[False] * w]
    return pad, [[not pad[r][c] and any(0 <= r + i < h and 0 <= c + j < w and pad[r + i][c + j]
                                        for i in (-1, 0, 1) for j in (-1, 0, 1)) for c in range(w)] for r in range(h)]


def sprite(g, x, y, u=1.5, col=FUR, line=CLOUD):
    """Sprite whose top-left filled pixel area starts at canvas (x, y); edge sits one pixel outside."""
    pad, e = edge(g); x0, y0 = x - u, y - u
    shadow = f'<g opacity=".25">{rects(pad, x0 + .8, y0 + 1, u, "#000")}{rects(e, x0 + .8, y0 + 1, u, "#000")}</g>'
    return shadow + rects(e, x0, y0, u, line) + rects(pad, x0, y0, u, col)


def bar(x, y, f, u=1.5, n=4):
    lit = f % (n + 1)
    return "".join(f'<rect x="{x + i * u * 1.6:.2f}" y="{y}" width="{u}" height="{u}" fill="{SKY if i < lit else CLOUD}" '
                   f'stroke="{FUR}" stroke-width=".5"/>' for i in range(n))


def centre(g, u=1.5):
    return 16 - len(g[0]) * u / 2, 16 - len(g) * u / 2


def draw_pixel():
    """{role: svg or [frames]}: the 12 roles in the looks PDF plus the extra ones a full theme needs (build.py)."""
    a = sprite(grid(ARROW), 5, 3)
    at = lambda g, u=1.5, col=FUR, line=CLOUD: sprite(g, *centre(g, u), u, col, line)
    tag = lambda g: a + sprite(grid(g), 20, 20, 1.3, SKY, FUR)     # sky badge bottom-right of the arrow
    cat = lambda f: sprite(cat_grid(), 5.5, 2, 1, FUR) + bar(10, 28, f, 2.2)
    return {
        "default": svg(a), "pointer": svg(a + sprite(grid(PAW), 19, 19, 1.1, SKY, FUR)),
        "text": svg(at(grid(IBEAM))), "progress": [svg(a + bar(17.5, 27, f, 1.8)) for f in range(BAR_FRAMES)],
        "wait": [svg(cat(f)) for f in range(BAR_FRAMES)], "openhand": svg(at(grid(PAW), 2)),
        "closedhand": svg(at(grid(PAW_CLOSED), 2)), "move": svg(at(move())),
        "not-allowed": svg(at(no(), 1.7, RED)), "crosshair": svg(at(grid(CROSS), 2)),
        "size_hor": svg(at(grid(HOR))), "size_fdiag": svg(at(diag())),
        "size_ver": svg(at(transpose(grid(HOR)))), "size_bdiag": svg(at([r[::-1] for r in diag()])),
        "help": svg(tag(QUESTION)), "copy": svg(tag(PLUS)), "alias": svg(tag(LINK)),
    }
