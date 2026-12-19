"""Build the Pixel startup (he picked it 19 Dec) into out/:
  out/plymouth/neko-pixel  boot splash, Plymouth *script* plugin (two-step has no progress-driven frames here):
                           sky field, pixel cat from behind + KURONEKO, 10 paw prints that light up with boot progress
  out/ksplash/org.neko.pixel  Plasma splash after login: cloud field, the cat turns round, OKAERI, paw trail fills
Every image is drawn from the pixel grids at a whole-number scale (no smoothing): Plymouth gets two sets
(-1 for screens under 1300 px tall, -2 above), the Plasma splash gets 1 px art scaled in QML with smooth: false.
python3 build.py, then apply-startup.sh (ksplash as him; plymouth with sudo)."""
import json, shutil, sys
from pathlib import Path
from PIL import Image

H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / "desktop"), str(H.parent / "pointer")]
from looks import FONT, FUR, CLOUD, SKY, EYE   # noqa: E402
from parts import cat_grid                     # noqa: E402
from pixel import PAW, grid                    # noqa: E402

OUT = H / "out"; PLY = OUT / "plymouth/neko-pixel"; KSP = OUT / "ksplash/org.neko.pixel"
SCALES = {1: dict(cat=14, text=10, paw=8, step=130), 2: dict(cat=18, text=13, paw=11, step=172)}


def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, t): return "#" + "".join(f"{round(x * t + y * (1 - t)):02X}" for x, y in zip(rgb(a), rgb(b)))


def text_grid(s):
    rows = [[] for _ in range(7)]
    for ch in s:
        for r, line in enumerate(FONT[ch].split("|")): rows[r] += [c == "#" for c in line] + [False]
    return [r[:-1] for r in rows]


def cat_front():
    """The logo cat turned round: same silhouette with two eye pixels pairs (as parts.cat(eyes=...))."""
    g = [list(r) for r in cat_grid()]; w = max(map(len, g)); g = [r + [False] * (w - len(r)) for r in g]
    return g, [(4, 4), (5, 4), (9, 4), (10, 4)]


def draw(g, s, col, eyes=(), eye_col=EYE):
    w = max(map(len, g)); im = Image.new("RGBA", (w * s, len(g) * s), (0, 0, 0, 0))
    for r, row in enumerate(g):
        for c, on in enumerate(row):
            if on: im.paste(col, (c * s, r * s, (c + 1) * s, (r + 1) * s))
    for c, r in eyes: im.paste(eye_col, (c * s, r * s, (c + 1) * s, (r + 1) * s))
    return im


def stack(a, b, gap):
    im = Image.new("RGBA", (max(a.width, b.width), a.height + gap + b.height), (0, 0, 0, 0))
    im.alpha_composite(a, ((im.width - a.width) // 2, 0)); im.alpha_composite(b, ((im.width - b.width) // 2, a.height + gap))
    return im


def plymouth():
    if PLY.exists(): shutil.rmtree(PLY)
    PLY.mkdir(parents=True); off = mix(CLOUD, SKY, .25)
    for k, s in SCALES.items():
        g = [list(r) for r in cat_grid()]
        stack(draw(g, s["cat"], FUR), draw(text_grid("KURONEKO"), s["text"], CLOUD), s["cat"] * 3).save(PLY / f"logo-{k}.png")
        draw(grid(PAW), s["paw"], CLOUD).save(PLY / f"paw-on-{k}.png"); draw(grid(PAW), s["paw"], off).save(PLY / f"paw-off-{k}.png")
    (PLY / "neko-pixel.plymouth").write_text(
        "[Plymouth Theme]\nName=Neko Pixel\nDescription=Kuroneko pixel cat, paw prints walk with boot progress\n"
        "ModuleName=script\n\n[script]\nImageDir=/usr/share/plymouth/themes/neko-pixel\n"
        "ScriptFile=/usr/share/plymouth/themes/neko-pixel/neko-pixel.script\n")
    script = (H / "neko-pixel.script").read_text()
    for k, s in SCALES.items(): script = script.replace(f"@STEP{k}@", str(s["step"])).replace(f"@DROP{k}@", str(s["paw"] * 9))
    sky = rgb(SKY); script = script.replace("@SKY@", ", ".join(f"{v / 255:.3f}" for v in sky))
    (PLY / "neko-pixel.script").write_text(script)
    print(f"built {PLY}")


def ksplash():
    if KSP.exists(): shutil.rmtree(KSP)
    img = KSP / "contents/splash/images"; img.mkdir(parents=True)
    g, eyes = cat_front()
    draw(g, 1, FUR).save(img / "cat-back.png"); draw(g, 1, FUR, eyes).save(img / "cat-front.png")
    draw(text_grid("OKAERI"), 1, FUR).save(img / "okaeri.png"); draw(grid(PAW), 1, FUR).save(img / "paw.png")
    meta = {"KPackageStructure": "Plasma/LookAndFeel", "KPlugin": {
        "Id": "org.neko.pixel", "Name": "Neko Pixel", "Description": "Kuroneko pixel splash (splash screen only)",
        "Authors": [{"Name": "Swayam"}], "License": "GPL-2.0+", "Version": "1.0"}, "X-Plasma-APIVersion": "2"}
    (KSP / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    shutil.copy(H / "Splash.qml", KSP / "contents/splash/Splash.qml")
    print(f"built {KSP}")


if __name__ == "__main__":
    plymouth(); ksplash()
