"""Startup directions, two frames each: boot (Plymouth, power-on to login, mid-way) and login (Plasma splash after
the password, just before the desktop). python3 looks.py -> mock/<d>-<frame>.png; python3 looks.py pdf ->
previews/startup-looks.{html,pdf}. Wallpaper still = desktop/mock/wallpaper.png (shown, never changed)."""
import subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "desktop"), str(H.parent / "pointer")]
from parts import K, M as DESK, PREV, cat, pixels   # noqa: E402
from pixel import PAW, grid                         # noqa: E402

MOCK, CHROME = H / "mock", "/usr/bin/google-chrome"
FUR, CLOUD, SKY, EYE = "#202828", "#E4EDF1", "#309CDC", "#B9D35A"
FONT = {"K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#", "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.",
        "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#", "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.",
        "N": "#...#|##..#|#.#.#|#.#.#|#..##|#...#|#...#", "E": "#####|#....|#....|####.|#....|#....|#####",
        "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#", "I": "#####|..#..|..#..|..#..|..#..|..#..|#####",
        " ": ".....|.....|.....|.....|.....|.....|....."}


def word(text, px, col):
    rows = [[] for _ in range(7)]
    for ch in text:
        for r, line in enumerate(FONT[ch].split("|")): rows[r] += [c == "#" for c in line] + [False]
    return pixels(rows, px, col)


def page(body, bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1920px;height:1080px;overflow:hidden}} body{{background:{bg};position:relative;
font-family:'Noto Sans','Noto Sans CJK JP',sans-serif}} .c{{position:absolute;left:50%;transform:translateX(-50%)}}
</style></head><body>{body}</body></html>'''


def paws(done, total=10, px=8, col=CLOUD, dim="#FFFFFF40"):
    """Paw-print trail across the bottom: one print per step, left/right feet alternate up and down."""
    out = ""
    for i in range(total):
        x, y = 330 + i * 130, 840 + (0 if i % 2 else 70)
        out += f'<div style="position:absolute;left:{x}px;top:{y}px">{pixels(grid(PAW), px, col if i < done else dim)}</div>'
    return out


def pixel_boot():
    return page(f'<div class="c" style="top:250px">{cat(14, FUR)}</div><div class="c" style="top:600px">{word("KURONEKO", 10, CLOUD)}</div>'
                f'{paws(7)}', SKY)


def pixel_login():
    return page(f'<div class="c" style="top:250px">{cat(14, FUR, eyes=EYE)}</div><div class="c" style="top:600px">{word("OKAERI", 10, FUR)}</div>'
                f'<div class="c" style="top:700px;font-size:30px;color:#5D6A6C">welcome back, swayam</div>'
                f'{paws(12, col=FUR, dim="#20282830")}', CLOUD)


def ring(size, done, ears=True, line=CLOUD, track="#FFFFFF33"):
    r = size * .36; c = size / 2; circ = 6.2832 * r
    ear = (f'<path d="M{c - r * .95},{c - r * .2} L{c - r * .9},{c - r * 1.4} L{c - r * .15},{c - r * .92} Z M{c + r * .95},{c - r * .2} '
           f'L{c + r * .9},{c - r * 1.4} L{c + r * .15},{c - r * .92} Z" fill="{line}"/>' if ears else "")
    return (f'<svg width="{size}" height="{size}">{ear}<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{track}" stroke-width="{size * .07}"/>'
            f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{line}" stroke-width="{size * .07}" stroke-linecap="round" '
            f'stroke-dasharray="{circ * done} {circ}" transform="rotate(-90 {c} {c})"/></svg>')


def sora(login):
    wall = DESK / "wallpaper.png"
    bg = (f'<div style="position:absolute;inset:-40px;background:url({wall.as_uri()}) center/cover;'
          f'filter:blur({0 if login else 22}px) brightness({1 if login else .62})"></div>')
    veil = f'<div style="position:absolute;inset:0;background:{CLOUD}{"8C" if login else "00"}"></div>'
    col = FUR if login else CLOUD
    mid = (f'<div class="c" style="top:330px">{ring(220, 1 if login else .58, line=col, track=col + "33")}</div>'
           f'<div class="c" style="top:600px;font:64px \'Noto Serif CJK JP\',serif;color:{col};letter-spacing:12px">'
           f'{"おかえり" if login else "黒猫"}</div>'
           f'<div class="c" style="top:700px;font-size:26px;color:{col};opacity:.8">{"swayam" if login else "starting Fedora"}</div>')
    return page(bg + veil + mid, FUR)


def eyes(open_, look=0):
    eye = lambda cx: (f'<g transform="translate({cx},0) scale(1,{open_})"><path d="M-70,0 Q0,-44 70,0 Q0,44 -70,0Z" fill="{EYE}"/>'
                      f'<ellipse cx="{look}" cy="0" rx="{9 + 10 * (1 - open_)}" ry="34" fill="#0E1212"/>'
                      f'<circle cx="{look + 18}" cy="-14" r="7" fill="#FFFFFFCC"/></g>')
    return f'<svg width="560" height="120" viewBox="-280 -60 560 120">{eye(-120)}{eye(120)}</svg>'


def yoru(login):
    sky = ("linear-gradient(#161C1C 0%,#202828 55%,#2D7690 88%,#6EC7F4 100%)" if login else "#161C1C")
    ears = ('<svg class="c" style="top:250px" width="760" height="500"><g fill="#1F2828">'   # head silhouette, a shade off the night
            '<path d="M120,215 L150,20 L300,140 Z M640,215 L610,20 L460,140 Z"/><ellipse cx="380" cy="290" rx="300" ry="190"/></g></svg>')
    dots = "".join(f'<span style="width:12px;height:12px;border-radius:6px;background:{EYE if i < 3 else "#FFFFFF22"}"></span>'
                   for i in range(5))
    mid = (ears + f'<div class="c" style="top:470px">{eyes(1 if login else .28, 10 if login else 0)}</div>' +
           (f'<div class="c" style="top:760px;font:56px \'Noto Serif CJK JP\',serif;color:{CLOUD};letter-spacing:12px">おかえり</div>'
            if login else f'<div class="c" style="top:800px;display:flex;gap:16px">{dots}</div>'))
    return page(mid, sky)


DRAW = {("pixel", "boot"): pixel_boot, ("pixel", "login"): pixel_login, ("sora", "boot"): lambda: sora(False),
        ("sora", "login"): lambda: sora(True), ("yoru", "boot"): lambda: yoru(False), ("yoru", "login"): lambda: yoru(True)}


def shoot(d, f):
    MOCK.mkdir(exist_ok=True); h = MOCK / f"{d}-{f}.html"; h.write_text(DRAW[d, f]())
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1920,1080",
                    f"--screenshot={MOCK / f'{d}-{f}.png'}", h.as_uri()], check=True, capture_output=True)
    print(MOCK / f"{d}-{f}.png")


if __name__ == "__main__" and "pdf" not in sys.argv:
    for d, f in DRAW: shoot(d, f)


LOOKS = [
    ("pixel", "Pixel", "ドット", "Console boot", "Matches your pixel pointer and menu cat. A bold sky field like a game console's "
     "boot, the pixel cat seen from behind (like the wallpaper cat), and boot progress as paw prints walking across. "
     "After login the cat turns round: OKAERI, welcome back."),
    ("sora", "Sora", "空", "The wallpaper wakes up", "The boot shows your wallpaper blurred and dim, with the cat-ear ring "
     "filling as Fedora starts. After login it comes into focus behind おかえり, so the splash melts into the real desktop."),
    ("yoru", "Yoru", "夜", "Eyes in the dark", "Night: a black cat's head barely visible, its eyes half shut while the "
     "machine boots. After login the eyes open fully and the night turns to sky at the bottom, then the desktop appears."),
]


def pdf():
    frames = [("boot", "Boot (power-on to login)"), ("login", "After login (desktop loading)")]
    pages = "".join(f'''<section class="page"><header><span class="num">{i}</span><h1>{n} <span class="k">{kj}</span></h1>
