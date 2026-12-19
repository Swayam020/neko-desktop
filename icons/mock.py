"""Icon directions, two frames each on the Neko desktop: files (Dolphin at Home) and menu (app menu + taskbar).
python3 mock.py -> mock/<direction>-<frame>.png, then previews/icon-looks.pdf (pdf()). Icons come from icons.py."""
import subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "desktop"))
from parts import K, TRAY, cat, page, PREV   # noqa: E402  (Neko desktop pieces)
import icons                                  # noqa: E402

M = H / "mock"; M.mkdir(exist_ok=True)
CHROME = "/usr/bin/google-chrome"


def img(p, s, extra=""):
    return f'<img src="{Path(p).as_uri()}" style="width:{s}px;height:{s}px;object-fit:contain;{extra}">'


def pill(html, bg, fg=K["fg"], pad="0 14px", h=36, extra=""):
    return (f'<div style="display:flex;align-items:center;gap:8px;height:{h}px;padding:{pad};border-radius:{h}px;'
            f'background:{bg};color:{fg};{extra}">{html}</div>')


def panel(d, active):
    apps = "".join(pill(img(icons.get(d, "app", a[0]), 30), K["sel"] if a[0] == active else "transparent", pad="0 9px", h=44)
                   for a in icons.APPS)
    tray = "".join(f'<span class="nf" style="font-size:19px">{g}</span>' for g in TRAY)
    return f'''<div style="position:absolute;left:12px;right:12px;bottom:10px;height:58px;border-radius:29px;display:flex;
align-items:center;gap:4px;padding:0 8px;background:#F8FAFBE6;box-shadow:0 6px 24px #20282840">
{pill(cat(2), K["sel"], h=44)}<div style="width:8px"></div>{apps}<div style="flex:1"></div>
<div style="display:flex;gap:16px;color:{K["muted"]};margin-right:12px">{tray}</div>
{pill("󰥔 01:12", "#E4EDF1", K["muted"], h=40, extra="font-family:'JetBrainsMono Nerd Font';font-size:16px")}
{pill("Sat 19 Dec", "#DCEBD8", K["green"], h=40, extra="font-size:16px")}</div>'''


def titlebar(title):
    dot = lambda c: f'<span style="width:14px;height:14px;border-radius:7px;background:{c}"></span>'
    return f'''<div style="height:34px;background:{K["header"]};color:{K["header_fg"]};display:flex;align-items:center;
padding:0 12px;gap:10px">{cat(1, K["header_fg"])}<span style="flex:1;text-align:center">{title}</span>
{dot(K["lime"])}{dot(K["sel"])}{dot("#D0574A")}</div>'''


def files(d):
    side = "".join(f'<div style="display:flex;gap:10px;align-items:center;padding:6px 10px;border-radius:8px;'
                   f'{"background:" + K["sel"] if n == "Home" else ""}">{img(icons.get(d, "folder", k), 22)}{n}</div>'
                   for n, k in [("Home", "")] + icons.FOLDERS[:6])
    cell = lambda p, n, sel=False: (f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;padding:12px 4px;'
                                    f'border-radius:12px;{"background:" + K["sel"] if sel else ""}">{img(p, 80)}<span>{n}</span></div>')
    grid = "".join(cell(icons.get(d, "folder", k), n, n == "projects") for n, k in icons.FOLDERS)
    grid += "".join(cell(icons.get(d, "mime", k), n) for n, k in icons.FILES)
    win = f'''<div style="position:absolute;left:230px;top:70px;width:1460px;border-radius:10px 10px 4px 4px;overflow:hidden;
box-shadow:0 18px 50px #0006;background:{K["bg"]};color:{K["fg"]}">{titlebar("Home — Dolphin")}
<div style="height:46px;display:flex;align-items:center;gap:14px;padding:0 16px;border-bottom:1px solid #E1E8EA;color:{K["muted"]}">
<span class="nf" style="font-size:18px">  </span>{pill("Home", "#EEF1F2", h=32)}<div style="flex:1"></div>
<span class="nf" style="font-size:18px">󰍉  󰕰  󰍜</span></div>
<div style="display:flex;height:760px"><div style="width:220px;padding:14px 10px;background:#EFF3F4;font-size:15px">
<div style="color:{K["muted"]};font-size:13px;margin:0 0 6px 10px">Places</div>{side}</div>
<div style="flex:1;padding:22px;display:grid;grid-template-columns:repeat(8,1fr);align-content:start;gap:10px;font-size:15px">
{grid}</div></div></div>'''
    return page(win + panel(d, "Dolphin"))


