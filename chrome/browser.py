"""Draws a maximized Chrome 159 window (Linux, scale 1) from a theme palette, so every direction is judged on the same
tabs, page and new tab. Only what a Chrome theme (or, for Sora, our own new-tab page) can change differs between them.
Geometry measured off Chrome 159 at 1920x1080: tab strip 42, toolbar 46, bookmarks bar 30 (his setting: new tab only)."""
from pathlib import Path

H = Path(__file__).resolve().parent; A = H / "assets"
TS, TB, BB = 42, 46, 30
UI = "'Noto Sans',sans-serif"
TABS = [("spring.io", "Spring Boot :: Spring Boot"), ("leetcode.com", "3. Longest Substring Without Repeating…"),
        ("takeuforward.org", "Strivers A2Z DSA Course/Sheet"), ("github.com", "Swayam020 (Swayam Maheshwari) · GitHub"),
        ("baeldung.com", "Spring Bean Scopes | Baeldung"), ("docs.oracle.com", "Optional (Java SE 25 & JDK 25)"),
        ("youtube.com", "Spring Start Here – Chapter 5 – YouTube")]
MARKS = [("spring.io", "Spring docs"), ("leetcode.com", "LeetCode"), ("takeuforward.org", "Striver A2Z"),
         ("github.com", "GitHub"), ("baeldung.com", "Baeldung"), ("mail.google.com", "Gmail"), ("youtube.com", "YouTube")]
SHORTCUTS = [("github.com", "GitHub"), ("leetcode.com", "LeetCode"), ("takeuforward.org", "Striver"),
             ("spring.io", "Spring"), ("youtube.com", "YouTube"), ("mail.google.com", "Gmail"),
             ("claude.ai", "Claude"), ("linkedin.com", "LinkedIn")]


def fav(dom, s=16): return f'<img src="{(A / "fav" / f"{dom}.png").as_uri()}" style="width:{s}px;height:{s}px;flex:none">'


def ico(d, col, s=20, w=1.8):   # stroked 24-unit icon
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round">{d}</svg>')


I = dict(back='<path d="M19 12H5M11 6l-6 6 6 6"/>', fwd='<path d="M5 12h14M13 6l6 6-6 6"/>',
         reload='<path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4v7h-7"/>', star='<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
         tune='<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
         puzzle='<path d="M9 4h4v3a2 2 0 1 0 4 0V4h3v6h-3a2 2 0 1 0 0 4h3v6h-6v-3a2 2 0 1 0-4 0v3H4v-6h3a2 2 0 1 0 0-4H4V4z"/>',
         dots='<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
         plus='<path d="M12 5v14M5 12h14"/>', x='<path d="M6 6l12 12M18 6L6 18"/>', down='<path d="M6 9l6 6 6-6"/>',
         min='<path d="M6 12h12"/>', max='<rect x="6" y="6" width="12" height="12" rx="1"/>',
         mic='<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
         lens='<circle cx="12" cy="12" r="3"/><path d="M4 9V6a2 2 0 0 1 2-2h3M15 4h3a2 2 0 0 1 2 2v3M20 15v3a2 2 0 0 1-2 2h-3M9 20H6a2 2 0 0 1-2-2v-3"/>',
         search='<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>', pencil='<path d="M4 20h4L19 9l-4-4L4 16z"/>',
         grid='<g fill="currentColor" stroke="none">' + "".join(f'<circle cx="{x}" cy="{y}" r="1.8"/>' for x in (5, 12, 19) for y in (5, 12, 19)) + '</g>')


def tabstrip(p, active=0, tabs=TABS):
    w, x, out = 236, 48, []
    for i, (dom, title) in enumerate(tabs):
        on = i == active; col = p["tab_text"] if on else p["tab_bg_text"]
        bg = f'background:{p["toolbar"]} {p.get("toolbar_img", "")};border-radius:10px 10px 0 0;' if on else ""
        sep = "" if on or i + 1 == active or i == len(tabs) - 1 else f'<div style="position:absolute;right:0;top:9px;width:1px;height:18px;background:{col};opacity:.35"></div>'
        out.append(f'<div style="position:absolute;left:{x}px;top:6px;width:{w}px;height:36px;{bg}display:flex;align-items:center;gap:9px;'
                   f'padding:0 10px 0 14px;box-sizing:border-box;color:{col};font:13px {UI}">{fav(dom)}<span style="flex:1;white-space:nowrap;'
                   f'overflow:hidden;text-overflow:clip;-webkit-mask:linear-gradient(90deg,#000 85%,transparent)">{title}</span>{ico(I["x"], col, 14, 2)}{sep}</div>')
        x += w
    c = p["tab_bg_text"]
    caps = "".join(f'<div style="width:46px;display:flex;justify-content:center">{ico(I[k], c, 16)}</div>' for k in ("min", "max", "x"))
    return (f'<div style="position:relative;height:{TS}px;background:{p["frame"]} {p.get("frame_img", "")}">'
            f'<div style="position:absolute;left:12px;top:11px">{ico(I["down"], c, 18)}</div>{"".join(out)}'
            f'<div style="position:absolute;left:{x + 8}px;top:11px">{ico(I["plus"], c, 20)}</div>'
            f'<div style="position:absolute;right:4px;top:12px;display:flex">{caps}</div></div>')


