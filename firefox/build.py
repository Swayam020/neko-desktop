"""Neko for Firefox (his ask 19 Dec: same as the Chrome Neko theme). python3 build.py -> out/chrome/
(userChrome.css = the window, userContent.css = the new tab page, ntp.jpg = wallpaper still). Colours come from the
Chrome theme (chrome/looks.py P['neko']) so the two browsers match. Firefox needs the pref
toolkit.legacyUserProfileCustomizations.stylesheets = true (apply-firefox.sh writes it to user.js).
Why CSS and not a theme add-on: release Firefox only keeps signed add-ons; userChrome needs no signing."""
import subprocess
from pathlib import Path

H = Path(__file__).resolve().parent; OUT = H / "out" / "chrome"
N = dict(frame="#202828", frame_inactive="#2B3535", tab_text="#1B2222", tab_bg_text="#C9D6DA", toolbar="#F8FAFB",
         icon="#3F5560", omni="#EAF0F2", omni_dim="#5D6A6C", sel="#CBE4F6", lime="#B9D35A")

CHROME = f"""/* Neko (Kuroneko) for Firefox: built by custom-theme/firefox/build.py, do not edit here. */
:root {{
  --toolbar-bgcolor: {N['toolbar']} !important; --toolbar-color: {N['tab_text']} !important;
  --toolbar-field-background-color: {N['omni']} !important; --toolbar-field-color: {N['tab_text']} !important;
  --toolbar-field-focus-background-color: #FFFFFF !important; --toolbarbutton-icon-fill: {N['icon']} !important;
  --tab-selected-bgcolor: {N['toolbar']} !important; --tab-selected-textcolor: {N['tab_text']} !important;
  --focus-outline-color: #1670B5 !important; --urlbar-box-bgcolor: {N['omni']} !important;
}}
/* the tab strip (and the title bar Firefox draws itself) is the cat's fur */
#navigator-toolbox {{ background-color: {N['frame']} !important; border-bottom-color: #DCE4E7 !important; }}
#navigator-toolbox:-moz-window-inactive {{ background-color: {N['frame_inactive']} !important; }}
#TabsToolbar, #titlebar {{ color: {N['tab_bg_text']} !important; --toolbarbutton-icon-fill: {N['tab_bg_text']} !important; }}
#TabsToolbar toolbarbutton {{ fill: {N['tab_bg_text']} !important; color: {N['tab_bg_text']} !important; }}
.tabbrowser-tab:not([selected]):hover .tab-background {{ background-color: #3A4646 !important; }}
.tabbrowser-tab[selected] .tab-background {{ background: {N['toolbar']} !important; box-shadow: none !important; }}
.tabbrowser-tab .tab-label, .tabbrowser-tab .tab-close-button {{ color: {N['tab_bg_text']} !important; fill: {N['tab_bg_text']} !important; }}
.tabbrowser-tab[selected] .tab-label {{ color: {N['tab_text']} !important; }}
.tabbrowser-tab[selected] .tab-close-button {{ fill: {N['icon']} !important; }}
.titlebar-buttonbox {{ color: {N['tab_bg_text']} !important; }}
/* toolbars under the tabs stay cloud-white, like Chrome's Neko */
#nav-bar, #PersonalToolbar {{ background-color: {N['toolbar']} !important; color: {N['tab_text']} !important; }}
#nav-bar toolbarbutton {{ fill: {N['icon']} !important; }}
#urlbar-background {{ background-color: {N['omni']} !important; border-color: transparent !important; }}
#urlbar[focused] #urlbar-background {{ background-color: #FFFFFF !important; border-color: #1670B5 !important; }}
.urlbarView-row[selected] {{ background-color: {N['sel']} !important; color: {N['tab_text']} !important; }}
"""

CONTENT = f"""/* Neko new tab: the wallpaper still (the cat on the path), labels readable on the sky. */
@-moz-document url("about:newtab"), url("about:home"), url("about:privatebrowsing") {{
  body {{ background: #5A9CC8 url("ntp.jpg") center bottom / cover no-repeat fixed !important; }}
  .top-site-outer .title, .top-site-outer .title span, .logo-and-wordmark .wordmark,
  .section-title, .section-title span, .weather .city-name, .weather-info-display {{
    color: #FFFFFF !important; text-shadow: 0 1px 3px #10202ACC, 0 0 10px #10202A88 !important; }}
  .logo-and-wordmark .wordmark {{ fill: #FFFFFF !important; }}
  .top-site-outer .tile {{ background-color: #F8FAFBEE !important; box-shadow: 0 2px 8px #10202A40 !important; }}
  .search-handoff-button, .search-wrapper input {{ background-color: #F8FAFB !important; color: {N['tab_text']} !important;
    box-shadow: 0 2px 10px #10202A40 !important; }}
}}
"""


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "userChrome.css").write_text(CHROME); (OUT / "userContent.css").write_text(CONTENT)
    wall = H.parent / "chrome" / "assets" / "wall-1440.png"   # video frame at 1 s, made by chrome/build.py
    subprocess.run(["magick", str(wall), "-quality", "88", str(OUT / "ntp.jpg")], check=True)
    print(OUT)


if __name__ == "__main__":
    build()
