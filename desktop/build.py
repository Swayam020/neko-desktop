"""Build the Neko desktop (picked 19 Dec) into out/:
  out/aurorae/Neko          title bars: dark bar, round top corners, three coloured dot buttons (Aurorae SVG theme)
  out/desktoptheme/neko     Plasma Style: cloud-white pill taskbar, sky pill for the open app, rounded menus/popups
  out/neko-cat.svg          the pixel cat, used as the menu (launcher) button
Shapes are Plasma "frame" SVGs: nine pieces per shape (corners, sides, centre) named <prefix>-topleft etc.
Installed by apply-desktop.sh."""
import shutil
from parts import H, K, cat

OUT = H / "out"


class Svg:
    """Collects pieces laid out side by side (each piece is found by its id, so positions only need to not clash)."""
    def __init__(self): self.parts, self.defs, self.x, self.n = [], [], 0, 0

    def grad(self, kind, stops, **a):
        self.n += 1; gid = f"g{self.n}"
        attrs = " ".join(f'{k}="{v}"' for k, v in a.items())
        st = "".join(f'<stop offset="{o:.4f}" stop-color="{c}" stop-opacity="{op:.3f}"/>' for o, c, op in stops)
        self.defs.append(f'<{kind}Gradient id="{gid}" gradientUnits="userSpaceOnUse" {attrs}>{st}</{kind}Gradient>')
        return f"url(#{gid})"

    def piece(self, pid, w, h, draw):
        x = self.x; self.x += w + 4
        self.parts.append(f'<g id="{pid}"><rect x="{x}" y="0" width="{w}" height="{h}" fill="#000" fill-opacity="0"/>{draw(x)}</g>')

    def text(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.x}" height="200"><defs>{"".join(self.defs)}</defs>'
                + "".join(self.parts) + "</svg>")


QUAD = {  # quarter disc in an r x r cell at (x, 0): circle centre and the arc's two end points
    "topleft": lambda x, r: ((x + r, r), (x, r), (x + r, 0)), "topright": lambda x, r: ((x, r), (x, 0), (x + r, r)),
    "bottomright": lambda x, r: ((x, 0), (x + r, 0), (x, r)), "bottomleft": lambda x, r: ((x + r, 0), (x + r, r), (x, 0))}


def shape(s, prefix, r, fill, op=1.0, p=0, a=0.0, side=10):
    """Rounded rectangle of radius r; with p > 0 a soft shadow of width p (peak opacity a) is drawn around it inside
    the same pieces (Aurorae style). Pieces: corners (p+r)^2, sides side x (p+r), centre side^2."""
    c = p + r; k = p / c if c else 0
    f = f'fill="{fill}" fill-opacity="{op}"'
    for corner, q in QUAD.items():
        def draw(x, corner=corner, q=q):
            (cx, cy), (x1, y1), (x2, y2) = q(x + (p if "right" not in corner else 0), r)
            cy += p if "bottom" not in corner else 0; y1 += p if "bottom" not in corner else 0; y2 += p if "bottom" not in corner else 0
            out = ""
            if p:   # shadow: transparent inside the disc, peak at its edge, fading out over p
                g = s.grad("radial", [(0, "#000", 0), (r / c - .001, "#000", 0), (r / c, "#000", a), (r / c + k * .35, "#000", a * .35), (1, "#000", 0)],
                           cx=cx, cy=cy, r=c)
                out += f'<rect x="{x}" y="0" width="{c}" height="{c}" fill="{g}"/>'
            return out + f'<path d="M{cx},{cy} L{x1},{y1} A{r},{r} 0 0 1 {x2},{y2} Z" {f}/>'
        s.piece(f"{prefix}-{corner}", c, c, draw)
    for sd in ("top", "bottom", "left", "right"):
        horiz = sd in ("top", "bottom"); w, h = (side, c) if horiz else (c, side)
        def draw(x, sd=sd, horiz=horiz, w=w, h=h):
            out_edge = {"top": (0, 0, 0, c), "bottom": (0, c, 0, 0), "left": (x, 0, x + c, 0), "right": (x + c, 0, x, 0)}[sd]
            out = ""
            if p:
                x1, y1, x2, y2 = out_edge if not horiz else (x, out_edge[1], x, out_edge[3])
                g = s.grad("linear", [(0, "#000", 0), (k * .65, "#000", a * .35), (k, "#000", a), (k + .001, "#000", 0), (1, "#000", 0)],
                           x1=x1, y1=y1, x2=x2, y2=y2)
                out += f'<rect x="{x}" y="0" width="{w}" height="{h}" fill="{g}"/>'
            fx, fy, fw, fh = {"top": (x, p, w, r), "bottom": (x, 0, w, r), "left": (x + p, 0, r, h), "right": (x, 0, r, h)}[sd]
            return out + f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" {f}/>'
        s.piece(f"{prefix}-{sd}", w, h, draw)
    s.piece(f"{prefix}-center", side, side, lambda x: f'<rect x="{x}" y="0" width="{side}" height="{side}" {f}/>')


