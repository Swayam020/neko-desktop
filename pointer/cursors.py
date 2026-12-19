"""Pointer directions for the Kuroneko desktop. Every cursor is drawn on a 32 px canvas (Breeze's: nominal size 24).
  kuro  rounded fur-black arrow, cloud edge; link/grab are cat paws; busy = cat head with a spinning sky arc
  sora  cloud-white line arrow, charcoal edge; sky badges; busy = sky arc on a pale ring
  pixel 8-bit arrow and paws in fur black; busy = the pixel cat from the menu button (pixel.py)
draw(direction) -> {role: svg or [frames]}. Colours are sampled wallpaper colours (../palettes.py)."""
import math

FUR, CLOUD, SKY, SEL, BG, RED = "#202828", "#E4EDF1", "#309CDC", "#CBE4F6", "#F8FAFB", "#B23A2E"
ROLES = ["default", "pointer", "text", "progress", "wait", "openhand", "closedhand", "move", "not-allowed",
         "crosshair", "size_hor", "size_fdiag"]
HOTSPOT = dict(default=(5, 3), pointer=(5, 3), progress=(5, 3), text=(16, 16), wait=(16, 16), openhand=(16, 16),
               closedhand=(16, 16), move=(16, 16), crosshair=(16, 16), size_hor=(16, 16), size_fdiag=(16, 16))
HOTSPOT["not-allowed"] = (16, 16)
FRAMES = 8   # busy animation: the arc turns 45 degrees per frame

ARROW = "M5,3 L5,24.5 L10,19.8 L13.4,27.2 L17,25.6 L13.6,18.3 L20.4,18.3 Z"
MOVE = ("M14.6,8 H17.4 V14.6 H24 V12 L28.5,16 L24,20 V17.4 H17.4 V24 H20 L16,28.5 L12,24 H14.6 V17.4 H8 V20 L3.5,16 "
        "L8,12 V14.6 H14.6 V8 H12 L16,3.5 L20,8 H17.4 Z")
DOUBLE = "M3.5,16 L9.5,10 L9.5,14 L22.5,14 L22.5,10 L28.5,16 L22.5,22 L22.5,18 L9.5,18 L9.5,22 Z"


