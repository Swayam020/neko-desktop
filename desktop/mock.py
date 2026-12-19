"""Three desktop looks (taskbar, title bars, launcher, clock) in the Neko terminal's style, two frames each.
Writes mock/<look>-<frame>.html + .png. The wallpaper is not designed or changed: it is only the backdrop."""
import subprocess
from parts import K, M, ICONS, TRAY, cat, clock, window, icon, page

FAV = list(ICONS)
TIME, DATE, DATE_JP = "01:12", "Sat 19 Dec", "12月19日 土曜日"
TITLE = "~/ThemePreview — Konsole"


def pill(html, bg, fg=K["fg"], pad="0 14px", h=36, extra=""):
    return (f'<div style="display:flex;align-items:center;gap:8px;height:{h}px;padding:{pad};border-radius:{h}px;'
            f'background:{bg};color:{fg};{extra}">{html}</div>')


def launcher_grid(cell, tile_bg, fg):
    return "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 0;'
                   f'border-radius:14px;background:{tile_bg};color:{fg}">{icon(n, cell)}<span>{n}</span></div>' for n in FAV)


# ---- 1 Neko pills: everything is a rounded pill, like the prompt -------------------------------------------
def neko(menu):
    tray = "".join(f'<span class="nf" style="font-size:19px">{g}</span>' for g in TRAY)
    apps = "".join(pill(icon(n, 30), K["sel"] if n == "Konsole" else "transparent", pad="0 9px", h=44) for n in FAV[:7])
    panel = f'''<div style="position:absolute;left:12px;right:12px;bottom:10px;height:58px;border-radius:29px;display:flex;
align-items:center;gap:6px;padding:0 8px;background:#F8FAFBE6;box-shadow:0 6px 24px #20282840">
{pill(cat(2), K["sel"], pad="0 14px", h=44)}<div style="width:10px"></div>{apps}<div style="flex:1"></div>
{pill(tray, "#EEF1F2", K["muted"], h=40, extra="gap:14px")}{pill("󰥔 " + TIME, "#E4EDF1", K["muted"], h=40, extra="font-family:'JetBrainsMono Nerd Font';font-size:16px")}
{pill(DATE, "#DCEBD8", K["green"], h=40, extra="font-size:16px")}</div>'''
    dot = lambda c: f'<span style="width:14px;height:14px;border-radius:7px;background:{c}"></span>'
    bar = f'''<div style="height:34px;background:{K["header"]};color:{K["header_fg"]};display:flex;align-items:center;
padding:0 12px;gap:10px">{cat(1, K["header_fg"])}<span style="flex:1;text-align:center">{TITLE}</span>
{dot(K["lime"])}{dot(K["sel"])}{dot("#D0574A")}</div>'''
    body = window(380, 110, 1160, bar, radius=14) + panel
    if menu:
        body += f'''<div style="position:absolute;left:12px;bottom:80px;width:520px;padding:18px;border-radius:26px;
background:#F8FAFBF2;box-shadow:0 10px 40px #20282855;color:{K["fg"]}">
{pill('<span class="nf">󰍉</span> <span style="color:' + K["muted"] + '">Type to search…</span>', "#EEF1F2", h=44)}
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:16px 0">{launcher_grid(44, "#EFF3F4", K["fg"])}</div>
<div style="display:flex;gap:8px">{pill(cat(1) + " swayam 黒猫", K["sel"], h=40)}<div style="flex:1"></div>
{pill('<span class="nf">󰤄</span>', "#EEF1F2", h=40)}{pill('<span class="nf">󰜉</span>', "#EEF1F2", h=40)}{pill('<span class="nf">󰐥</span>', "#F3D9D5", K["red"], h=40)}</div></div>'''
    return page(body)


