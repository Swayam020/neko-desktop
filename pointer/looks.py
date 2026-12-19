"""Pointer directions, two frames each: desk (the Neko desktop with the pointer at real size + a 4x loupe) and roles
(every cursor on light, dark and wallpaper, sizes 24/32/48, busy keyframes). python3 looks.py -> out/<d>/*.svg,
mock/<d>-<frame>.png; python3 looks.py pdf -> previews/pointer-looks.{html,pdf}."""
import subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parent / "icons"), str(H.parent / "desktop")]
from cursors import ROLES, draw, FUR, CLOUD, BG   # noqa: E402
from parts import K, PREV, page              # noqa: E402
import mock as icon_mock                           # noqa: E402  (icons/mock.py: Dolphin + panel with Kuro icons)

OUT, MOCK, CHROME = H / "out", H / "mock", "/usr/bin/google-chrome"
NAMES = dict(default="Arrow", pointer="Link", text="Text", progress="Working", wait="Busy", openhand="Grab",
             closedhand="Grabbing", move="Move", crosshair="Precise", size_hor="Resize", size_fdiag="Resize corner")
NAMES["not-allowed"] = "Not allowed"


def write(d):
    """out/<d>/<role>.svg (busy roles: <role>-01..08.svg); returns {role: [paths]}."""
    (OUT / d).mkdir(parents=True, exist_ok=True); files = {}
    for role, s in draw(d).items():
        frames = s if isinstance(s, list) else [s]
        files[role] = []
        for i, f in enumerate(frames, 1):
            p = OUT / d / (f"{role}-{i:02}.svg" if len(frames) > 1 else f"{role}.svg"); p.write_text(f); files[role].append(p)
    return files


def img(p, s, extra=""):
    return f'<img src="{Path(p).as_uri()}" style="width:{s}px;height:{s}px;{extra}">'


def desk(d, f):
    """Dolphin with Kuro icons; arrow over 'projects'; loupe card with the hover at 4x and the link pointer on the bar."""
    html = icon_mock.files("kuro")
    over = (f'<div style="position:absolute;left:872px;top:384px">{img(f["default"][0], 32)}</div>'
            f'<div style="position:absolute;left:330px;top:1036px">{img(f["pointer"][0], 32)}</div>')
    loupe = f'''<div style="position:absolute;left:1290px;top:520px;width:330px;padding:18px;border-radius:24px;background:#F8FAFBF2;
box-shadow:0 10px 40px #20282855;color:{K["fg"]};font-size:15px">
<div style="font-weight:600;margin-bottom:10px">4× close-up</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">
{"".join(f'<div style="height:140px;border-radius:14px;background:{bg};display:flex;align-items:center;justify-content:center">'
         f'{img(f[r][0], 128, "image-rendering:pixelated")}</div>' for r, bg in
         (("default", "#EFF3F4"), ("pointer", K["sel"]), ("wait", "#EFF3F4"), ("text", "#FFFFFF")))}</div>
<div style="color:{K["muted"]};margin-top:10px">Arrow · Link · Busy · Text</div></div>'''
    return html.replace("</body>", over + loupe + "</body>")


def roles(d, f):
    cell = lambda r, lbl: (f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:140px">'
                           f'{img(f[r][0], 64)}<span style="padding:1px 8px;border-radius:9px;{lbl}">{NAMES[r]}</span></div>')
    strip = lambda bg, fg, extra="", lbl="": (f'<div style="display:flex;flex-wrap:wrap;gap:14px 4px;padding:22px 18px;border-radius:18px;'
                                               f'background:{bg};color:{fg};font-size:13px;{extra}">{"".join(cell(r, lbl) for r in ROLES)}</div>')
    sizes = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">{img(f[r][0], s)}'
                    f'<span>{s}px</span></div>' for r in ("default", "pointer") for s in (24, 32, 48))
    keys = "".join(img(p, 48) for p in f["wait"]) + '<div style="width:24px"></div>' + "".join(img(p, 48) for p in f["progress"])
    box = f'''<div style="position:absolute;left:60px;top:40px;width:1800px;display:flex;flex-direction:column;gap:18px;
font-family:'Noto Sans',sans-serif">
<div style="align-self:flex-start;padding:4px 14px;border-radius:14px;background:#F8FAFBE6;color:#202828;font-size:15px">Every role at 2× (64 px), on the panel colour, on a dark window, on the wallpaper</div>
{strip(BG, FUR)}{strip(FUR, CLOUD)}{strip("transparent", FUR, "padding:14px 18px", f"background:{BG}E6")}
<div style="display:flex;gap:18px">
<div style="padding:18px 22px;border-radius:18px;background:{BG};color:{FUR};font-size:13px">
<div style="font-weight:600;margin-bottom:10px">Real size: arrow and link at 24 / 32 / 48 px</div><div style="display:flex;gap:22px;align-items:end">{sizes}</div></div>
<div style="flex:1;padding:18px 22px;border-radius:18px;background:{BG};color:{FUR};font-size:13px">
<div style="font-weight:600;margin-bottom:10px">Busy and working: the 8 animation frames of each</div>
<div style="display:flex;gap:6px;align-items:center">{keys}</div></div></div></div>'''
    return page(box)


