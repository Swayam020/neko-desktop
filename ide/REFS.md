# IDE redesign: reference pack (19 Dec)
Images in `refs/` (Tavily image search, sources in `refs/urls.txt`, same order), contact sheet `refs/contact.png`.
One line each: the principle taken. Dark ones are kept only for layout ideas (he wants light).

| # | What | Principle taken |
|---|---|---|
| r01, r06 | IntelliJ, Islands-style plugin, Java debugger code | dense tree + code at small sizes stays readable only with real contrast; low-grey UI text is the first thing to go |
| r02 | IntelliJ pink "cute" theme, blame + gutter | the cute look comes from tinted chrome; rainbow gutter is noise, keep the gutter calm |
| r03, r04 | Cute Pink Light (IntelliJ) | one tint everywhere reads as a costume; accents must stay rare to feel designed |
| r05 | Islands Light screenshot, busy | floating panels need gaps wide enough to read as gaps (≥6 px) or they look like a glitch |
| r07 | JetBrains Islands, dark over light | islands = rounded panels on a canvas, 8 px gaps, same tree/editor; the canvas colour is the brand |
| r08 | Falcon Islands collection | the canvas can be tinted (celadon, buff) while panels stay near-white: tint lives in the gaps |
| r09, r10 | Rosé Pine Dawn VS Code over a leaf photo | a translucent cream editor floating on nature: warm paper + one rose accent, very calm |
| r11 | Rosé Pine hero | the theme has a world (plants, moon); the art sits outside the code, never under it |
| r12, r13 | Kanagawa Lotus (Omarchy) | parchment canvas + faint kanji watermark: Japanese mood without decorating the code |
| r14, r16 | Alabaster (tonsky) | highlight only 4 things (strings, constants, comments, definitions); keywords plain; the code gets quieter and easier |
| r15 | Alabaster in a dark VS Code shell | a minimal editor next to busy chrome loses: the chrome has to calm down too |
| r17 | Emacs sketch-themes | almost monochrome, current line as a yellow marker band: one bright mark is enough |
| r18 | Flexoki Nova | ink-on-paper split view, warm greys; the UI and the page are the same paper |
| r19, r20 | Flexoki light | warm paper #FFFCF0 + ink #100F0F, strings and keywords in muted inks: printed-book feel |
| r21, r22 | Ayu light/dark VS Code | sidebar and editor same colour, separated by a hairline only: fewer boxes |
| r24, r25 | Everforest light | soft green-cream, low saturation; pleasant but contrast drops near 4.5, so check every colour |
| r27 | Zed light | clean sans UI + mono code, thin borders, big line spacing |
| r29 | Xcode-like "dim" light, nvim | current line as a pale blue band + one strong cursor: legible with very few colours |
| r23, r26, r28 | ayu dark, Everforest dark, Xcode settings | rejected (dark / too busy); r28 shows the macOS inspector density to avoid |

**What the three directions take:** Washi ← r14/r16/r17/r19/r21 (paper, 4-colour highlighting, hairlines, marker band).
Sora ← r07/r08/r09/r27 (islands on a sky canvas, cloud-white panels). Neko-dō ← r11/r12/r02 (a world around the
code: pixel cat, paw breakpoints, only the top bar dark), with the cute-theme warning from r03/r04 (accents rare).
