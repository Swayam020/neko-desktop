"""previews/desktop-looks.html + .pdf from mock/<look>-<frame>.png (run mock.py first)."""
import subprocess
from parts import M, PREV
LOOKS = [
    ("neko", "Neko", "猫", "Pills", "Same soft rounded pills as your terminal prompt. A floating cloud-white taskbar: the "
     "pixel cat opens the menu, the open app sits on a sky pill, time and date are pills. Dark title bars with three "
     "small round buttons. No desktop widget: the wallpaper stays clear."),
    ("sora", "Sora", "空", "8-bit", "Hard pixel edges like an old game. A thin top bar with a pixel clock, and a small "
     "dock at the bottom with pixel grass on top and the cat sitting on its end (click the cat for the menu). Light "
     "sky title bars with square pixel buttons. A big white pixel clock in the sky, top right."),
    ("kuro", "Kuro", "黒", "Black cat", "A full-width black bar that matches the black title bars, with the cat sitting "
     "on its left end (green cat eyes). Green line under the open app. Dark menu. A small dark clock card top right "
     "that says おかえり (welcome home)."),
]
FRAMES = [("desktop", "Desktop"), ("launcher", "Menu open")]
pages = "".join(f'''<section class="page"><header><span class="num">{i}</span><h1>{n} <span class="k">{kj}</span></h1>
<p class="tag">{tag} · {fl}</p></header><p class="idea">{idea if f == "desktop" else "Same look with the app menu open."}</p>
<img src="{M}/{k}-{f}.png"></section>''' for i, (k, n, kj, tag, idea) in enumerate(LOOKS, 1) for f, fl in FRAMES)
html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Desktop Looks</title><style>
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:10mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:3mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0;font-size:14pt;color:#5D6A6C}} .idea{{margin:1mm 0 4mm;font-size:12pt;min-height:12mm}}
img{{display:block;width:100%;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}}
</style></head><body>{pages}</body></html>'''
(PREV / "desktop-looks.html").write_text(html)
subprocess.run(["/usr/bin/google-chrome", "--headless=new", "--no-pdf-header-footer", f"--print-to-pdf={PREV / 'desktop-looks.pdf'}",
                (PREV / "desktop-looks.html").as_uri()], check=True, capture_output=True)
print(PREV / "desktop-looks.pdf")
