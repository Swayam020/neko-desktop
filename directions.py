"""Build previews/custom-directions.html (+ .pdf via headless Chrome): one cover with the three looks side by side,
then one page per direction with its screenshot, colours (hex + where in the wallpaper) and font."""
import html, subprocess
from pathlib import Path
from palettes import DIRECTIONS, contrast

HERE = Path(__file__).parent; PREV = HERE.parent / "previews"
FONTS = Path.home() / ".local/share/fonts/custom-theme"
SOURCE = {  # where each role's colour comes from in the wallpaper
    "bg": "cloud", "window": "cloud", "header": "sky / cat", "fg": "cat fur", "accent": "sky",
    "select_bg": "sky", "keyword": "", "string": "", "number": "", "comment": "", "type": "",
}
WALL = {"aozora": dict(header="sky", bg="cloud", accent="sky", keyword="sky", string="leaf", number="sunlit path",
                       comment="shade", type="shade-teal"),
        "komorebi": dict(header="leaf, sunlit", bg="sunlit path", accent="leaf", keyword="leaf", string="sky",
                         number="sunlit path", comment="shade", type="shade-teal"),
        "kuroneko": dict(header="cat fur", bg="cloud", accent="sky", keyword="cat fur", string="leaf", number="sky",
                         comment="shade", type="shade-teal")}
ROLES = [("header", "Title bars"), ("bg", "Page"), ("accent", "Highlight"),
         ("keyword", "Java keywords"), ("string", "Text in quotes"), ("number", "Numbers"),
         ("comment", "Comments"), ("type", "Class names")]
FONTFILE = {"Maple Mono": "MapleMono-Regular.ttf", "M PLUS 1 Code": "MPLUS1Code[wght].ttf"}


def col(d, role):
    return d["syn"][role] if role in d["syn"] else d[role]


def swatches(k, d):
    out = []
    for role, label in ROLES:
        c = col(d, role); ink = "#FFFFFF" if contrast(c, "#FFFFFF") > contrast(c, "#202828") else "#202828"
        out.append(f'<div class="sw"><div class="chip" style="background:{c};color:{ink}">{c}</div>'
                   f'<b>{label}</b><span>from the {WALL[k][role]}</span></div>')
    return "".join(out)


def page(i, k, d):
    return f"""<section class="page">
  <header><span class="num">{i}</span><h1>{d['name']} <span class="kanji">{d['kanji']}</span></h1>
  <p class="tag">{d['tagline']}</p></header>
  <p class="idea">{html.escape(d['idea'])}</p>
  <div class="row"><img class="shot" src="{k}.png">
  <div class="side"><div class="sws">{swatches(k, d)}</div>
  <div class="font"><b>Code font: {d['font']}</b><div class="sample" style="font-family:'{d.get('family', d['font'])}'">
  public record Book(<br>&nbsp;&nbsp;String title) {{}}</div></div></div></div>
</section>"""


def build():
    faces = "".join(f"@font-face{{font-family:'{f}';src:url('file://{FONTS / n}')}}" for f, n in FONTFILE.items())
    cover = ('<figure><img src="../custom-theme/refs/wall-4.png"><figcaption><b>Your wallpaper</b> '
             'Black Cat Blue Sky: every colour comes from here</figcaption></figure>')
    cover += "".join(f'<figure><img src="{k}.png"><figcaption><b>{i}. {d["name"]} {d["kanji"]}</b> {d["tagline"]}'
                    f'</figcaption></figure>' for i, (k, d) in enumerate(DIRECTIONS.items(), 1))
    body = "".join(page(i, k, d) for i, (k, d) in enumerate(DIRECTIONS.items(), 1))
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>Wallpaper Themes</title><style>{faces}
@page{{size:297mm 210mm;margin:0}}
body{{margin:0;font:11pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828;background:#fff}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:11mm 13mm;page-break-after:always;overflow:hidden}}
h1{{font-size:24pt;margin:0;font-weight:700}} .kanji{{font-family:'Noto Serif CJK JP',serif;color:#1B75B7;margin-left:4mm}}
header{{display:flex;align-items:baseline;gap:5mm}} .num{{font-size:24pt;color:#9EB060;font-weight:700}}
.tag{{margin:0;font-size:13pt;color:#5B6F7C}} .idea{{margin:2mm 0 4mm;font-size:12pt}}
.shot{{width:196mm;height:110.25mm;border-radius:3mm;display:block;flex:none}}
.row{{display:flex;gap:6mm;margin-top:4mm}} .side{{flex:1}} .sws{{display:grid;grid-template-columns:1fr 1fr;gap:3mm 3mm}}
.sw{{font-size:10pt;line-height:1.25}} .sw span{{display:block;color:#5B6F7C}}
.chip{{height:8mm;border-radius:1.5mm;font:9pt monospace;display:flex;align-items:center;padding-left:2mm;margin-bottom:1mm;border:0.3mm solid #0002}}
.font{{font-size:10pt;margin-top:4mm}} .sample{{font-size:12pt;margin:2mm 0;padding:3mm;background:#F2F5F6;border-radius:2mm}}
.cover h1{{font-size:26pt}} .cover p{{font-size:11pt;margin:1mm 0 3mm}}
.grid{{display:grid;grid-template-columns:118mm 118mm;gap:3mm 8mm;justify-content:center}} figure{{margin:0}}
figure img{{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:2mm;display:block}} figcaption{{font-size:10.5pt;margin-top:1mm}}
.how{{margin-top:3mm;font-size:12pt;background:#EEF5FA;padding:4mm 5mm;border-radius:2mm}}
</style></head><body>
<section class="page cover"><h1>Three themes made from your wallpaper</h1>
<p>Each one recolours KDE (windows, Dolphin), Konsole, VS Code, and later IntelliJ + CLion. Every colour is picked from the
Black Cat Blue Sky wallpaper and checked to be easy to read.</p>
<div class="grid">{cover}</div>
<div class="how"><b>How to choose:</b> reply with 1, 2 or 3, or mix them, for example "title bars from 3, code colours from 1".
The next pages show each one bigger.</div></section>
{body}</body></html>"""
    (PREV / "custom-directions.html").write_text(doc)
    subprocess.run(["/usr/bin/google-chrome", "--headless=new", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    f"--print-to-pdf={PREV / 'custom-directions.pdf'}", (PREV / "custom-directions.html").as_uri()],
                   check=True, capture_output=True)
    print(PREV / "custom-directions.pdf")


if __name__ == "__main__":
    build()
