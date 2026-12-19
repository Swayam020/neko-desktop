"""Login directions, two frames each: login (Plasma Login Manager greeter) and lock (lock screen once the form has
faded). The form is the greeter's fixed Breeze layout (measured from KDE's own screenshot, refs/plasma-login-1.png,
scaled to 1080p); only what scene.py draws can change. python3 looks.py -> mock/<d>-<frame>.png; looks.py pdf."""
import subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from scene import SCENES   # noqa: E402

MOCK, CHROME, PREV = H / "mock", "/usr/bin/google-chrome", H.parents[1] / "previews"
SH = "filter:drop-shadow(0 1px 3px #000000a0)"   # Breeze's text shadow on the Complementary (white) text
ICONS = {"Sleep": '<path d="M30 8a17 17 0 1 0 10 26A19 19 0 0 1 30 8z"/><path d="M36 8h7l-7 8h7"/>',
         "Restart": '<path d="M38 18a15 15 0 1 0 2 12"/><path d="M40 8v10H30"/>',
         "Shut Down": '<path d="M16 14a16 16 0 1 0 16 0"/><path d="M24 6v18"/>',
         "Other...": '<rect x="6" y="12" width="36" height="9" rx="1"/><rect x="6" y="27" width="36" height="9" rx="1"/>'}


def form(avatar, ui=True, clock="08:42", date="Saturday, 19 December 2026"):
    c = (f'<div class="c" style="top:62px;font:700 128px/1 \'Noto Sans\';{SH}">{clock}</div>'
         f'<div class="c" style="top:250px;font:500 43px/1.2 \'Noto Sans\';{SH}">{date}</div>')
    if not ui: return c
    acts = "".join(f'<div style="position:absolute;left:{960 + (i - 1.5) * 172 - 60}px;top:825px;width:120px;text-align:center;{SH}">'
                   f'<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round">{p}</svg>'
                   f'<div style="font:20px \'Noto Sans\';margin-top:6px">{n}</div></div>' for i, (n, p) in enumerate(ICONS.items()))
    return (c + f'<div class="c" style="top:360px;border-radius:50%;box-shadow:0 0 0 3px #ffffffd0,0 2px 8px #00000060">{avatar(165)}</div>'
            f'<div class="c" style="top:556px;font:27px \'Noto Sans\';{SH}">swayam</div>'
            '<div class="c" style="top:625px;display:flex;gap:9px">'
            '<div style="width:336px;height:43px;box-sizing:border-box;background:#F8FAFB;border:2px solid #1670B5;border-radius:4px;'
            'font:20px/39px \'Noto Sans\';color:#5D6A6C;padding-left:10px">Password</div>'
            '<div style="width:43px;height:43px;box-sizing:border-box;background:#F8FAFB;border:1px solid #9EAAAD;border-radius:4px;'
            'display:flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 18 18"><path d="M6 3l6 6-6 6" '
            'stroke="#1B2222" stroke-width="1.8" fill="none"/></svg></div></div>' + acts +
            f'<div style="position:absolute;left:12px;bottom:10px;font:18px \'Noto Sans\';{SH}">Desktop Session: Plasma (Wayland)</div>')


def page(d, mode):
    bg, av = SCENES[d]
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden}}'
            'body{position:relative;color:#fff} .c{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap}</style>'
            f'</head><body>{bg(mode)}{form(av, ui=mode == "login")}</body></html>')


def shoot(d, f):
    MOCK.mkdir(exist_ok=True); h = MOCK / f"{d}-{f}.html"; h.write_text(page(d, f))
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1920,1080", "--force-device-scale-factor=1",
                    f"--screenshot={MOCK / f'{d}-{f}.png'}", h.as_uri()], check=True, capture_output=True)
    print(MOCK / f"{d}-{f}.png")


