"""Build previews/terminal-looks.html + .pdf (one page per terminal look) from previews/terminal-<look>.png,
and previews/terminal-backgrounds.html + .pdf (the neko look on each background in bg/) from terminal-neko-<bg>.png."""
import subprocess
from pathlib import Path
P = Path(__file__).resolve().parents[2] / "previews"
LOOKS = [  # key, name, kanji, tag, what makes it different
    ("sumi", "Sumi", "墨", "Ink", "Bold cat-black blocks that continue the black title bars: your name with a cat, the folder, "
     "a cat-eye-green git tag, the Java version and the time. Two lines, arrow below. (Was number 2.)"),
    ("neko", "Neko", "猫", "Cosy", "A black cat sitting with its back to you on the grass, like in your wallpaper, greets you "
     "with your laptop's details. Soft rounded colour pills in the prompt. (Was number 3.)"),
    ("kaomoji", "Kaomoji", "顔文字", "Cat moods", "The prompt is a cat face that reacts: happy when a command works, "
     "crying in red when it fails, sleepy after a slow one. Greets you with おかえり (welcome home)."),
    ("kanji", "Kanji", "漢字", "Labels", "Every piece gets a kanji tile: 所 place (folder), 枝 branch (git), 珈 coffee (Java), "
     "時 time, and 猫 cat before the arrow (turns red on errors). Today's date at the top, Japanese style."),
    ("sora", "Sora", "空", "Sky strip", "One strip of arrow blocks shading from the cat's black through deep sky, sky and "
     "light sky to cloud white and grass green, like a slice of your wallpaper laid sideways."),
]
BACKGROUNDS = [
    ("neko-sora", "Sora", "空", "Sky", "A soft blue sky fades down into the page, with white pixel clouds at the top and a "
     "strip of pale pixel grass at the bottom where a faint cat sits, like your wallpaper."),
    ("neko-seigaiha", "Seigaiha", "青海波", "Waves", "The classic Japanese wave pattern of overlapping arcs, very faint, "
     "over the whole window, with a faint pixel cat in the corner. Busiest of the three."),
    ("neko-washi", "Washi", "和紙", "Paper", "Warm handmade-paper colour with soft fibres, and a trail of faint paw "
     "prints walking up across the window. The calmest and warmest of the three."),
]


def build(name, title, items):
    pages = "".join(f'''<section class="page"><header><span class="num">{i}</span><h1>{n} <span class="k">{kj}</span></h1>
<p class="tag">{tag}</p></header><p class="idea">{idea}</p><img src="terminal-{k}.png"></section>'''
                    for i, (k, n, kj, tag, idea) in enumerate(items, 1))
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:10mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:3mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0;font-size:14pt;color:#5D6A6C}} .idea{{margin:1mm 0 4mm;font-size:12pt}}
img{{display:block;height:146mm;margin:0 auto;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}}
</style></head><body>{pages}</body></html>'''
    (P / f"{name}.html").write_text(html)
    subprocess.run(["/usr/bin/google-chrome", "--headless=new", "--no-pdf-header-footer",
                    f"--print-to-pdf={P / f'{name}.pdf'}", (P / f"{name}.html").as_uri()], check=True, capture_output=True)
    print(P / f"{name}.pdf")


build("terminal-looks", "Terminal Looks", LOOKS)
build("terminal-backgrounds", "Terminal Backgrounds", BACKGROUNDS)
