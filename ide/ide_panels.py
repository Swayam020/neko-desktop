"""Panel contents for the IDE mocks: icons, project tree, Run console, Debug panel. Pure HTML strings."""
import sys
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "desktop"), str(H.parent / "pointer")]
from parts import cat_grid, pixels   # noqa: E402
from pixel import PAW, grid          # noqa: E402

_P = {  # 16 px stroke icons (currentColor)
    "folder": '<path d="M2 4.5h4l1.5 1.5H14v6.5H2z"/>', "play": '<path d="M5 3.5v9l7-4.5z" fill="currentColor"/>',
    "bug": '<ellipse cx="8" cy="9" rx="3.5" ry="4"/><path d="M8 5V13M2.5 7l2 1M13.5 7l-2 1M2.5 12l2-1M13.5 12l-2-1M6 4l-1-2M10 4l1-2"/>',
    "stop": '<rect x="4" y="4" width="8" height="8" fill="currentColor"/>', "search": '<circle cx="7" cy="7" r="4"/><path d="M10 10l3.5 3.5"/>',
    "gear": '<circle cx="8" cy="8" r="2.2"/><path d="M8 1.8v2M8 12.2v2M1.8 8h2M12.2 8h2M3.6 3.6L5 5M11 11l1.4 1.4M3.6 12.4L5 11M11 5l1.4-1.4"/>',
    "branch": '<circle cx="5" cy="3.5" r="1.5"/><circle cx="5" cy="12.5" r="1.5"/><circle cx="11" cy="6" r="1.5"/><path d="M5 5v6M11 7.5c0 2.5-6 1.5-6 3.5"/>',
    "menu": '<path d="M2.5 4h11M2.5 8h11M2.5 12h11"/>', "commit": '<circle cx="8" cy="8" r="2.5"/><path d="M1.5 8h4M10.5 8h4"/>',
    "struct": '<path d="M3 3h4v3H3zM9 10h4v3H9zM5 6v5.5h4"/>', "term": '<rect x="2" y="3" width="12" height="10" rx="1"/><path d="M4.5 6.5L6.5 8l-2 1.5M8 10h3"/>',
    "bell": '<path d="M4 11V7a4 4 0 018 0v4l1 1H3zM6.5 13.5h3"/>', "db": '<ellipse cx="8" cy="4" rx="5" ry="2"/><path d="M3 4v8c0 1 2 2 5 2s5-1 5-2V4M3 8c0 1 2 2 5 2s5-1 5-2"/>',
    "resume": '<path d="M4 3.5v9M7 3.5v9l6-4.5z" fill="currentColor"/>', "over": '<path d="M2.5 9a5.5 5.5 0 0111 0M13.5 9V5.5M13.5 9H10"/><circle cx="8" cy="12.5" r="1.3" fill="currentColor"/>',
    "into": '<path d="M8 2v8M5 7l3 3 3-3"/><circle cx="8" cy="13" r="1.3" fill="currentColor"/>',
    "out": '<path d="M8 11V3M5 6l3-3 3 3"/><circle cx="8" cy="13" r="1.3" fill="currentColor"/>', "chev": '<path d="M6 4l4 4-4 4"/>',
    "down": '<path d="M4 6l4 4 4-4"/>', "x": '<path d="M4.5 4.5l7 7M11.5 4.5l-7 7"/>', "run": '<path d="M5 3.5v9l7-4.5z"/>',
}


def ico(name, color="currentColor", s=16):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 16 16" fill="none" stroke="{color}" stroke-width="1.3" '
            f'stroke-linecap="round" stroke-linejoin="round" style="flex:none">{_P[name]}</svg>')


def badge(letter, bg):   # IntelliJ-style file/class badge: coloured circle with a letter
    return (f'<span style="display:inline-grid;place-items:center;width:15px;height:15px;border-radius:50%;background:{bg};'
            f'color:#fff;font:700 9px sans-serif;flex:none">{letter}</span>')


TREE = [(0, "d", "todo", "~/projects/todo"), (1, "d", ".idea", ""), (1, "d", "src", ""), (2, "d", "main", ""),
        (3, "d", "java", ""), (4, "d", "dev.swayam.todo", ""), (5, "d", "controller", ""), (6, "C", "TaskController", ""),
        (5, "d", "model", ""), (6, "C", "Task", ""), (6, "E", "Priority", ""), (5, "d", "repo", ""),
        (6, "I", "TaskRepository", ""), (5, "d", "service", ""), (6, "C", "TaskService", "sel"),
        (5, "C", "TodoApplication", ""), (3, "d", "resources", ""), (4, "y", "application.yml", ""),
        (4, "d", "static", ""), (2, "d", "test", ""), (1, "m", "pom.xml", ""), (1, "m", "README.md", ""),
        (0, "d", "External Libraries", ""), (0, "d", "Scratches and Consoles", "")]
BADGE = {"C": ("C", "#3D7FB8"), "E": ("E", "#9A6A1E"), "I": ("I", "#3F8A5A")}


def tree(d):
    rows = []
    for depth, kind, label, note in TREE:
        sel = note == "sel"; bg = f"background:{d['select']};" if sel else ""
        icon = badge(*BADGE[kind]) if kind in BADGE else ico("folder", d["muted"]) if kind == "d" else \
            f'<span style="width:15px;height:15px;border-radius:3px;background:{d["hair"]};flex:none"></span>'
        arrow = ico("down" if kind == "d" and depth < 6 and label not in ("static", ".idea", "test", "External Libraries", "Scratches and Consoles") else "chev", d["muted"], 12) if kind == "d" else '<span style="width:12px"></span>'
        extra = f'<span style="color:{d["muted"]};margin-left:6px">{note}</span>' if note and not sel else ""
        rows.append(f'<div class="row" style="{bg}padding-left:{10 + depth * 16}px;{"border-radius:6px;" if d["radius"] else ""}">'
                    f'{arrow}{icon}<span>{label}</span>{extra}</div>')
    return "".join(rows)