LOOKS = [
    ("pixel", "Pixel", "ドット", "Title screen", "Picks up straight from the boot splash: the same sky, pixel clouds drifting at three "
     "depths, and the boot's paw trail ends at the pixel cat sitting on the cloud bank. Your avatar is the cat's face."),
    ("sora", "Sora", "空", "The window", "Your live wallpaper itself, playing and softly blurred behind the form; after you log in "
     "the blur lifts and you're already on the desktop. Avatar: the wallpaper's own cat."),
    ("sumi", "Sumi", "墨", "Ink print", "A Japanese ink print: washi-textured ink, a big brush-drawn cat with its eyes shut, "
     "one sky-blue brush line, a red hanko seal. Avatar: a seal with 猫."),
]
FRAMES = [("login", "Login screen (after boot)"), ("lock", "Lock screen, form faded (you're away)")]
LOCK = {"pixel": "The cat curls up and naps on the clouds until you're back.",
        "sora": "The wallpaper comes back sharp and keeps playing, only the clock on top.",
        "sumi": "The cat opens its eyes and keeps watch. The kanji turns to 留守番 (minding the house)."}


def pdf():
    pages = "".join(f'''<section class="page"><header><span class="num">{i}</span><h1>{n} <span class="k">{kj}</span></h1>
<p class="tag">{tag} · {fl}</p></header><p class="idea">{idea if f == "login" else LOCK[k]}</p>
<img src="{(MOCK / f'{k}-{f}.png').as_uri()}"></section>''' for i, (k, n, kj, tag, idea) in enumerate(LOOKS, 1) for f, fl in FRAMES)
    note = ('<section class="page"><h1>Notes</h1><ul class="idea">'
            '<li>Your login screen is KDE\'s new <b>Plasma Login Manager</b> (not SDDM). Its layout is fixed: clock, avatar, '
            'password, buttons stay exactly as drawn here. What changes is the background (a small wallpaper plugin we write), '
            'your avatar, and the colours/cursor/icons synced from your desktop.</li>'
            '<li>The clock and labels are always white with a shadow (Plasma draws them that way), so every look keeps a mid-to-dark background.</li>'
            '<li>One look covers both screens: the lock screen uses the same plugin with its own setting.</li>'
            '<li>Applying needs one <code>sudo</code> command from you (the login screen runs as a system user, so the plugin, '
            'icons, pointer and Plasma style get installed system-wide).</li>'
            '<li>Motion: Pixel = clouds drift, cat blinks; Sora = the video plays; Sumi = still, only the eyes change.</li>'
            '<li>Nothing is applied yet. Pick one (or mix, e.g. Pixel login with Sora lock).</li></ul></section>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Login Looks</title><style>
@page{{size:297mm 210mm;margin:0}} body{{margin:0;font:12pt/1.45 'Noto Sans','Noto Sans CJK JP',sans-serif;color:#202828}}
.page{{width:297mm;height:210mm;box-sizing:border-box;padding:10mm 14mm;page-break-after:always;overflow:hidden}}
header{{display:flex;align-items:baseline;gap:5mm}} h1{{margin:0;font-size:24pt}}
.k{{font-family:'Noto Serif CJK JP',serif;color:#1670B5;margin-left:3mm}} .num{{font-size:24pt;font-weight:700;color:#2C742C}}
.tag{{margin:0;font-size:14pt;color:#5D6A6C}} .idea{{margin:1mm 0 4mm;font-size:12pt;min-height:12mm}}
img{{display:block;width:100%;border-radius:3mm;box-shadow:0 1mm 4mm #20282833}}
</style></head><body>{pages}{note}</body></html>'''
    out = PREV / "login-looks.html"; out.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--no-pdf-header-footer", f"--print-to-pdf={PREV / 'login-looks.pdf'}",
                    out.as_uri()], check=True, capture_output=True)
    print(PREV / "login-looks.pdf")


if __name__ == "__main__":
    pdf() if "pdf" in sys.argv else [shoot(d, f) for d in SCENES for f, _ in FRAMES]
