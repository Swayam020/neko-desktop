"""Chrome directions, two frames each: the new tab page and daily browsing (Spring docs among 7 tabs).
python3 looks.py -> contrast check + mock/<d>-<frame>.png; python3 looks.py pdf -> previews/chrome-looks.pdf."""
import subprocess, sys
from urllib.parse import quote
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent), str(H.parent / "login")]
from browser import A, I, SHORTCUTS, UI, fav, google_ntp, ico, window   # noqa: E402
from palettes import contrast                                         # noqa: E402
from scene import CLOUD, CLOUDS, SHADE, pixel as pixel_scene          # noqa: E402
from parts import M as DESK, clock, pixels                            # noqa: E402
from pixel import grid                                                # noqa: E402

MOCK, CHROME, PREV = H / "mock", "/usr/bin/google-chrome", H.parents[1] / "previews"
WALL = (DESK / "wallpaper.png").as_uri()
NTP_H = 1080 - 42 - 46 - 30

P = {
    "neko": dict(frame="#202828", tab_text="#1B2222", tab_bg_text="#C9D6DA", toolbar="#F8FAFB", icon="#3F5560", omni="#EAF0F2",
                 omni_text="#1B2222", omni_dim="#5D6A6C", bookmark="#1B2222", line="#E1E8EA", avatar="#B9D35A", avatar_fg="#202828"),
    "pixel": dict(frame="#309CDC", tab_text="#1B2222", tab_bg_text="#1B2222", toolbar="#F8FAFB", icon="#1B6062", omni="#E4EDF1",
                  omni_text="#1B2222", omni_dim="#56666A", bookmark="#1B2222", line="#D9E6E9", avatar="#202828", avatar_fg="#B9D35A"),
    "sora": dict(frame="#D3E8F6", tab_text="#1B2222", tab_bg_text="#1B2222", toolbar="#F8FAFB", icon="#1670B5", omni="#EAF2F8",
                 omni_text="#1B2222", omni_dim="#56666A", bookmark="#1B2222", line="#DCEAF3", avatar="#1670B5", avatar_fg="#FFFFFF"),
}


def pixel_frame_img():
    """Tab-strip image: sky with small pixel clouds, tiles every 960 px (a real theme_frame PNG later)."""
    spots = [(0, 30, 0), (2, 330, 3), (1, 560, 0), (2, 790, 2)]   # 2 px pixels, above the tab titles
    svg = "".join(f'<g transform="translate({x} {y})">{cloud_svg(CLOUDS[i], 2)}</g>' for i, x, y in spots)
    data = quote(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="42">{svg}</svg>')
    return f"url('data:image/svg+xml;utf8,{data}') repeat-x"


def cloud_svg(g, px):
    rows = grid(g); out = []
    for r, row in enumerate(rows):
        col = SHADE if r == len(rows) - 1 else CLOUD
        out += [f'<rect x="{c * px}" y="{r * px}" width="{px}" height="{px}" fill="{col}"/>' for c, on in enumerate(row) if on]
    return "".join(out)


P["pixel"]["frame_img"] = pixel_frame_img()


def neko_ntp():
    scrim = "radial-gradient(ellipse 34% 30% at 50% 46%,#10202ab0,#10202a50 60%,transparent)"   # baked into the PNG
    return f'<div style="position:absolute;inset:0;background:{scrim},url({WALL}) center bottom/cover"></div>'


def pixel_ntp():
    return f'<div style="position:absolute;left:0;top:{NTP_H - 1080}px;width:1920px;height:1080px">{pixel_scene("login")}</div>'


def sora_ntp():
    """Our own new tab page (an extension overriding chrome://newtab): the live wallpaper playing, the panel's pill language."""
    pill = "background:#F8FAFBE8;border-radius:999px;box-shadow:0 2px 10px #20282830;backdrop-filter:blur(8px)"
    tiles = "".join(f'<div style="display:flex;align-items:center;gap:8px;height:38px;padding:0 16px 0 12px;{pill};'
                    f'font:14px {UI};color:#1B2222">{fav(d, 20)}{n}</div>' for d, n in SHORTCUTS)
    return (f'<div style="position:absolute;inset:0;background:url({WALL}) center bottom/cover">'
            f'<div style="position:absolute;left:50%;top:150px;transform:translateX(-50%);display:flex;gap:14px;align-items:center">'
            f'<div style="{pill};padding:20px 34px">{clock("08:42", 12, "#202828")}</div>'
            f'<div style="{pill};padding:0 26px;height:60px;display:flex;align-items:center;font:600 22px {UI};color:#2C742C">Sat 19 Dec</div></div>'
            f'<div style="position:absolute;left:50%;top:330px;transform:translateX(-50%);width:640px;height:54px;{pill};display:flex;'
            f'align-items:center;gap:14px;padding:0 22px;box-sizing:border-box;font:16px {UI};color:#56666A">{ico(I["search"], "#1670B5")}'
            f'<span style="flex:1">Search Google or type a URL</span></div>'
            f'<div style="position:absolute;left:50%;top:412px;transform:translateX(-50%);display:flex;gap:10px">{tiles}</div>'
            f'<div style="position:absolute;left:18px;bottom:14px;{pill};padding:6px 14px;font:12.5px {UI};color:#3F5560">'
            f'&#9654; Black Cat Blue Sky · plays while the tab is visible</div></div>')


NTP = {"neko": neko_ntp, "pixel": pixel_ntp, "sora": sora_ntp}


def check():
    bad = 0
    for k, p in P.items():
        for label, fg, bg, need in [("inactive tab", "tab_bg_text", "frame", 4.5), ("active tab", "tab_text", "toolbar", 7),
                                    ("omnibox", "omni_text", "omni", 7), ("omnibox hint", "omni_dim", "omni", 4.5),
                                    ("bookmarks", "bookmark", "toolbar", 7), ("toolbar icons", "icon", "toolbar", 3)]:
            r = contrast(p[fg], p[bg]); bad += r < need
            print(f"{k:6} {label:14} {p[fg]} on {p[bg]}  {r:5.2f}  {'OK' if r >= need else 'LOW'}")
    if bad: raise SystemExit("contrast check failed")


def shoot(d, f):
    MOCK.mkdir(exist_ok=True); h = MOCK / f"{d}-{f}.html"
    h.write_text(window(P[d], f, google_ntp(P[d], NTP[d]()) if f == "ntp" and d != "sora" else
                        f'<div style="position:relative;height:{NTP_H}px;overflow:hidden">{sora_ntp()}</div>'))
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1920,1080", "--force-device-scale-factor=1",
                    f"--screenshot={MOCK / f'{d}-{f}.png'}", h.as_uri()], check=True, capture_output=True)
    print(MOCK / f"{d}-{f}.png")


if __name__ == "__main__":
    if "pdf" in sys.argv:
        from chrome_pdf import pdf; pdf(P, MOCK, PREV, CHROME)
    else:
        check(); [shoot(d, f) for d in P for f in ("ntp", "page")]
