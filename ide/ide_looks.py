"""Three light IDE directions (his ask 19 Dec: whole look, stay light). `python3 ide_looks.py check` = WCAG checks,
`shoot` = mock PNGs in mock/, `pdf` = previews/ide-looks.pdf. Module names start with ide_ so nothing on sys.path
from desktop/ or pointer/ shadows them (see STATE gotcha)."""
import subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent)]
from palettes import contrast   # noqa: E402

c = lambda col, *x: ";".join([f"color:{col}", *x])
B, I = "font-weight:650", "font-style:italic"
FONTS = {"IBM Plex Mono": H / "fonts/IBMPlexMono-Regular.ttf", "Maple Mono": H / "fonts/MapleMono-Regular.ttf",
         "M PLUS 1 Code": H / "fonts/MPLUS1Code[wght].ttf"}

P = {
    "washi": dict(
        name="Washi", kanji="和紙", tagline="Paper and ink",
        idea="A printed page, not a dashboard: one warm paper from title bar to status bar, hairlines instead of "
             "boxes, and only four things coloured. Keywords stay ink; comments get a highlighter marker, "
             "the way you mark a book. Errors are a red hanko stamp.",
        font="IBM Plex Mono", size=14, lh=22, gap=0, radius=0,
        canvas="#F5F0E1", top="#F5F0E1", top_fg="#26231D", top_muted="#6B6453", side="#F5F0E1", side_fg="#26231D",
        muted="#6B6453", editor="#FAF6EA", fg="#26231D", gutter="#8E8670", cur="#F0E8CF", select="#D6E3EC",
        accent="#1D5E8F", hair="#DDD3B8", tab_ul="#26231D", err="#B3261E", warn="#8A6500", bp="#B3261E",
        exec="#E4ECD2", marker="#F2E3A2",
        syn=dict(kw=c("#26231D"), type=c("#26231D"), fn=c("#1D5E8F", B), call=c("#26231D"), str=c("#3B6A28"),
                 num=c("#8A4B0C"), const=c("#8A4B0C"), com=c("#574409", "background:#F2E3A2"),
                 doc=c("#574409", "background:#F2E3A2"), ann=c("#6B6453")),
        refs="r14 r16 r17 r19 r21",
        memorable="Comments as highlighter marks; the hanko stamp on errors",
        build="Editor scheme (.icls) + theme.json colours; error stripe icon override (theme.json icons) for the hanko",
    ),
    "sora": dict(
        name="Sora", kanji="空", tagline="Islands in the sky",
        idea="JetBrains' Islands layout with the wallpaper's sky as the canvas: every panel is a cloud-white island "
             "with round corners, and the sky shows in the gaps between them. Full colour syntax from the sky, the "
             "leaves and the sunlit path; Maple Mono's round letters match the clouds.",
        font="Maple Mono", size=14, lh=22, gap=7, radius=11,
        canvas="#CFE5F4", top="#CFE5F4", top_fg="#14303F", top_muted="#3F5B6D", side="#FBFDFE", side_fg="#202828",
        muted="#55697A", editor="#FBFDFE", fg="#202828", gutter="#7C93A2", cur="#EDF5FB", select="#C9E2F5",
        accent="#1B75B7", hair="#E3EDF3", tab_ul="#1B75B7", err="#C0392B", warn="#8F6200", bp="#D2463A",
        exec="#E3F1FB",
        syn=dict(kw=c("#1A68A6", B), type=c("#146B6A"), fn=c("#2B5378", B), call=c("#2B5378"), str=c("#3A7530"),
                 num=c("#9A5C0C"), const=c("#9A5C0C"), com=c("#5B6F7C", I), doc=c("#5B6F7C", I), ann=c("#8A5810")),
        refs="r07 r08 r09 r27",
        memorable="Sky-blue gaps between floating cloud panels",
        build="IntelliJ Islands UI (2025.3+) with theme.json parent Islands Light, canvas/island colours overridden",
    ),
    "nekodo": dict(
        name="Neko-dō", kanji="猫堂", tagline="The cat's study",
        idea="Only the top bar keeps the black cat's fur, with cat-eye lime for Run and the active state. Below it "
             "everything is light and calm, and the cat lives in the details: breakpoints are pixel paws, the paused "
             "line gets a lime eye marker, and a pixel cat sits in the corner of the project panel.",
        font="M PLUS 1 Code", size=14, lh=22, gap=0, radius=0,
        canvas="#F1F3EF", top="#202828", top_fg="#E4EDF1", top_muted="#A9B8BC", side="#F1F3EF", side_fg="#1B2222",
        muted="#5D6A6C", editor="#FCFCFA", fg="#1B2222", gutter="#838D8D", cur="#F1F5E6", select="#DCE9C0",
        accent="#3F6B1C", hair="#DFE4DC", tab_ul="#202828", err="#B23A2E", warn="#86600A", bp="#B23A2E",
        exec="#E6F0CC", lime="#B9D35A",
        syn=dict(kw=c("#202828", B), type=c("#1B6062"), fn=c("#2F5E86", B), call=c("#2F5E86"), str=c("#4A6A10"),
                 num=c("#A14A12"), const=c("#A14A12"), com=c("#6A665A", I), doc=c("#6A665A", I), ann=c("#86591A")),
        refs="r02 r03 r11 r12",
        memorable="Pixel-paw breakpoints and the lime cat-eye on the paused line",
        build="theme.json (dark main toolbar keys) + icon overrides for breakpoints + IDE background image (the cat)",
    ),
}


def col(css):
    return css.split(";")[0].split(":")[1]


def check():
    bad = 0
    for k, d in P.items():
        rows = [("text", d["fg"], d["editor"], 7), ("text on current line", d["fg"], d["cur"], 7),
                ("text on selection", d["fg"], d["select"], 7), ("text on paused line", d["fg"], d["exec"], 7),
                ("top bar text", d["top_fg"], d["top"], 7), ("top bar dim", d["top_muted"], d["top"], 4.5),
                ("tree text", d["side_fg"], d["side"], 7), ("muted UI", d["muted"], d["side"], 4.5),
                ("accent", d["accent"], d["editor"], 4.5), ("error", d["err"], d["editor"], 4.5),
                ("warning", d["warn"], d["editor"], 4.5), ("line numbers", d["gutter"], d["editor"], 3)]
        for role, css in d["syn"].items():
            bg = css.split("background:")[1] if "background:" in css else d["editor"]
            rows += [(role, col(css), bg, 4.5), (role + " on paused line", col(css), d["exec"], 4.5)]
        for label, a, b, need in rows:
            r = contrast(a, b); bad += r < need
            print(f"{k:7} {label:24} {a} on {b} {r:5.2f} {'OK' if r >= need else f'LOW (need {need})'}")
    return bad


def shoot(name, html, w=1600, h=960):
    out = H / "mock"; out.mkdir(exist_ok=True); page = out / f"{name}.html"; page.write_text(html)
    subprocess.run(["/usr/bin/google-chrome", "--headless=new", "--hide-scrollbars", f"--window-size={w},{h}",
                    f"--screenshot={out / (name + '.png')}", page.as_uri()], check=True, capture_output=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode == "check":
        raise SystemExit(1 if check() else 0)
    from ide_mock import window
    for k in P:
        for f in ("main", "debug"):
            shoot(f"{k}-{f}", window(P[k], f)); print(k, f)
    if mode == "pdf":
        from ide_pdf import pdf; pdf(P, H)
