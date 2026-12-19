# Custom theme — functional spec (binds every round)

**For:** Swayam only. Built from his live wallpaper *Black Cat Blue Sky* (anime sky, clouds, leaves, black cat,
sunlit path). Interests: Japanese / anime, cozy nature. **Light** theme.

**Targets (one palette drives all):** KDE colour scheme (Dolphin, settings, window titlebars), Konsole,
IntelliJ + CLion (UI theme + editor scheme), VS Code.

**Readability rules (he reads Java all day):**
- Editor default text ≥ 7:1 contrast on the editor background; every syntax colour ≥ 4.5:1; comments ≥ 4.5:1.
- Colour carries meaning in code (keyword, string, number, type, annotation, comment), not decoration.
- Selection and current-line must stay visible without hiding syntax colours.
- Errors red / warnings amber / success green stay recognisable (KDE Negative/Neutral/Positive).

**Every colour traces to a sampled wallpaper colour** (`refs/wall-*.png`; samples in `palettes.py`).

**Process:** 3 directions × 2 real frames (desktop: Dolphin + Konsole; code: VS Code Java) → he picks or
combines → build all targets incl. JetBrains → apply with revert.