<p class="tag">{tag} · {fl}</p></header><p class="idea">{idea if f == "boot" else "The splash Plasma shows after the "
"password, before the desktop appears."}</p>
<img src="{(MOCK / f'{k}-{f}.png').as_uri()}"></section>''' for i, (k, n, kj, tag, idea) in enumerate(LOOKS, 1) for f, fl in frames)
    note = ('<section class="page"><h1>Notes</h1><ul class="idea">'
            '<li>Two screens: the <b>boot splash</b> (Plymouth, from the HP logo to the login screen) and the <b>Plasma splash</b> '
            '(after the password). One look covers both, so startup feels like one piece.</li>'
            '<li>Boot splash changes are system files: applying needs one <code>sudo</code> command from you, which also rebuilds '
            'the boot image (about a minute). The Plasma splash is per-user, no sudo.</li>'
            '<li>Animations: Pixel = paws appear one by one, cat turns round; Sora = blur clears, ring fills; Yoru = eyes open '
            'slowly and blink once.</li>'
            '<li>The HP logo from the firmware still flashes first at power-on; the splash replaces the spinner under it.</li>'
            '<li>Nothing is applied yet. Pick one (or mix: e.g. Yoru boot, Sora after login).</li></ul></section>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Startup Looks</title><style>
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:10mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:3mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0;font-size:14pt;color:#5D6A6C}} .idea{{margin:1mm 0 4mm;font-size:12pt;min-height:12mm}}
img{{display:block;width:100%;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}}
</style></head><body>{pages}{note}</body></html>'''
    out = PREV / "startup-looks.html"; out.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--no-pdf-header-footer", f"--print-to-pdf={PREV / 'startup-looks.pdf'}",
                    out.as_uri()], check=True, capture_output=True)
    print(PREV / "startup-looks.pdf")


if __name__ == "__main__" and "pdf" in sys.argv:
    pdf()
