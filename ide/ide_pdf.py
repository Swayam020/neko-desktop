"""previews/ide-looks.pdf from mock/*.png (python3 ide_looks.py pdf): cover, per direction a main page (idea + card)
and a signature page (debug pause + 2x zoom), then notes."""
import subprocess

FRAMES = {"main": ("Everyday", "TaskService.java with an error, an unused variable and the Spring Boot run log"),
          "debug": ("Signature moment", "paused at a breakpoint, inline values, frames and variables")}
SWATCH = [("canvas", "Canvas"), ("top", "Top bar"), ("editor", "Page"), ("fg", "Text"), ("accent", "Accent"),
          ("cur", "Current line"), ("exec", "Paused line"), ("err", "Error")]
ZOOM = {"main": (318, 504), "debug": (318, 526)}   # mock px of the 2x crop's top-left (editor around the key line)
MM = 269 * 2 / 1600   # mm per mock px at 2x


def card(d):
    sw = "".join(f'<span class="swc"><span class="sw" style="background:{d[k]}"></span>{label}<br><code>{d[k]}</code></span>'
                 for k, label in SWATCH)
    syn = "".join(f'<span style="{css}">{role}</span> ' for role, css in d["syn"].items() if role not in ("doc", "call"))
    return (f'<div class="card"><div>{sw}</div><p><b>Code font:</b> <span style="font-family:\'{d["font"]}\';font-size:13pt">'
            f'{d["font"]} — return repo.save(task); // 0O1lI</span> · <b>Syntax:</b> <span class="syn" style="font-family:\'{d["font"]}\';'
            f'background:{d["editor"]}">{syn}</span></p><p><b>The one memorable thing:</b> {d["memorable"]}. '
            f'<b>Built with:</b> {d["build"]}. <b>From refs</b> {d["refs"]}.</p></div>')


def pdf(P, H):
    from ide_looks import FONTS
    mock, prev = H / "mock", H.parent.parent / "previews"
    face = "".join(f'@font-face{{font-family:"{k}";src:url("{v.as_uri()}")}}' for k, v in FONTS.items())
    cover = "".join(f'<figure><img src="{(mock / f"{k}-main.png").as_uri()}"><figcaption><b>{i}. {d["name"]}</b> '
                    f'<span class="k">{d["kanji"]}</span> {d["tagline"]}</figcaption></figure>' for i, (k, d) in enumerate(P.items(), 1))
    pages = (f'<section class="page"><h1>IDE + editor looks <span class="k">三案</span></h1><p class="tag">Three light directions for '
             f'IntelliJ, CLion, VS Code and Kate. Same file in all of them; pick one (or a mix) and it is built for all four.</p>'
             f'<div class="cover">{cover}</div></section>')
    for i, (k, d) in enumerate(P.items(), 1):
        for f, (fl, what) in FRAMES.items():
            img = (mock / f"{k}-{f}.png").as_uri(); zx, zy = (v + d["gap"] for v in ZOOM[f])
            body = (f'<p class="idea">{d["idea"]}</p><img class="mid" src="{img}">{card(d)}' if f == "main" else
                    f'<img class="mid" src="{img}"><div class="zoom" style="background-image:url({img});'
                    f'background-position:-{zx * MM:.1f}mm -{zy * MM:.1f}mm"></div><p class="cap">2x zoom of the editor</p>')
            pages += (f'<section class="page"><header><span class="num">{i}</span><h1>{d["name"]} <span class="k">{d["kanji"]}</span></h1>'
                      f'<p class="tag">{d["tagline"]} · {fl}: {what}</p></header>{body}</section>')
    pages += ('<section class="page"><h1>Notes</h1><ul class="idea">'
              '<li><b>Every colour passes the readability rules</b> (python3 ide_looks.py check): code text ≥7:1 on the page, current '
              'line, selection and paused line; every syntax colour ≥4.5:1, also on the paused line; Washi\'s comments ≥4.5:1 on their marker.</li>'
              '<li><b>One look, four apps.</b> IntelliJ and CLion share one theme plugin (UI colours + editor scheme + icon overrides), '
              'VS Code gets a theme extension, Kate/KWrite a syntax theme. Konsole, the desktop and Chrome stay Neko.</li>'
              '<li><b>Sora</b> needs the Islands UI, which IntelliJ/CLion 2026.2 already use (you are on Islands Light under the Kuroneko '
              'colours now). VS Code has no islands: there Sora is the same colours with flat panels.</li>'
              '<li><b>Neko-dō\'s</b> paw breakpoints and cat-eye marker are icon overrides in the theme plugin (JetBrains only); the cat is '
              'IntelliJ\'s own "Background image" setting (bottom-right, 85% opacity). In VS Code it keeps the colours and the font.</li>'
              '<li><b>Washi\'s</b> marker comments work everywhere (a background colour on comments). The red hanko is a JetBrains icon override; '
              'elsewhere errors keep the red wavy line.</li>'
              '<li><b>Fonts</b> are free (SIL OFL) and installed per user: IBM Plex Mono (new, downloaded), Maple Mono and M PLUS 1 Code '
              '(already installed). The UI font stays Noto Sans.</li>'
              '<li>Today\'s Kuroneko is kept as a revert target. Nothing is applied yet.</li></ul></section>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>IDE Looks</title><style>{face}
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:9mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt;white-space:nowrap}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:2mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0 0 2mm;font-size:13pt;color:#5D6A6C}} .idea{{margin:1mm 0 3mm;font-size:12pt}} .idea li{{margin-bottom:3mm}}
img{{display:block;width:100%;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}} img.mid{{width:200mm;margin:0 auto}}
.cover{{display:grid;grid-template-columns:1fr 1fr;gap:5mm 6mm;margin-top:4mm}} figure{{margin:0}} figcaption{{font-size:12pt;margin-top:1.5mm}}
.card{{font-size:11pt;margin-top:3mm}} .card p{{margin:1.5mm 0}} .swc{{display:inline-block;width:32mm;font-size:10pt;vertical-align:top}}
.sw{{display:inline-block;width:5mm;height:5mm;border-radius:1mm;margin-right:1.5mm;vertical-align:-1mm;box-shadow:0 0 0 .3mm #20282840}}
code{{font-size:9.5pt;color:#5D6A6C}} .syn{{padding:.5mm 2mm;border-radius:1mm;font-size:11pt}}
.zoom{{height:36mm;margin:4mm 0 0;border-radius:2mm;background-size:538mm auto;background-repeat:no-repeat;box-shadow:0 .5mm 2mm #20282833}}
.cap{{margin:1mm 0 0;font-size:10pt;color:#5D6A6C}}
</style></head><body>{pages}</body></html>'''
    out = prev / "ide-looks.html"; out.write_text(html)
    subprocess.run(["/usr/bin/google-chrome", "--headless=new", "--no-pdf-header-footer", f"--print-to-pdf={prev / 'ide-looks.pdf'}",
                    out.as_uri()], check=True, capture_output=True)
    print(prev / "ide-looks.pdf")
