"""Three directions for Swayam's wallpaper theme. Every colour is a sampled wallpaper colour, or one
lightened/darkened from it for contrast. Wallpaper samples (refs/wall-4.png, k-means + regions):
  sky   #31A4E8 #4DB5EE #6EC7F4 #309CDC #2D7690     cloud #E4EDF1 #D9E6E9 #AFD6E8
  leaf  #1E371E #2F5129 #396649 #57915B #749248 #9EB060   shade #335254 #394D53 #4C5B5C #BBCEC1
  path  #DFD3AC (sunlit stone)   cat #202828 (fur)   cat eyes yellow-green
Run `python3 palettes.py` to check WCAG contrast of every text colour against its background."""

DIRECTIONS = {
    "aozora": dict(
        name="Aozora", kanji="青空", tagline="Blue sky",
        idea="The window is the sky: cloud-white surfaces, sky-blue accent, the cat's black for text.",
        font="Maple Mono",
        bg="#F5F9FC", window="#EAF2F8", alt="#EEF5FA", header="#D3E8F6", header_fg="#202828",
        fg="#202828", muted="#5B6F7C", accent="#1B75B7", select_bg="#C4E1F5", line="#E6F1F9",
        syn=dict(keyword="#1A68A6", string="#3A7530", number="#9A5C0C", comment="#596E7B",
                 type="#146B6A", function="#2B5378", annotation="#8A5810", field="#3D6650", constant="#9A5C0C"),
        bold=("keyword",), italic=("comment",),
    ),
    "komorebi": dict(
        name="Komorebi", kanji="木漏れ日", tagline="Sunlight through leaves",
        idea="Reading under the tree: warm paper from the sunlit path, leaf greens, sky-blue strings.",
        font="M PLUS 1 Code",
        bg="#F7F2E4", window="#EEE7D3", alt="#F2ECDB", header="#E2E7C9", header_fg="#2A2A22",
        fg="#2A2A22", muted="#6A6655", accent="#47762F", select_bg="#D8E5B3", line="#F0E9D3",
        syn=dict(keyword="#2D5B22", string="#1A6BA2", number="#8A5612", comment="#656A58",
                 type="#255F60", function="#55661B", annotation="#94591A", field="#3B5862", constant="#8A5612"),
        bold=("keyword",), italic=("comment", "annotation"),
    ),
    "kuroneko": dict(
        name="Kuroneko", kanji="黒猫", tagline="Black cat",
        idea="The cat against the sky: ink-black titlebars and sidebars, bright cloud-white pages, eye-green accent.",
        font="JetBrains Mono", family="JetBrainsMono Nerd Font Mono",  # the name it is installed under
        bg="#F8FAFB", window="#EFF3F4", alt="#F2F5F6", header="#202828", header_fg="#E4EDF1",
        fg="#1B2222", muted="#5D6A6C", accent="#1670B5", select_bg="#CBE4F6", line="#EEF3F5",
        dark_accent="#B9D35A",  # cat-eye green on the black chrome
        cursor="#202828",  # Konsole block cursor in the cat's black (his ask 19 Dec: not blue, then black over green)
        syn=dict(keyword="#202828", string="#2C742C", number="#1267AA", comment="#646F70",
                 type="#1B6062", function="#2D5A7A", annotation="#7A6500", field="#3F5560", constant="#1267AA"),
        bold=("keyword", "function"), italic=("comment",),
    ),
    # IDE-only redesign (his pick 19 Dec, ide/ide_looks.py P['nekodo']): only the top bar dark, light sidebars,
    # paw breakpoints + pixel cat (jetbrains.py extras), M PLUS 1 Code. Applied with `apply.sh ide nekodo`.
    "nekodo": dict(
        name="Nekodo", kanji="猫堂", tagline="The cat's study",
        idea="Only the top bar keeps the cat's fur; calm light panels; the cat lives in the details.",
        font="M PLUS 1 Code",
        bg="#FCFCFA", window="#F1F3EF", alt="#F5F7F2", header="#202828", header_fg="#E4EDF1",
        fg="#1B2222", muted="#5D6A6C", accent="#3F6B1C", select_bg="#DCE9C0", line="#F1F5E6",
        dark_accent="#B9D35A", side="#F1F3EF", exec="#E6F0CC",
        syn=dict(keyword="#202828", string="#4A6A10", number="#A14A12", comment="#6A665A",
                 type="#1B6062", function="#2F5E86", annotation="#86591A", field="#3F5560", constant="#A14A12"),
        bold=("keyword", "function"), italic=("comment",),
    ),
}


def lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


if __name__ == "__main__":
    bad = 0
    for k, d in DIRECTIONS.items():
        checks = [("fg", d["fg"], d["bg"], 7), ("muted", d["muted"], d["window"], 4.5),
                  ("header_fg", d["header_fg"], d["header"], 7), ("accent", d["accent"], d["bg"], 4.5),
                  ("fg on select", d["fg"], d["select_bg"], 7)]
        checks += [(s, c, d["bg"], 4.5) for s, c in d["syn"].items()]
        checks += [(s + " on line", c, d["line"], 4.5) for s, c in d["syn"].items()]
        for label, c, bgc, need in checks:
            r = contrast(c, bgc)
            if r < need:
                bad += 1
            print(f"{k:9} {label:22} {c} on {bgc}  {r:5.2f}  {'OK' if r >= need else 'LOW (need %.1f)' % need}")
    raise SystemExit(1 if bad else 0)