# ---- 2 Sora 8-bit: hard pixel edges, a sky top bar with a pixel clock, the cat sits on the dock ----------
OUTLINE = lambda c, w=2: "filter:" + " ".join(f"drop-shadow({x}px {y}px 0 {c})" for x, y in ((w, 0), (-w, 0), (0, w), (0, -w)))  # pixel outline so the black cat shows on dark grass
STEP = "polygon(0 6px,6px 6px,6px 0,calc(100% - 6px) 0,calc(100% - 6px) 6px,100% 6px,100% calc(100% - 6px),calc(100% - 6px) calc(100% - 6px),calc(100% - 6px) 100%,6px 100%,6px calc(100% - 6px),0 calc(100% - 6px))"


def sora(menu):
    tray = "".join(f'<span class="nf" style="font-size:17px">{g}</span>' for g in TRAY)
    top = f'''<div style="position:absolute;left:0;right:0;top:0;height:34px;background:#F8FAFBD9;display:flex;align-items:center;
padding:0 16px;gap:14px;color:{K["fg"]};border-bottom:3px solid {K["header"]}"><b>黒猫</b>
<span style="display:flex;gap:6px">{"".join(f'<span style="width:12px;height:12px;background:{K["accent"] if i == 0 else "#C9D3D6"}"></span>' for i in range(4))}</span>
<div style="flex:1;display:flex;justify-content:center;gap:14px;align-items:center">{clock(TIME, 3, K["header"])}<span>{DATE_JP}</span></div>
<span style="display:flex;gap:16px;color:{K["muted"]}">{tray}</span></div>'''
    grass = "".join(f'<span style="width:8px;height:{6 + (i * 7) % 9}px;background:#2C742C"></span>' for i in range(70))
    apps = "".join(f'<div style="position:relative;padding:8px">{icon(n, 40)}'
                   + (f'<span style="position:absolute;left:24px;bottom:-4px;width:8px;height:8px;background:{K["accent"]}"></span>' if n == "Konsole" else "")
                   + '</div>' for n in FAV[:7])
    dock = f'''<div style="position:absolute;left:50%;bottom:14px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:stretch">
<div style="display:flex;align-items:flex-end;justify-content:space-between;height:14px;padding:0 6px;{OUTLINE("#F8FAFB")}">{grass}</div>
<div style="display:flex;align-items:center;gap:6px;padding:6px 18px 6px 96px;background:#F8FAFB;clip-path:{STEP};
box-shadow:inset 0 0 0 3px {K["header"]}">{apps}</div>
<div style="position:absolute;left:14px;bottom:20px;{OUTLINE("#F8FAFB")}">{cat(4, K["header"], eyes=K["lime"])}</div></div>'''
    btn = lambda g: f'<span class="nf" style="width:26px;height:22px;display:grid;place-items:center;background:#F8FAFB;box-shadow:inset 0 0 0 2px {K["header"]};font-size:13px">{g}</span>'
    bar = f'''<div style="height:36px;background:linear-gradient(90deg,{K["sky"]},#F8FAFB);color:{K["fg"]};display:flex;align-items:center;
padding:0 10px;gap:8px;border-bottom:3px solid {K["header"]};font-family:'JetBrainsMono Nerd Font'">{cat(1)}<span style="flex:1;text-align:center">{TITLE}</span>
{btn("󰖰")}{btn("󰖯")}{btn("󰖭")}</div>'''
    win = window(380, 120, 1160, bar, radius=0, shadow=f"0 0 0 3px {K['header']},10px 10px 0 #20282855")
    body = top + win + dock + f'''<div style="position:absolute;right:56px;top:70px;text-align:right;color:#fff;filter:drop-shadow(5px 5px 0 {K["accent"]})">
{clock(TIME, 14, "#FFFFFF")}<div style="font-size:22px;margin-top:10px;font-weight:600">{DATE_JP}</div></div>''' * (not menu)
    if menu:
        body += f'''<div style="position:absolute;left:50%;bottom:122px;transform:translateX(-50%);width:600px;padding:20px;background:#F8FAFB;
clip-path:{STEP};box-shadow:inset 0 0 0 3px {K["header"]};color:{K["fg"]}">
<div style="height:40px;display:flex;align-items:center;padding:0 12px;box-shadow:inset 0 0 0 2px {K["header"]};font-family:'JetBrainsMono Nerd Font'">󰍉 <span style="color:{K["muted"]};margin-left:8px">search_</span></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:14px">{launcher_grid(44, K["sky"], K["fg"]).replace("border-radius:14px", "border-radius:0")}</div></div>'''
    return page(body)