def hints(s, prefix, margin, extra=""):
    for sd in ("top", "bottom", "left", "right"):
        w, h = (2, margin) if sd in ("top", "bottom") else (margin, 2)
        s.piece(f"{prefix}hint-{sd}-{extra}margin" if extra else f"{prefix}hint-{sd}-margin", w, h, lambda x: "")


def frame(r, fill, op, margin, shadow_p, shadow_a, mask=True):
    """A Plasma Style frame: the shape, its blur mask, content margins and a separate shadow ring."""
    s = Svg(); shape(s, "", r, fill, op); s.parts = [p.replace('id="-', 'id="') for p in s.parts]
    if mask:
        m = Svg(); m.x = s.x; m.n = 1000; shape(m, "mask", r, "#000", 1.0); s.parts += m.parts; s.x = m.x
    hints(s, "", margin)
    sh = Svg(); sh.x, sh.n = s.x, 2000; shape(sh, "shadow", r, "#000", 0, shadow_p, shadow_a)
    s.parts += sh.parts; s.defs += sh.defs; s.x = sh.x
    for sd in ("top", "bottom", "left", "right"):   # the ring sits shadow_p outside and overlaps r inside
        s.piece(f"shadow-hint-{sd}-margin", *((2, shadow_p) if sd in ("top", "bottom") else (shadow_p, 2)), lambda x: "")
        s.piece(f"shadow-hint-{sd}-inset", *((2, r) if sd in ("top", "bottom") else (r, 2)), lambda x: "")
    return s.text()


def tasks():
    s = Svg()
    for state, col in (("normal", "#C9D3D8"), ("focus", K["sel"]), ("hover", "#E4EDF1"), ("attention", "#F3D9D5"), ("minimized", "#D8DFE2")):
        t = Svg(); t.x, t.n = s.x, s.n; shape(t, state, 16, col)   # every running app gets a pill (normal grey, minimized paler; 19 Dec: transparent hid them)
        s.parts += t.parts; s.x = t.x
    hints(s, "normal-", 5)   # 58 px panel + pad 5 = his pick (19 Dec): app icons and cat launcher both ~40 px (measured by connected components). 64 px panel: cat 46, apps step 40 (pad 7-9) -> 28 (pad 10-11), both rejected
    return s.text()


