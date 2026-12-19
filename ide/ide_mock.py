"""IntelliJ window mock (new UI layout) for one direction. window(d, "main"|"debug") -> full HTML page 1600x960.
main = TaskService.java with an error + warning and the Run console; debug = paused at line 42 with Frames/Variables."""
from ide_hl import lines, render
from ide_looks import FONTS
from ide_panels import cat, console, debug, eye, ico, paw, tree

CODE = lines()


def editor(d, frame):
    first, last = (14, 40) if frame == "main" else (19, 45)
    nekodo = "lime" in d; out = []
    for n in range(first, last + 1):
        toks = CODE[n - 1]
        marks = {}
        if frame == "main" and n == 36: marks = {"tsk": "err"}
        if frame == "main" and n == 35: marks = {"task": "warn"}
        code = render(toks, d["syn"], marks)
        if frame == "debug" and n == 36: code = code.replace("tsk", "task")   # the debug run has the fix
        if frame == "debug" and n == 40: code += f'<span class="inl">today: size = 7</span>'
        if frame == "debug" and n == 41: code += f'<span class="inl">today: size = 7</span>'
        if frame == "debug" and n == 42: code += f'<span class="inl">done: 4</span>'
        bg = d["exec"] if frame == "debug" and n == 42 else d["cur"] if frame == "main" and n == 36 else ""
        mark = ""
        if frame == "debug" and n in (26, 42):
            mark = paw(d["bp"], 1.4) if nekodo else f'<span class="bp" style="background:{d["bp"]}"></span>'
        if frame == "debug" and n == 42 and nekodo:
            mark = eye() + mark
        if frame == "main" and n == 36 and d["name"] == "Washi":
            mark = f'<span class="hanko">誤</span>'
        out.append(f'<div class="ln" style="{f"background:{bg};" if bg else ""}"><span class="g">{mark}<i>{n}</i></span>'
                   f'<span class="code">{code}</span></div>')
    tip = ""
    if frame == "main":
        tip = (f'<div class="tip" style="top:{(36 - first) * d["lh"] + d["lh"] + 4}px"><b style="color:{d["err"]}">Cannot resolve symbol \'tsk\'</b>'
               f'<div style="color:{d["muted"]};margin-top:4px">Rename reference to <u style="color:{d["accent"]}">task</u> &nbsp;Alt+Shift+Enter</div></div>')
    return "".join(out) + tip


def tabs(d):
    t = [("TodoApplication.java", "C"), ("TaskController.java", "C"), ("TaskService.java", "C"), ("application.yml", "")]
    s = ""
    for name, _ in t:
        act = name == "TaskService.java"
        s += (f'<div class="tab" style="{f"color:{d["fg"]};box-shadow:inset 0 -2px {d["tab_ul"]};" if act else ""}">'
              f'{name}{ico("x", d["muted"], 12) if act else ""}</div>')
    return s


