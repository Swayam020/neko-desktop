"""Pixel login + lock background (he picked 1 Pixel, 19 Dec) as a Plasma wallpaper plugin `org.neko.pixelsky`.
python3 build.py -> out/org.neko.pixelsky/ (+ out/face.png avatar). Drawn on a 640x360 "dot" grid (16:9): 1 dot = 3 px on the
laptop, 4 px on the Dell, so pixels stay integer and crisp. Config `mode`: login = cat sitting at the end of the paw trail,
lock = cat napping, Zzz rising. Clouds drift (QML). Same scene as mock/pixel-*.png, which came from scene.py."""
import json, math, random, shutil, subprocess, sys
from pathlib import Path
from PIL import Image

H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from scene import CLOUD, CLOUDS, FUR, SHADE, SKY, SLEEP, ZED, pixel_avatar, cat_grid, grid, PAW   # noqa: E402

ID = "org.neko.pixelsky"; OUT = H / "out" / ID; W, HT = 640, 360
rgba = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (255,)


def stamp(img, g, x, y, cell, col):
    for r, row in enumerate(g):
        for c, on in enumerate(row):
            if on:
                img.paste(rgba(col) if isinstance(col, str) else col(r, len(g)), (x + c * cell, y + r * cell, x + (c + 1) * cell, y + (r + 1) * cell))


def ground(mode):
    """Cloud bank along the bottom (3-dot cells, starts right of the session label) + cat + paw trail."""
    img = Image.new("RGBA", (W, HT)); cell = 3; cols = W // cell + 1; h = [0] * cols; random.seed(3); x = 62
    while x < cols:
        r = random.randint(5, 11)
        for c in range(max(56, x - r), min(cols, x + r + 1)): h[c] = max(h[c], 8 + int(math.sqrt(max(0, r * r - (c - x) ** 2))))
        x += r + random.randint(2, 6)
    for c in range(cols):
        img.paste(rgba(CLOUD), (c * cell, HT - h[c] * cell, (c + 1) * cell, HT))
    top = lambda xd: HT - h[min(cols - 1, xd // cell)] * cell
    if mode == "login":
        cg = cat_grid(); cx = 510; stamp(img, cg, cx, top(cx + 27) - len(cg) * 2 + 3, 2, FUR)
        for i in range(6):
            px = 333 + i * 27; stamp(img, grid(PAW), px, top(px + 7) + 7 + (4 if i % 2 else 0), 1, SHADE)
        return img, None
    sg = grid("|".join(SLEEP)); cx = 487; low = max(top(x) for x in range(cx, cx + len(sg[0]) * 3))
    y = low - len(sg) * 3 + 3   # sink into the lowest bank column under the body, so no gap shows
    stamp(img, sg, cx, y, 3, FUR); img.paste(rgba("#5A6B6B"), (cx + 6, y + 12, cx + 12, y + 15))   # closed eye
    return img, (cx + 14, y - 22)   # Zzz start just above the head


def sprites(img_dir):
    for i, g in enumerate(CLOUDS):
        rows = grid(g); im = Image.new("RGBA", (len(rows[0]), len(rows)))
        stamp(im, rows, 0, 0, 1, lambda r, n: rgba(SHADE if r == n - 1 else CLOUD)); im.save(img_dir / f"cloud{i}.png")
    z = grid("|".join(ZED)); im = Image.new("RGBA", (len(z[0]), len(z))); stamp(im, z, 0, 0, 1, CLOUD); im.save(img_dir / "zed.png")


def avatar():
    """Pixel-cat face for the login screen avatar (scene.pixel_avatar, rendered by Chrome at 512 px)."""
    page = H / "out" / "face.html"
    page.write_text(f'<!doctype html><style>html,body{{margin:0;background:transparent}}</style>{pixel_avatar(512)}')
    subprocess.run(["/usr/bin/google-chrome", "--headless=new", "--hide-scrollbars", "--window-size=512,512",
                    "--default-background-color=00000000", f"--screenshot={H / 'out' / 'face.png'}", page.as_uri()],
                   check=True, capture_output=True)


def build():
    shutil.rmtree(OUT, ignore_errors=True); img = OUT / "contents" / "images"; img.mkdir(parents=True)
    (OUT / "contents" / "ui").mkdir(); (OUT / "contents" / "config").mkdir()
    sprites(img); zed = {}
    for m in ("login", "lock"):
        g, z = ground(m); g.save(img / f"ground-{m}.png"); zed[m] = z or (0, 0)
    qml = (H / "plugin" / "main.qml").read_text().replace("@SKY@", SKY).replace("@ZX@", str(zed["lock"][0])).replace("@ZY@", str(zed["lock"][1]))
    (OUT / "contents" / "ui" / "main.qml").write_text(qml)
    shutil.copy(H / "plugin" / "config.qml", OUT / "contents" / "ui" / "config.qml")
    shutil.copy(H / "plugin" / "main.xml", OUT / "contents" / "config" / "main.xml")
    (OUT / "metadata.json").write_text(json.dumps({"KPackageStructure": "Plasma/Wallpaper", "KPlugin": {
        "Id": ID, "Name": "Neko Pixel Sky", "Description": "Pixel sky, drifting clouds and the cat (login: sitting, lock: napping)",
        "Icon": "preferences-desktop-wallpaper", "License": "MIT", "Authors": [{"Name": "swayam"}]},
        "X-KDE-ParentApp": "org.kde.plasmashell"}, indent=2) + "\n")
    avatar(); print(OUT)


if __name__ == "__main__":
    build()
