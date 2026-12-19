"""previews/chrome-looks.pdf from mock/*.png (python3 looks.py pdf). Daily frames get a 2x zoom of tabs + toolbar."""
import subprocess
P = MOCK = PREV = CHROME = None   # set by looks.py (a plain import would hit pointer/looks.py on sys.path)

LOOKS = [
    ("neko", "Neko", "黒猫", "One more Neko window",
     "Chrome's tab strip is the same ink black as every Neko title bar, the page area stays cloud-white. Google's own new tab "
     "page sits on a still from your wallpaper, the real cat on the path, with a soft shade behind the search box so labels stay readable."),
    ("pixel", "Pixel", "ドット", "Title-screen sky",
     "Continues the pointer, boot and login: the tab strip is the pixel sky with small pixel clouds above the tab titles, "
     "and every new tab is the login's cloud bank with the paw trail and the cat sitting on it. Google's search box and shortcuts stay."),
    ("sora", "Sora", "空", "The window",
     "A light sky-tinted tab strip, and our own new tab page instead of Google's: your live wallpaper playing, the panel's "
     "pill language (pixel clock + date pill), a search pill and your shortcuts as pills."),
]
CARD = {"neko": "Frame #202828 · active tab + toolbar #F8FAFB · inactive tab text #C9D6DA (10.1:1) · avatar cat-eye #B9D35A · icons #3F5560",
        "pixel": "Frame #309CDC + pixel clouds (PNG) · inactive tab text #1B2222 (5.3:1) · toolbar #F8FAFB · icons #1B6062 · new tab = pixel scene",
        "sora": "Frame #D3E8F6 · tab text #1B2222 (12.8:1) · toolbar #F8FAFB · icons sky #1670B5 · new tab = our extension page (HTML + video)"}
FRAMES = [("ntp", "New tab"), ("page", "Daily browsing: Spring docs among 7 tabs")]


def swatches(k):
    p = P[k]; keys = ("frame", "toolbar", "omni", "tab_bg_text", "icon", "avatar")
    return "".join(f'<span class="sw" style="background:{p[c]}"></span>' for c in keys)


def pdf(p, mock, prev, chrome):
    global P, MOCK, PREV, CHROME; P, MOCK, PREV, CHROME = p, mock, prev, chrome
    pages = ""
    for i, (k, n, kj, tag, idea) in enumerate(LOOKS, 1):
        for f, fl in FRAMES:
            img = (MOCK / f"{k}-{f}.png").as_uri()
            zoom = (f'<div class="zoom" style="background-image:url({img})"></div><p class="cap">2x zoom: tabs + toolbar</p>'
                    if f == "page" else "")
            pages += f'''<section class="page"><header><span class="num">{i}</span><h1>{n} <span class="k">{kj}</span></h1>
<p class="tag">{tag} · {fl}</p></header><p class="idea">{idea if f == "ntp" else CARD[k]} {swatches(k) if f == "page" else ""}</p>
<img class="{"short" if zoom else ""}" src="{img}">{zoom}</section>'''
    note = ('<section class="page"><h1>Notes</h1><ul class="idea">'
            '<li><b>What a Chrome theme can change:</b> tab strip colour or image, active-tab/toolbar colour or image, text colours '
            'for tabs, address bar and bookmarks, and the new tab page background. <b>What it can\'t:</b> the UI font (Chrome uses '
            'your system font, Noto Sans), the tab shapes, Google\'s search box and shortcuts, and the window buttons (Chrome draws '
            'its own —, □, ✕, not the Neko dots, unless you switch on "Use system title bar", which adds a 30 px bar above the tabs).</li>'
            '<li><b>Neko and Pixel</b> are pure themes: one small folder loaded at chrome://extensions (Developer mode → Load unpacked). '
            'No sudo, no permissions. Undo = Settings → Appearance → Reset to default (you\'re on Google\'s green colour now).</li>'
            '<li>Theme images are still pictures: Pixel\'s clouds don\'t drift. Only <b>Sora</b> moves, because its new tab is our own page.</li>'
            '<li><b>Sora\'s cost:</b> it replaces Google\'s new tab, so the Google doodle, the Customize Chrome panel and "most visited" '
            'go (shortcuts become a fixed list we keep in the extension). Chrome asks once "keep this new tab page?". The video plays only '
            'while the tab is visible; a light still is shown first so a new tab opens instantly.</li>'
            '<li>All three keep web pages untouched (no forced dark mode, no page recolouring); only Chrome\'s frame changes.</li>'
            '<li>Mixes work too, e.g. Neko\'s black tab strip with Sora\'s live new tab, or Pixel\'s new tab with Neko\'s strip. '
            'Nothing is applied yet.</li></ul></section>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Chrome Looks</title><style>
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:9mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:3mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0;font-size:14pt;color:#5D6A6C}} .idea{{margin:1mm 0 3mm;font-size:12pt;min-height:12mm}}
.idea li{{margin-bottom:3mm}} .sw{{display:inline-block;width:5mm;height:5mm;border-radius:1mm;margin-left:1.2mm;vertical-align:-1mm;
box-shadow:0 0 0 .3mm #20282840}}
img{{display:block;width:100%;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}} img.short{{width:226mm;margin:0 auto}}
.zoom{{height:26mm;margin:3mm 0 0;border-radius:2mm;background:0 0/538mm auto no-repeat;box-shadow:0 .5mm 2mm #20282833}}
.cap{{margin:1mm 0 0;font-size:10pt;color:#5D6A6C}}
</style></head><body>{pages}{note}</body></html>'''
    out = PREV / "chrome-looks.html"; out.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--no-pdf-header-footer", f"--print-to-pdf={PREV / 'chrome-looks.pdf'}",
                    out.as_uri()], check=True, capture_output=True)
    print(PREV / "chrome-looks.pdf")