def button(glyph):
    """Aurorae button: a coloured dot; on hover the dot shows its symbol."""
    col = {"close": "#D0574A", "maximize": K["sel"], "restore": K["sel"], "minimize": K["lime"]}[glyph]
    sym = {"close": "M8.5,8.5 L13.5,13.5 M13.5,8.5 L8.5,13.5", "minimize": "M8,11 H14", "maximize": "M8.5,8.5 H13.5 V13.5 H8.5 Z",
           "restore": "M8.5,10 H12 V13.5 H8.5 Z M10,8.5 H13.5 V12"}[glyph]
    dot = lambda x, c, show: (f'<g transform="translate({x},0)"><rect width="22" height="22" fill="#000" fill-opacity="0"/>'
                              f'<circle cx="11" cy="11" r="7" fill="{c}"/>'
                              + (f'<path d="{sym}" stroke="{K["header"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>' if show else "") + "</g>")
    states = [("active", col, False), ("hover", col, True), ("pressed", "#FFFFFF", True), ("inactive", "#4A5656", False),
              ("hover-inactive", col, True), ("deactivated", "#3A4646", False), ("deactivated-inactive", "#3A4646", False)]
    body = "".join(f'<g id="{st}-center">{dot(i * 26, c, show)}</g>' for i, (st, c, show) in enumerate(states))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{len(states) * 26}" height="22">{body}</svg>'


def aurorae():
    d = OUT / "aurorae/Neko"; d.mkdir(parents=True, exist_ok=True); P, R = 18, 10
    s = Svg(); shape(s, "decoration", R, K["header"], 1, P, .30); shape(s, "decoration-inactive", R, K["header"], 1, P, .16)
    s.piece("decoration-maximized-center", 10, 10, lambda x: f'<rect x="{x}" width="10" height="10" fill="{K["header"]}"/>')
    (d / "decoration.svg").write_text(s.text())
    for b in ("close", "maximize", "restore", "minimize"): (d / f"{b}.svg").write_text(button(b))
    (d / "Nekorc").write_text(f"""[General]
TitleAlignment=Center
ActiveTextColor=228,237,241,255
InactiveTextColor=150,165,170,255
Animation=120
LeftButtons=M
RightButtons=IAX
Shadow=true

[Layout]
PaddingTop={P}
PaddingBottom={P}
PaddingLeft={P}
PaddingRight={P}
BorderLeft=1
BorderRight=1
BorderBottom=1
TitleEdgeTop=6
TitleEdgeBottom=6
TitleEdgeLeft=10
TitleEdgeRight=10
TitleBorderLeft=8
TitleBorderRight=8
TitleHeight=24
ButtonWidth=22
ButtonHeight=24
ButtonSpacing=4
ButtonMarginTop=1
TitleEdgeTopMaximized=6
TitleEdgeBottomMaximized=6
""")
    (d / "metadata.desktop").write_text("[Desktop Entry]\nName=Neko\nComment=Dark title bar with three coloured dots (Kuroneko)\n"
                                        "X-KDE-PluginInfo-Name=Neko\nX-KDE-PluginInfo-Author=swayam\nX-KDE-PluginInfo-Version=1.0\n"
                                        "X-KDE-PluginInfo-License=GPL\n")


def plasma_style():
    d = OUT / "desktoptheme/neko"
    if d.exists(): shutil.rmtree(d)
    files = {"widgets/panel-background.svg": frame(29, K["bg"], .92, 8, 16, .22),
             "dialogs/background.svg": frame(22, K["bg"], .97, 12, 24, .22), "widgets/tasks.svg": tasks()}
    for sub in ("", "translucent/", "opaque/"):   # same files for every mode, so Breeze's variants never win
        for name, text in files.items():
            f = d / sub / name; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text)
    (d / "metadata.json").write_text('{"KPlugin": {"Id": "neko", "Name": "Neko", "Description": "Cloud-white pill taskbar '
                                     '(Kuroneko)", "Authors": [{"Name": "swayam"}], "License": "GPL", "Version": "1.0"},'
                                     ' "X-Plasma-API-Minimum-Version": "6.0"}\n')


if __name__ == "__main__":
    aurorae(); plasma_style()
    (OUT / "neko-cat.svg").write_text(cat(4, K["header"]).replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    print("built", *sorted(p.relative_to(OUT) for p in OUT.rglob("*") if p.is_file()), sep="\n  ")