def svg(body):
    shadow = ('<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation=".9"/></filter>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">{shadow}{body}</svg>'


def solid(shapes, fill, line, w):
    """Shapes (no paint attributes) drawn as one sticker: soft shadow, outline of width w/2 around the union, fill."""
    return (f'<g transform="translate(.5,1)" opacity=".28" filter="url(#sh)" fill="#000" stroke="#000" stroke-width="{w}" '
            f'stroke-linejoin="round">{shapes}</g>'
            f'<g fill="{line}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'
            f'<g fill="{fill}" stroke="{fill}" stroke-width=".6" stroke-linejoin="round">{shapes}</g>')


def lines(d, fill, line, w, w_out):
    """Stroke-only glyph (I-beam, crosshair): a wide stroke in the edge colour under a narrow one in the fill."""
    p = lambda c, sw: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g opacity=".28" filter="url(#sh)" transform="translate(.5,1)">{p("#000", w_out)}</g>{p(line, w_out)}{p(fill, w)}'


def arc(cx, cy, r, start, sweep):
    a0, a1 = math.radians(start), math.radians(start + sweep)
    x0, y0, x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
    return f"M{x0:.2f},{y0:.2f} A{r},{r} 0 {int(sweep > 180)} 1 {x1:.2f},{y1:.2f}"


def ring(cx, cy, r, track, arc_col, line, w, frame, ears=False):
    """Busy ring: a track circle with a turning 100-degree arc; with ears it becomes a cat head (kuro)."""
    ear = (f'<path d="M{cx - r * .95:.1f},{cy - r * .2:.1f} L{cx - r * .9:.1f},{cy - r * 1.45:.1f} L{cx - r * .15:.1f},{cy - r * .9:.1f} Z'
           f' M{cx + r * .95:.1f},{cy - r * .2:.1f} L{cx + r * .9:.1f},{cy - r * 1.45:.1f} L{cx + r * .15:.1f},{cy - r * .9:.1f} Z"/>'
           if ears else "")
    out = solid(f'<circle cx="{cx}" cy="{cy}" r="{r + w / 2}"/>{ear}', track, line, 2.4)
    hole = f'<circle cx="{cx}" cy="{cy}" r="{r - w / 2}" fill="{CLOUD if ears else BG}"/>'   # kuro: the cat's face
    a = arc(cx, cy, r, -90 + frame * 45, 100)
    return out + hole + f'<path d="{a}" fill="none" stroke="{arc_col}" stroke-width="{w * .62:.2f}" stroke-linecap="round"/>'


def paw(cx, cy, s, closed=False):
    """Cat paw print around (cx, cy), s = scale: main pad + four toes (toes tucked in when closed)."""
    t = .8 if closed else 1
    toes = [(-6.2, -4.2), (-2.3, -8.2), (2.3, -8.2), (6.2, -4.2)]
    toe = "".join(f'<ellipse cx="{cx + x * s * t:.2f}" cy="{cy + y * s * t + (1.2 * s if closed else 0):.2f}" '
                  f'rx="{(1.6 if closed else 2.1) * s:.2f}" ry="{(1.9 if closed else 2.6) * s:.2f}"/>' for x, y in toes)
    pad = (f'<path d="M{cx - 5.6 * s:.2f},{cy + 3 * s:.2f} C{cx - 5.6 * s:.2f},{cy - 2.6 * s:.2f} {cx + 5.6 * s:.2f},{cy - 2.6 * s:.2f} '
           f'{cx + 5.6 * s:.2f},{cy + 3 * s:.2f} C{cx + 5.6 * s:.2f},{cy + 6.4 * s:.2f} {cx - 5.6 * s:.2f},{cy + 6.4 * s:.2f} Z"/>')
    return pad + toe


def hand(closed=False):
    """Mitten hand for sora: palm, four finger capsules (folded to knuckles when closed), thumb."""
    fl = [(9.6, 6), (13.2, 4.6), (16.8, 5), (20.4, 7)]
    fing = "".join(f'<rect x="{x}" y="{12 if closed else y}" width="3.2" height="{6 if closed else 13}" rx="1.6"/>' for x, y in fl)
    return (fing + '<rect x="9.6" y="13" width="14" height="12.5" rx="4.5"/>'
            '<rect x="4.6" y="13.5" width="3.4" height="8.5" rx="1.7" transform="rotate(-35 6.3 17.7)"/>')


def badge(cx, cy, r, fill, line, glyph):
    return f'<circle cx="{cx}" cy="{cy}" r="{r + 1}" fill="{line}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>{glyph}'


def vector(d):
    """kuro / sora: same shapes, different paint. Returns {role: svg or [frame svgs]}."""
    k = d == "kuro"
    fill, line, w = (FUR, CLOUD, 2.8) if k else (BG, FUR, 2.0)
    arrow = solid(f'<path d="{ARROW}"/>', fill, line, w)
    if k:
        link = badge(24, 25, 6, SKY, CLOUD, f'<g fill="{CLOUD}">{paw(24, 25.8, .42)}</g>')
        grab, grabbing = (solid(paw(16, 17, 1.12, c), FUR, CLOUD, w) for c in (False, True))
    else:
        chain = (f'<g fill="none" stroke="{BG}" stroke-width="1.3" transform="rotate(-45 24 25)">'
                 f'<rect x="19.6" y="23.3" width="5.4" height="3.4" rx="1.7"/><rect x="23" y="23.3" width="5.4" height="3.4" rx="1.7"/></g>')
        link = badge(24, 25, 6, SKY, BG, chain)
        grab, grabbing = (solid(hand(c), BG, FUR, w) for c in (False, True))
    busy = lambda f: ring(16, 17 if k else 16, 7.5, FUR if k else SEL, SKY if k else SKY, line, 3.4, f, ears=k)
    small = lambda f: ring(24, 25, 4.2, FUR if k else SEL, SKY, line, 2.6, f, ears=k)
    out = {
        "default": svg(arrow), "pointer": svg(arrow + link),
        "text": svg(lines("M12,5 Q16,5 16,8 Q16,5 20,5 M16,8 V24 M12,27 Q16,27 16,24 Q16,27 20,27", fill, line, 2, 4.4)),
        "progress": [svg(arrow + small(f)) for f in range(FRAMES)], "wait": [svg(busy(f)) for f in range(FRAMES)],
        "openhand": svg(grab), "closedhand": svg(grabbing),
        "move": svg(solid(f'<path d="{MOVE}"/>', fill, line, w)),
        "not-allowed": svg(lines("M16,7 A9,9 0 1 1 15.99,7 Z M9.6,9.6 L22.4,22.4", RED, CLOUD if k else BG, 2.6, 5)),
        "crosshair": svg(lines("M16,4 V12.5 M16,19.5 V28 M4,16 H12.5 M19.5,16 H28", fill, line, 1.8, 4.2)),
        "size_hor": svg(solid(f'<path d="{DOUBLE}"/>', fill, line, w)),
        "size_fdiag": svg(solid(f'<path d="{DOUBLE}" transform="rotate(45 16 16)"/>', fill, line, w)),
    }
    return out


def draw(d):
    if d == "pixel":
        from pixel import draw_pixel
        return draw_pixel()
    return vector(d)
