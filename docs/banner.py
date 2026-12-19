"""README banner: the pixel cat on a sky strip, the palette as swatches. python3 docs/banner.py -> docs/img/banner.png
(HTML rendered by headless Chrome so the real fonts are used; needs google-chrome and the fonts from the README)."""
import subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent; ROOT = H.parent
sys.path[:0] = [str(ROOT), str(ROOT / "desktop")]
from palettes import DIRECTIONS
from parts import cat

N = DIRECTIONS["nekodo"]
SWATCH = [("cat", "#202828"), ("sky", "#31A4E8"), ("cloud", "#E4EDF1"), ("leaf", N["accent"]), ("eye", N["dark_accent"]),
          ("string", N["syn"]["string"]), ("number", N["syn"]["number"]), ("type", N["syn"]["type"]),
          ("function", N["syn"]["function"]), ("comment", N["syn"]["comment"])]
CLOUD = [(70, 46, 9), (300, 30, 6), (860, 54, 8), (1060, 26, 5)]   # x, y, width in 8 px cells


def cloud(x, y, w):
    return "".join(f'<i style="left:{x + 8 * i}px;top:{y + (8 if i in (0, w - 1) else 0)}px;height:{8 if i in (0, w - 1) else 16}px"></i>'
                   for i in range(w))


def html():
    sw = "".join(f'<span><b style="background:{c}"></b>{n}<br><code>{c}</code></span>' for n, c in SWATCH)
    return f'''<!doctype html><meta charset="utf-8"><style>
body{{margin:0;width:1280px;height:400px;overflow:hidden;font-family:'M PLUS 1 Code',monospace;color:#1B2222;
background:linear-gradient(#BFE3F7,#E4EDF1 62%,#F8FAFB 62%)}}
i{{position:absolute;width:8px;background:#FFFFFF}}
.cat{{position:absolute;right:110px;bottom:146px;line-height:0}} .grass{{position:absolute;left:0;right:0;top:248px;height:12px;
background:repeating-linear-gradient(90deg,#57915B 0 16px,#749248 16px 32px)}}
h1{{position:absolute;left:72px;top:92px;margin:0;font-size:68px;letter-spacing:-1px;font-weight:700}}
h1 em{{font:400 44px 'Noto Serif CJK JP',serif;font-style:normal;color:#202828;margin-left:18px}}
p{{position:absolute;left:76px;top:184px;margin:0;font-size:21px;color:#2B3535}}
.sw{{position:absolute;left:72px;top:288px;display:flex;gap:22px;font-size:14px}}
.sw b{{display:block;width:84px;height:30px;border-radius:8px;box-shadow:0 0 0 1px #20282826;margin-bottom:6px}}
code{{font-size:12px;color:#5D6A6C}}</style>
{"".join(cloud(*c) for c in CLOUD)}<div class="grass"></div><div class="cat">{cat(8)}</div>
<h1>neko-desktop<em>黒猫</em></h1><p>A light KDE Plasma theme kit built around a black cat on a blue-sky day.</p>
<div class="sw">{sw}</div>'''


if __name__ == "__main__":
    (H / "img").mkdir(exist_ok=True); page = H / "img" / "banner.html"; page.write_text(html())
    subprocess.run(["google-chrome", "--headless=new", "--hide-scrollbars", "--window-size=1280,400",
                    f"--screenshot={H / 'img' / 'banner.png'}", page.as_uri()], check=True, capture_output=True)
    page.unlink(); print(H / "img" / "banner.png")
