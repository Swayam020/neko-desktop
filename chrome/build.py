"""Neko Chrome theme (he picked 1 Neko, 19 Dec): python3 build.py -> out/neko/ (manifest.json + images/ntp.png).
Load once at chrome://extensions (Developer mode -> Load unpacked -> out/neko). Undo: Settings -> Appearance -> Reset to default.
Chrome draws the new-tab image unscaled, anchored bottom-centre, so it is the video's own 2560x1440 frame: on the laptop
(1920 wide, 962 tall new tab) the sides and top are cropped; on the Dell it fills. The shade sits where Google's search box
and shortcuts land on both screens (image y ~600-980)."""
import json, subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from looks import CHROME, P   # noqa: E402

VIDEO = Path.home() / "Videos/Wallpapers/black-cat-blue-sky-1440p30.webm"
OUT = H / "out" / "neko"
SCRIM = "radial-gradient(ellipse 820px 420px at 1280px 790px,#10202a78,#10202a38 55%,transparent)"


def rgb(h): return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def ntp_image():
    img = OUT / "images"; img.mkdir(parents=True, exist_ok=True); still = H / "assets" / "wall-1440.png"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(VIDEO), "-frames:v", "1", str(still)], check=True)
    page = H / "assets" / "ntp.html"
    page.write_text(f'<!doctype html><style>html,body{{margin:0;width:2560px;height:1440px;overflow:hidden}}</style>'
                    f'<div style="width:2560px;height:1440px;background:{SCRIM},url({still.as_uri()})"></div>')
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=2560,1440", "--force-device-scale-factor=1",
                    f"--screenshot={img / 'ntp.png'}", page.as_uri()], check=True, capture_output=True)


def manifest():
    p = P["neko"]
    colors = dict(frame=p["frame"], frame_inactive="#2B3535", frame_incognito="#151B1B", frame_incognito_inactive="#202626",
                  toolbar=p["toolbar"], toolbar_text=p["tab_text"], toolbar_button_icon=p["icon"], tab_text=p["tab_text"],
                  tab_background_text=p["tab_bg_text"], tab_background_text_inactive="#A9B8BC",
                  tab_background_text_incognito=p["tab_bg_text"], bookmark_text=p["bookmark"],
                  omnibox_background=p["omni"], omnibox_text=p["omni_text"],
                  # deeper sky: white new-tab text needs 4.5:1 where the page shows past the image (was #5A9CC8, 2.99:1)
                  ntp_background="#3A78A3", ntp_text="#FFFFFF", ntp_link="#FFFFFF")
    m = {"manifest_version": 3, "name": "Neko", "version": "1.0",
         "description": "Kuroneko desktop: ink-black tab strip like the Neko title bars, the wallpaper's cat on every new tab.",
         "theme": {"images": {"theme_ntp_background": "images/ntp.png"},
                   "colors": {k: rgb(v) for k, v in colors.items()},
                   "properties": {"ntp_background_alignment": "bottom", "ntp_background_repeat": "no-repeat",
                                  "ntp_logo_alternate": 1}}}
    (OUT / "manifest.json").write_text(json.dumps(m, indent=2) + "\n")


if __name__ == "__main__":
    ntp_image(); manifest(); print(OUT)