# ---- 3 Kuro: a black-cat bar that continues the title bars; cat ears rise above the launcher, lime eyes --
def kuro(menu):
    tray = "".join(f'<span class="nf" style="font-size:19px">{g}</span>' for g in TRAY)
    apps = "".join(f'<div style="position:relative;height:52px;padding:0 12px;display:grid;place-items:center">{icon(n, 32)}'
                   + (f'<span style="position:absolute;left:14px;right:14px;bottom:0;height:4px;border-radius:2px;background:{K["lime"]}"></span>' if n == "Konsole" else "")
                   + '</div>' for n in FAV[:7])
    panel = f'''<div style="position:absolute;left:0;right:0;bottom:0;height:52px;background:{K["header"]};display:flex;align-items:center;
padding:0 18px 0 120px;gap:2px;color:{K["header_fg"]}">{apps}<div style="flex:1"></div>
<span style="display:flex;gap:18px;color:#AFC0C6;margin-right:24px">{tray}</span>
<div style="text-align:right;line-height:1.15"><div class="mono" style="font-size:18px">{TIME}</div><div style="font-size:12px;color:#AFC0C6">{DATE_JP}</div></div></div>
<div style="position:absolute;left:22px;bottom:14px;{OUTLINE(K["header_fg"])}">{cat(5, K["header"], eyes=K["lime"])}</div>'''
    eye = lambda c, g="": f'<span class="nf" style="width:18px;height:18px;border-radius:9px;display:grid;place-items:center;background:{c};color:{K["header"]};font-size:11px">{g}</span>'
    bar = f'''<div style="height:36px;background:{K["header"]};color:{K["header_fg"]};display:flex;align-items:center;padding:0 14px;gap:12px">
<span style="color:{K["lime"]}">●</span><span style="flex:1">{TITLE}</span>{eye("#3A4646")}{eye("#3A4646")}{eye(K["lime"], "󰖭")}</div>'''
    body = window(380, 90, 1160, bar, radius=12) + panel
    if not menu:
        body += f'''<div style="position:absolute;right:40px;top:40px;width:300px;padding:18px 22px;border-radius:16px;background:#202828E6;color:{K["header_fg"]}">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="font-size:44px">{TIME}</span>{cat(2, K["header_fg"], eyes=K["lime"])}</div>
<div style="color:#AFC0C6">{DATE_JP}</div><div style="margin-top:10px;color:{K["lime"]}">おかえり, swayam</div></div>'''
    else:
        body += f'''<div style="position:absolute;left:12px;bottom:64px;width:540px;padding:18px;border-radius:18px;background:#202828F2;color:{K["header_fg"]};box-shadow:0 10px 40px #0006">
<div style="height:42px;border-radius:10px;background:#2C3636;display:flex;align-items:center;padding:0 14px;color:#AFC0C6" class="nf">󰍉&nbsp; Type to search…</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:16px 0">{launcher_grid(44, "#2C3636", K["header_fg"])}</div>
<div style="display:flex;gap:10px;align-items:center">{cat(1, K["lime"])}<span>swayam</span><div style="flex:1"></div><span class="nf" style="font-size:20px;color:#AFC0C6">󰤄 &nbsp;󰜉 &nbsp;<span style="color:#E0857A">󰐥</span></span></div></div>'''
    return page(body)


if __name__ == "__main__":
    for name, fn in (("neko", neko), ("sora", sora), ("kuro", kuro)):
        for frame, menu in (("desktop", False), ("launcher", True)):
            f = M / f"{name}-{frame}.html"; f.write_text(fn(menu))
            subprocess.run(["/usr/bin/google-chrome", "--headless=new", "--hide-scrollbars", "--window-size=1920,1080",
                            f"--screenshot={M / f'{name}-{frame}.png'}", f.as_uri()], check=True, capture_output=True)
            print(M / f"{name}-{frame}.png")