def window(d, frame):
    gap, r, nk = d["gap"], d["radius"], "lime" in d
    face = "".join(f'@font-face{{font-family:"{k}";src:url("{v.as_uri()}")}}' for k, v in FONTS.items())
    isl = f"background:{d['side']};border-radius:{r}px;" + ("box-shadow:0 1px 3px #0E3A5A1F;" if gap else "")
    line = "" if gap else f"border-right:1px solid {d['hair']};"
    tc, tm = d["top_fg"], d["top_muted"]
    run_c = d["lime"] if nk else d["syn"]["str"].split(";")[0][6:]
    strip = lambda names: "".join(f'<div class="si">{ico(n, d["muted"] if not nk else "#5D6A6C")}</div>' for n in names)
    bottom_title = ("Debug" if frame == "debug" else "Run") + " &nbsp;<b style='font-weight:600;color:" + d["fg"] + "'>TodoApplication</b>"
    bottom = debug(d, paw(d["bp"], 1.2) if nk else "") if frame == "debug" else console(d)
    corner_cat = f'<div style="position:absolute;right:26px;bottom:14px;opacity:.85">{cat("#202828", 4)}</div>' if nk else ""
    return f"""<!doctype html><meta charset="utf-8"><style>{face}
*{{box-sizing:border-box}} body{{margin:0;width:1600px;height:960px;background:{d['canvas']};font:13px "Noto Sans",sans-serif;color:{d['side_fg']};overflow:hidden}}
.top{{height:44px;background:{d['top']};color:{tc};display:flex;align-items:center;gap:14px;padding:0 14px}}
.chip{{display:flex;align-items:center;gap:6px;padding:4px 8px;border-radius:6px;font-weight:600}}
.body{{display:grid;grid-template-columns:44px 270px 1fr 44px;grid-template-rows:1fr 250px;gap:{gap}px;padding:{gap}px;padding-top:{gap}px;height:{960 - 44 - 26}px}}
.strip{{grid-row:1/3;display:flex;flex-direction:column;align-items:center;gap:6px;padding-top:6px;{'' if gap else f'background:{d["side"]};border-right:1px solid {d["hair"]};'}}}
.si{{width:32px;height:32px;display:grid;place-items:center;border-radius:7px}}
.panel{{{isl}{line}overflow:hidden;position:relative}} .ph{{height:34px;display:flex;align-items:center;gap:8px;padding:0 12px;font-weight:600}}
.row{{height:24px;display:flex;align-items:center;gap:6px;white-space:nowrap;margin:0 6px}}
.ed{{background:{d['editor']};border-radius:{r}px;overflow:hidden;position:relative;{'' if gap else f'border-bottom:1px solid {d["hair"]};'}}}
.tabs{{height:38px;display:flex;border-bottom:1px solid {d['hair']};background:{d['editor'] if gap else d['side']}}}
.tab{{display:flex;align-items:center;gap:8px;padding:0 14px;color:{d['muted']}}}
.ln{{height:{d['lh']}px;display:flex;align-items:center;font:{d['size']}px/{d['lh']}px "{d['font']}";color:{d['fg']};white-space:pre}}
.g{{width:66px;flex:none;display:flex;align-items:center;justify-content:flex-end;gap:6px;padding-right:14px;color:{d['gutter']};position:relative;font-size:12.5px}}
.g i{{font-style:normal}} .bp{{width:11px;height:11px;border-radius:50%;display:inline-block}}
.err{{text-decoration:wavy underline {d['err']} 1.5px;text-underline-offset:3px}} .warn span{{color:{d['muted']}!important;text-decoration:underline dotted {d['warn']} 1.5px;text-underline-offset:4px}}
.inl{{font:italic 12.5px "{d['font']}";color:{d['muted']};margin-left:18px;padding:0 6px;border-radius:4px;background:{d['cur']}}}
.hanko{{font:700 11px serif;color:#fff;background:{d['err']};width:16px;height:16px;display:grid;place-items:center;border-radius:2px;transform:rotate(-6deg)}}
.tip{{position:absolute;left:300px;background:{d['side']};border:1px solid {d['hair']};border-radius:8px;padding:10px 14px;box-shadow:0 6px 18px #0002;font-size:13px}}
.con{{font:12.5px/20px "{d['font']}";padding:6px 12px;white-space:pre;color:{d['fg']}}}
.status{{height:26px;display:flex;align-items:center;gap:6px;padding:0 14px;color:{d['muted']};font-size:12px;{'' if gap else f'border-top:1px solid {d["hair"]};background:{d["side"]};'}}}
</style>
<div class="top"><span style="display:flex;gap:7px">{''.join(f'<span style="width:12px;height:12px;border-radius:50%;background:{x}"></span>' for x in ((d['lime'], '#E4EDF1', '#5D6A6C') if nk else (d['accent'], d['hair'], d['gutter'])))}</span>
{ico('menu', tm)}<span class="chip"><span style="background:{d['accent'] if not nk else d['lime']};color:{'#fff' if not nk else '#202828'};border-radius:4px;padding:0 4px;font-size:11px">TD</span>todo {ico('down', tm, 12)}</span>
<span class="chip" style="font-weight:400">{ico('branch', tm)} main {ico('down', tm, 12)}</span><span style="flex:1"></span>
<span class="chip" style="font-weight:400">{ico('run', tm)} TodoApplication {ico('down', tm, 12)}</span>{ico('play', run_c)}{ico('bug', run_c)}{ico('stop', d['err'] if frame == 'debug' else tm)}
<span style="width:10px"></span>{ico('search', tm)}{ico('gear', tm)}</div>
<div class="body"><div class="strip">{strip(['folder', 'commit', 'struct', 'db'])}<span style="flex:1"></span>{strip(['run', 'bug', 'term'])}</div>
<div class="panel"><div class="ph">Project {ico('down', d['muted'], 12)}</div>{tree(d)}</div>
<div class="ed"><div class="tabs">{tabs(d)}</div><div style="position:relative;padding-top:4px">{editor(d, frame)}</div>{corner_cat}</div>
<div class="strip" style="grid-column:4;grid-row:1/3">{strip(['bell', 'db'])}</div>
<div class="panel" style="grid-column:2/4;{'background:' + d['editor'] + ';' if not gap else ''}border-top:{'0' if gap else '1px solid ' + d['hair']}"><div class="ph">{bottom_title}</div>
{'<div class="con">' + bottom + '</div>' if frame == 'main' else bottom}</div></div>
<div class="status">todo {ico('chev', d['muted'], 10)} src {ico('chev', d['muted'], 10)} main {ico('chev', d['muted'], 10)} java {ico('chev', d['muted'], 10)} dev.swayam.todo {ico('chev', d['muted'], 10)} service {ico('chev', d['muted'], 10)} TaskService
<span style="flex:1"></span>{'36:26' if frame == 'main' else '42:9'} &nbsp; LF &nbsp; UTF-8 &nbsp; 4 spaces &nbsp; {ico('branch', d['muted'], 12)} main</div>"""
