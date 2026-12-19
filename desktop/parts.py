"""Shared bits for the desktop mockups: pixel cat, pixel digits, icons, the real Konsole capture as window content.
The wallpaper is never changed; mock/wallpaper.png is one still frame of it, used only as the backdrop."""
from pathlib import Path

H = Path(__file__).resolve().parent; M = H / "mock"; TERM = H.parent / "terminal"
PREV = H.parents[1] / "previews"
K = dict(bg="#F8FAFB", header="#202828", header_fg="#E4EDF1", fg="#1B2222", muted="#5D6A6C", accent="#1670B5",
         sel="#CBE4F6", lime="#B9D35A", red="#B23A2E", green="#2C742C", sky="#DDEFFA")
ICONS = {  # favourites, in panel order
    "Konsole": "/usr/share/icons/breeze/apps/48/utilities-terminal.svg",
    "Dolphin": "/usr/share/icons/hicolor/scalable/apps/org.kde.dolphin.svg",
    "IntelliJ": "/opt/idea/bin/idea.svg", "CLion": "/opt/clion/bin/clion.svg",
    "VS Code": "/usr/share/pixmaps/vscode.png", "Chrome": "/opt/google/chrome/product_logo_256.png",
    "Firefox": "/usr/lib64/firefox/browser/chrome/icons/default/default128.png",
    "Settings": "/usr/share/icons/breeze/apps/48/systemsettings.svg",
}
TRAY = ["\U000F05A9", "\U000F057E", "\U000F00AF", "\U000F0079"]   # wifi, volume, bluetooth, battery (Nerd Font)
DIGITS = {"0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
          "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001001001001",
          "8": "111101111101111", "9": "111101111001111", ":": "000010000010000"}


def cat_grid():
    rows = []
    for line in (TERM / "neko-logo.txt").read_text().splitlines():
        if line.startswith("$1"):
            s = line[2:]; rows += [[c in "█▀" for c in s], [c in "█▄" for c in s]]
    left = min(r.index(True) for r in rows if any(r)); return [r[left:] for r in rows]


def pixels(grid, px, col, extra=""):
    w = max(map(len, grid)); rects = "".join(f'<rect x="{c}" y="{r}" width="1.02" height="1.02"/>'
                                             for r, row in enumerate(grid) for c, on in enumerate(row) if on)
    return (f'<svg width="{w * px}" height="{len(grid) * px}" viewBox="0 0 {w} {len(grid)}" shape-rendering="crispEdges"'
            f' {extra}><g fill="{col}">{rects}</g></svg>')


def cat(px, col="#202828", eyes=None):
    svg = pixels(cat_grid(), px, col)
    if eyes:   # two cat-eye pixels on the head (the logo cat faces away; these mockups turn it round)
        svg = svg.replace("</g>", f'</g><g fill="{eyes}"><rect x="4" y="4" width="2" height="1"/><rect x="9" y="4" width="2" height="1"/></g>')
    return svg


def clock(text, px, col):
    g = [[], [], [], [], []]
    for ch in text:
        bits = DIGITS[ch]; w = 1 if ch == ":" else 3
        for r in range(5):
            row = [b == "1" for b in bits[r * 3:r * 3 + 3]]; g[r] += (row[1:2] if ch == ":" else row) + [False]
    return pixels(g, px, col)


def window(x, y, w, title_bar, radius=10, shadow="0 18px 50px #0006"):
    """title_bar: HTML for the decoration. Body = the real Neko terminal capture minus its own title bar."""
    body_h = round(w * 792 / 1360)
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-radius:{radius}px;overflow:hidden;'
            f'box-shadow:{shadow}">{title_bar}<div style="height:{body_h}px;background:url(\'{PREV}/terminal-neko-sora-real.png\')'
            f' 0 -28px/{w}px auto no-repeat"></div></div>')


def icon(name, size, style=""):
    return f'<img src="{ICONS[name]}" style="width:{size}px;height:{size}px;{style}">'


def page(body, extra_css=""):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1920px;height:1080px;overflow:hidden}}
body{{background:url('{M}/wallpaper.png') 0 0/1920px 1080px;font:15px 'Noto Sans','Noto Sans CJK JP',sans-serif;
position:relative}} .nf{{font-family:'JetBrainsMono Nerd Font'}} .mono{{font-family:'JetBrainsMono Nerd Font'}}
{extra_css}</style></head><body>{body}</body></html>'''