def menu(d):
    tiles = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 0;border-radius:14px;'
                    f'background:#EFF3F4">{img(icons.get(d, "app", a[0]), 48)}<span>{a[0]}</span></div>' for a in icons.APPS[:12])
    box = f'''<div style="position:absolute;left:12px;bottom:80px;width:560px;padding:18px;border-radius:26px;background:#F8FAFBF2;
box-shadow:0 10px 40px #20282855;color:{K["fg"]}">
{pill('<span class="nf">󰍉</span> <span style="color:' + K["muted"] + '">Type to search…</span>', "#EEF1F2", h=44)}
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:16px 0">{tiles}</div>
<div style="display:flex;gap:8px">{pill(cat(1) + " swayam 黒猫", K["sel"], h=40)}<div style="flex:1"></div>
{pill('<span class="nf">󰤄</span>', "#EEF1F2", h=40)}{pill('<span class="nf">󰐥</span>', "#F3D9D5", K["red"], h=40)}</div></div>'''
    return page(box + panel(d, "Konsole"))


if __name__ == "__main__":
    for d in ("kuro", "sora", "mori"):
        for name, fn in (("files", files), ("menu", menu)):
            f = M / f"{d}-{name}.html"; f.write_text(fn(d))
            subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1920,1080",
                            f"--screenshot={M / f'{d}-{name}.png'}", f.as_uri()], check=True, capture_output=True)
            print(M / f"{d}-{name}.png")


LOOKS = [
    ("kuro", "Kuro", "黒", "Cat-ear folders", "Papirus app icons: flat and bold, 8000+ apps, so nothing falls back to an "
     "icon in another style. Folders turn into the cat: fur-black with two ears, sky-blue symbols. Matches the dark title bars."),
    ("sora", "Sora", "空", "Round badges", "Tela-circle: every app sits in a round badge, the same shape as the pills on "
     "your taskbar and prompt, so the bar reads as one even row. Folders in the wallpaper's sky blue with white symbols."),
    ("mori", "Mori", "森", "Leaf folders", "The smallest change: app icons stay as they are now (each app's own logo, "
     "Breeze for KDE apps). Folders turn leaf green from the tree in the wallpaper, with a small leaf on the tab."),
]


def pdf():
    frames = [("files", "Files"), ("menu", "Menu open")]
    pages = "".join(f'''<section class="page"><header><span class="num">{i}</span><h1>{n} <span class="k">{kj}</span></h1>
<p class="tag">{tag} · {fl}</p></header><p class="idea">{idea if f == "files" else "Same icons in the app menu and taskbar."}</p>
<img src="{(M / f'{k}-{f}.png').as_uri()}"></section>''' for i, (k, n, kj, tag, idea) in enumerate(LOOKS, 1) for f, fl in frames)
    note = ('<section class="page"><h1>Notes</h1><ul class="idea"><li>IntelliJ, CLion, Docker and MySQL Workbench point at '
            'their own icon files, so no theme changes them by itself. Applying a direction adds small launcher overrides in '
            '<code>~/.local/share/applications</code> so they follow the theme (shown that way here).</li>'
            '<li>Folder colours are sampled wallpaper colours: fur #202828, sky #309CDC, leaf #57915B.</li>'
            '<li>Nothing is applied yet. Pick one (or mix: e.g. Sora apps with Kuro folders).</li></ul></section>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Icon Looks</title><style>
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:10mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:3mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0;font-size:14pt;color:#5D6A6C}} .idea{{margin:1mm 0 4mm;font-size:12pt;min-height:12mm}}
img{{display:block;width:100%;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}}
</style></head><body>{pages}{note}</body></html>'''
    out = PREV / "icon-looks.html"; out.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--no-pdf-header-footer", f"--print-to-pdf={PREV / 'icon-looks.pdf'}",
                    out.as_uri()], check=True, capture_output=True)
    print(PREV / "icon-looks.pdf")


if __name__ == "__main__" and "pdf" in sys.argv:
    pdf()