LOG = [("11:02:39.204", "INFO", "Starting TodoApplication using Java 21.0.5 with PID 48211"),
       ("11:02:39.207", "INFO", "No active profile set, falling back to 1 default profile: \"default\""),
       ("11:02:40.118", "INFO", "Bootstrapping Spring Data JPA repositories in DEFAULT mode."),
       ("11:02:40.261", "INFO", "Finished Spring Data repository scanning in 131 ms. Found 1 JPA repository interface."),
       ("11:02:40.902", "INFO", "Tomcat initialized with port 8080 (http)"),
       ("11:02:41.355", "INFO", "HikariPool-1 - Start completed."),
       ("11:02:41.990", "WARN", "spring.jpa.open-in-view is enabled by default. Explicitly configure it to disable this warning"),
       ("11:02:42.412", "INFO", "Tomcat started on port 8080 (http) with context path '/'"),
       ("11:02:42.430", "INFO", "Started TodoApplication in 3.41 seconds (process running for 3.92)")]


def console(d):
    lines = [f'<div style="color:{d["muted"]}">/usr/lib/jvm/java-21-openjdk/bin/java -XX:TieredStopAtLevel=1 '
             f'-Dspring.output.ansi.enabled=always -cp target/classes dev.swayam.todo.TodoApplication</div>']
    for t, lvl, msg in LOG:
        lc = d["warn"] if lvl == "WARN" else d["syn"]["str"].split(";")[0][6:]
        lines.append(f'<div><span style="color:{d["muted"]}">2026-12-19T{t}+05:30</span> <span style="color:{lc};font-weight:600">{lvl:>5}</span> '
                     f'<span style="color:{d["muted"]}">48211 --- [todo] [main]</span> <span style="color:{d["accent"]}">d.s.todo.TodoApplication</span> : {msg}</div>')
    return "".join(lines)


FRAMES = [("completionRate:42", "TaskService (dev.swayam.todo.service)", True),
          ("stats:31", "TaskController (dev.swayam.todo.controller)", False),
          ("invoke:-1", "jdk.internal.reflect.DirectMethodHandleAccessor", False),
          ("doInvoke:255", "InvocableHandlerMethod (org.springframework.web.method.support)", False),
          ("handle:986", "DispatcherServlet (org.springframework.web.servlet)", False)]
VARS = [(0, "this", "{TaskService@9121}", ""), (1, "repo", "{$Proxy112@9188}", "\"SimpleJpaRepository<Task, Long>\""),
        (0, "today", "{ArrayList@9140}", "size = 7"), (1, "0", "{Task@9141}", "\"Review Spring Start Here ch. 9\""),
        (1, "1", "{Task@9142}", "\"Wazuh rule 100231 tuning\""), (1, "2", "{Task@9143}", "\"LeetCode: sliding window x2\""),
        (0, "done", "4", "")]


def debug(d, paw):
    tb = "".join(ico(n, d["accent"] if n == "resume" else d["muted"]) for n in ("resume", "stop", "over", "into", "out"))
    fr = "".join(f'<div class="row" style="{f"background:{d["select"]};" if cur else ""}padding-left:10px">'
                 f'<b style="font-weight:600">{a}</b><span style="color:{d["muted"]}">{b}</span></div>' for a, b, cur in FRAMES)
    vs = "".join(f'<div class="row" style="padding-left:{10 + dep * 18}px">{ico("chev", d["muted"], 12) if v.startswith("{") else "<span style=width:12px></span>"}'
                 f'<span style="color:{d["accent"]}">{n}</span> = <span style="color:{d["muted"]}">{v}</span> '
                 f'<span style="{d["syn"]["str"] if note.startswith(chr(34)) else d["syn"]["num"]}">{note}</span></div>' for dep, n, v, note in VARS)
    return (f'<div style="display:flex;gap:10px;padding:6px 10px;align-items:center">{tb}<span style="color:{d["muted"]};margin-left:8px">'
            f'{paw} Paused at TaskService.java:42 in thread "http-nio-8080-exec-3"</span></div>'
            f'<div style="display:grid;grid-template-columns:44% 1fr;height:calc(100% - 34px);border-top:1px solid {d["hair"]}">'
            f'<div style="border-right:1px solid {d["hair"]};overflow:hidden">{fr}</div><div style="overflow:hidden">{vs}</div></div>')


def paw(color, px=1.4):
    return pixels(grid(PAW), px, color)


EYE = ".####.|######|##..##|######|.####."   # cat-eye execution marker; the middle is the slit


def eye(px=2.5):
    rows = grid(EYE); pupil = [[ch == "." and 0 < c < 5 and r == 2 for c, ch in enumerate(row)] for r, row in enumerate(EYE.split("|"))]
    return (f'<span style="position:relative;display:inline-block">{pixels(rows, px, "#B9D35A")}'
            f'<span style="position:absolute;inset:0">{pixels(pupil, px, "#202828")}</span></span>')


def cat(color, px=3):
    return pixels(cat_grid(), px, color)