def shoot(d, name, html):
    MOCK.mkdir(exist_ok=True); h = MOCK / f"{d}-{name}.html"; h.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1920,1080",
                    f"--screenshot={MOCK / f'{d}-{name}.png'}", h.as_uri()], check=True, capture_output=True)
    print(MOCK / f"{d}-{name}.png")


if __name__ == "__main__" and "pdf" not in sys.argv:
    for d in sys.argv[1:] or ("kuro", "sora", "pixel"):
        f = write(d); shoot(d, "desk", desk(d, f)); shoot(d, "roles", roles(d, f))


LOOKS = [
    ("kuro", "Kuro", "黒", "Black cat", "A rounded fur-black arrow with a cloud-white edge, like the cat in the wallpaper. Link "
     "carries a sky paw badge, grab is a paw print, and busy is a cat head whose sky arc turns. Matches the cat-ear folders."),
    ("sora", "Sora", "空", "Cloud", "The quiet option: a cloud-white arrow with a thin charcoal edge and sky-blue badges, close to "
     "what you have now (Breeze) but in the theme's colours. Busy is a sky arc on a pale ring. Easiest to read on dark windows."),
    ("pixel", "Pixel", "ドット", "8-bit cat", "Every cursor drawn in big pixels, like the pixel cat on the menu button. Link "
     "has a sky pixel paw, grab is a pixel paw, and busy is the menu-button cat with a loading bar that fills."),
]


def pdf():
    frames = [("desk", "On the desktop"), ("roles", "Every cursor")]
    pages = "".join(f'''<section class="page"><header><span class="num">{i}</span><h1>{n} <span class="k">{kj}</span></h1>
<p class="tag">{tag} · {fl}</p></header><p class="idea">{idea if f == "desk" else "Each role at 2× on light, dark and the "
"wallpaper; real sizes and the busy animation frames below."}</p>
<img src="{(MOCK / f'{k}-{f}.png').as_uri()}"></section>''' for i, (k, n, kj, tag, idea) in enumerate(LOOKS, 1) for f, fl in frames)
    note = ('<section class="page"><h1>Notes</h1><ul class="idea">'
            '<li>Every cursor is a new SVG drawn for this theme (no theme download), in Plasma 6\'s scalable format, so it stays '
            'sharp at any size. Size 24 is the default; Settings can make it bigger.</li>'
            '<li>Apps that only read old-style bitmap cursors would still show Breeze until a bitmap copy is made; that is part '
            'of applying, after you pick.</li>'
            '<li>Colours are sampled wallpaper colours: fur #202828, cloud #E4EDF1, sky #309CDC.</li>'
            '<li>Nothing is applied yet. Pick one (or mix: e.g. Kuro arrow with Pixel busy cat).</li></ul></section>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Pointer Looks</title><style>
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:10mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:3mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0;font-size:14pt;color:#5D6A6C}} .idea{{margin:1mm 0 4mm;font-size:12pt;min-height:12mm}}
img{{display:block;width:100%;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}}
</style></head><body>{pages}{note}</body></html>'''
    out = PREV / "pointer-looks.html"; out.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--no-pdf-header-footer", f"--print-to-pdf={PREV / 'pointer-looks.pdf'}",
                    out.as_uri()], check=True, capture_output=True)
    print(PREV / "pointer-looks.pdf")


if __name__ == "__main__" and "pdf" in sys.argv:
    pdf()