def toolbar(p, url):
    b = p["icon"]
    btn = lambda k, dim=False: f'<div style="width:36px;display:flex;justify-content:center;opacity:{.45 if dim else 1}">{ico(I[k], b)}</div>'
    host, rest = (url.split("/", 1) + [""])[:2]
    text = (f'<span style="color:{p["omni_text"]}">{host}</span><span style="color:{p["omni_dim"]}">/{rest}</span>' if url else
            f'<span style="color:{p["omni_dim"]}">Search Google or type a URL</span>')
    return (f'<div style="height:{TB}px;background:{p["toolbar"]} {p.get("toolbar_img", "")};display:flex;align-items:center;padding:0 8px;gap:2px">'
            f'{btn("back")}{btn("fwd", True)}{btn("reload")}<div style="flex:1;height:34px;margin:0 8px;border-radius:17px;background:{p["omni"]};'
            f'display:flex;align-items:center;gap:12px;padding:0 14px;font:14px {UI}">{ico(I["tune"], b, 18)}<span style="flex:1">{text}</span>'
            f'{ico(I["star"], b, 18)}</div>{btn("puzzle")}<div style="width:26px;height:26px;border-radius:50%;margin:0 6px;'
            f'background:{p["avatar"]};color:{p["avatar_fg"]};font:600 14px/26px {UI};text-align:center">S</div>{btn("dots")}</div>')


def bookmarks(p):
    items = "".join(f'<div style="display:flex;align-items:center;gap:7px;padding:0 9px">{fav(d)}<span>{n}</span></div>' for d, n in MARKS)
    return (f'<div style="height:{BB}px;background:{p["toolbar"]};display:flex;align-items:center;padding-left:8px;'
            f'font:12.5px {UI};color:{p["bookmark"]};border-bottom:1px solid {p["line"]}">{items}</div>')


def google_ntp(p, bg_html):
    """Chrome's own new tab page over a theme background image: white logo, search box, shortcuts, Customize button."""
    h, lab = 1080 - TS - TB - BB, "color:#fff;text-shadow:0 1px 3px #000a"
    tiles = "".join(f'<div style="width:112px;text-align:center"><div style="width:48px;height:48px;margin:0 auto 8px;border-radius:50%;'
                    f'background:#F1F3F4;display:flex;align-items:center;justify-content:center">{fav(d, 24)}</div>'
                    f'<div style="font:12.5px {UI};{lab}">{n}</div></div>' for d, n in SHORTCUTS)
    return (f'<div style="position:relative;height:{h}px;overflow:hidden">{bg_html}'
            f'<div style="position:absolute;right:20px;top:14px;display:flex;gap:18px;align-items:center;font:13px {UI};{lab}">Gmail'
            f'<span>Images</span><span style="color:#fff">{ico(I["grid"], "#fff", 22)}</span><div style="width:32px;height:32px;'
            f'border-radius:50%;background:{p["avatar"]};color:{p["avatar_fg"]};font:600 15px/32px {UI};text-align:center">S</div></div>'
            f'<img src="{(A / "google-white.png").as_uri()}" style="position:absolute;left:824px;top:{int(h * .2)}px;width:272px">'
            f'<div style="position:absolute;left:668px;top:{int(h * .2) + 128}px;width:584px;height:48px;border-radius:24px;background:#fff;'
            f'box-shadow:0 1px 6px #0004;display:flex;align-items:center;gap:14px;padding:0 18px;box-sizing:border-box;font:16px {UI};color:#5F6368">'
            f'{ico(I["search"], "#5F6368")}<span style="flex:1">Search Google or type a URL</span>{ico(I["mic"], "#5F6368")}{ico(I["lens"], "#5F6368")}</div>'
            f'<div style="position:absolute;left:{960 - 4 * 112}px;top:{int(h * .2) + 208}px;display:flex">{tiles}</div>'
            f'<div style="position:absolute;right:18px;bottom:16px;height:32px;border-radius:16px;background:#fff;display:flex;'
            f'align-items:center;gap:8px;padding:0 14px;font:13px {UI};color:#1B6062;box-shadow:0 1px 4px #0003">{ico(I["pencil"], "#1B6062", 16)}Customize Chrome</div></div>')


def window(p, frame, ntp_html=None):
    """frame 'ntp' = new tab page (bookmarks bar shown, as in his profile); 'page' = Spring docs among 7 tabs."""
    if frame == "ntp":
        tabs = [("github.com", "Swayam020 (Swayam Maheshwari) · GitHub"), ("takeuforward.org", "Strivers A2Z DSA Course/Sheet")]
        head = tabstrip(p, 2, tabs + [("spring.io", "New Tab")]).replace(f'{(A / "fav" / "spring.io.png").as_uri()}"', '"', 1)
        body = toolbar(p, "") + bookmarks(p) + ntp_html
    else:
        head = tabstrip(p); body = (toolbar(p, "docs.spring.io/spring-boot/index.html") +
                                    f'<img src="{(A / "page-spring.png").as_uri()}" style="display:block;width:1920px">')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden}}'
            f'img[src=""]{{visibility:hidden}}</style></head><body>{head}{body}</body></html>')
