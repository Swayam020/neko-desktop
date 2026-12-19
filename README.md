<p align="center"><img src="docs/img/banner.png" alt="neko-desktop: a light KDE Plasma theme kit built around a black cat" width="100%"></p>

<p align="center">
  <b>One palette, a pixel cat, and every app on the desk dressed to match.</b><br>
  KDE Plasma 6 · Konsole · IntelliJ / CLion · VS Code · Kate · Firefox · Chrome · cursors · icons · login, lock and boot
</p>

---

Everything here is **generated from code**. Colours live in one file (`palettes.py`), and small Python builders turn
them into a KDE colour scheme, a Plasma style, a JetBrains theme plugin, a VS Code extension, a Kate theme, Firefox CSS,
a cursor theme, a Plymouth boot splash and more. Every look has an `apply` script **and a `revert`**, and saves what it
replaced before it touches anything.

## Gallery

<table>
<tr><td colspan="2"><img src="docs/img/konsole.png" alt="Konsole with the pixel-cat greeting and the one-line Neko prompt"><br>
<sub><b>Konsole:</b> pixel-cat fastfetch greeting, one-line starship prompt in soft pills, pixel sky background.</sub></td></tr>
<tr><td width="50%"><img src="docs/img/vscode.png" alt="VS Code with the Neko-dō theme"><br>
<sub><b>VS Code:</b> Neko-dō. Dark top bar, calm light panels, bold keywords in M PLUS 1 Code.</sub></td>
<td width="50%"><img src="docs/img/intellij-mockup.png" alt="IntelliJ design frame for Neko-dō"><br>
<sub><b>IntelliJ / CLion</b> (design frame): paw-print breakpoints, a faint cat in the editor corner.</sub></td></tr>
<tr><td colspan="2"><img src="docs/img/kate.png" alt="Kate with the Neko-dō theme"><br>
<sub><b>Kate / KWrite:</b> the same syntax roles as the IDEs, with Java modifiers fixed to read as keywords.</sub></td></tr>
<tr><td colspan="2"><img src="docs/img/firefox.png" alt="Firefox with the Neko tab strip"><br>
<sub><b>Firefox:</b> the cat's fur for the tab strip, cloud-white toolbar. Plain <code>userChrome.css</code>, no add-on.</sub></td></tr>
<tr><td colspan="2"><img src="docs/img/taskbar.png" alt="Plasma taskbar with the pixel-cat menu button"><br>
<sub><b>Taskbar:</b> pixel-cat menu button, pills for running apps, clock and date pills.</sub></td></tr>
<tr><td width="50%"><img src="docs/img/login.png" alt="Pixel-sky login screen"><br><sub><b>Login</b>: pixel sky, drifting clouds, the cat waiting.</sub></td>
<td width="50%"><img src="docs/img/lock.png" alt="Pixel-sky lock screen"><br><sub><b>Lock</b>: same sky, the cat asleep.</sub></td></tr>
<tr><td width="50%"><img src="docs/img/boot.png" alt="Pixel boot splash"><br><sub><b>Boot</b> (Plymouth): ten paw prints light up as the system starts.</sub></td>
<td width="50%"><img src="docs/img/intellij-debug-mockup.png" alt="IntelliJ debugger design frame"><br><sub><b>Debugging</b> (design frame): the paused line in pale leaf green.</sub></td></tr>
</table>

## The rules it is built on

- **Readable first.** Editor text is at least **7:1** contrast on its background, and every syntax colour at least
  **4.5:1**, also on the current line, the selection and the paused line. `python3 palettes.py` checks every pair and
  exits non-zero if one fails.
  `node check/vscode.mjs` then opens VS Code in a throwaway profile, visits nine views and flags any text under 3:1
  against the background it really sits on.
- **Colour means something in code.** Keyword, string, number, type, annotation and comment each have one role and one
  colour, the same in IntelliJ, VS Code and Kate.
- **Every colour comes from the wallpaper.** Sky, cloud, leaf, stone and the cat's fur were sampled, then lightened or
  darkened only as far as contrast needs.
- **The cat is drawn, not borrowed.** One pixel-cat grid (`terminal/neko-logo.txt`) is the greeting, the menu button,
  the IDE watermark, the avatar, the boot splash and the cursor's busy animation.
- **Nothing is one-way.** Each script backs up the files it replaces and has a `revert`.

## What is inside

| Folder | Makes | Apply / undo |
|---|---|---|
| `palettes.py`, `gen.py` | KDE colours, Konsole scheme, VS Code extension (`.vsix`) | `python3 gen.py` then `bash apply.sh kuroneko` / `revert` |
| `jetbrains.py`, `kate.py` | IntelliJ + CLion theme plugin (UI, editor scheme, paw icons), Kate/KWrite theme | `bash apply.sh ide nekodo` (editors only) |
| `gtk/` | GTK 3/4 stylesheets on KDE's `colors.css` (menu bar fix, libadwaita colours); LibreOffice on its GTK3 backend | part of `bash apply.sh kuroneko` / `revert` |
| `check/` | VS Code contrast scanner (Node 22+, no packages) | `node check/vscode.mjs ["Wallpaper Nekodo"]` |
| `terminal/` | starship prompt, fastfetch greeting, Konsole backgrounds | `bash terminal/apply-terminal.sh neko` / `revert` |
| `desktop/` | Aurorae title bars, Plasma style, cat menu button, clock-pill widget | `bash desktop/apply-desktop.sh neko` / `revert` |
| `icons/` | icon theme on top of Papirus with cat-ear folders | `bash icons/apply-icons.sh kuro` / `revert` |
| `pointer/` | pixel cursor theme, animated busy cat, 7 sizes | `bash pointer/apply-pointer.sh pixel` / `revert` |
| `login/` | lock + login screen wallpaper plugin (QML pixel sky) | `bash login/apply-login.sh lock`, `pkexec bash login/apply-login.sh login` |
| `startup/` | Plasma splash + Plymouth boot splash | `bash startup/apply-startup.sh splash`, `sudo bash startup/apply-startup.sh boot` |
| `firefox/` | `userChrome.css` + `userContent.css` | close Firefox, `bash firefox/apply-firefox.sh neko` / `revert` / `test` |
| `chrome/` | Chrome theme (unpacked extension) | load `chrome/out/neko` at `chrome://extensions` |
| `ide/`, `*/looks.py` | the design frames: three directions per target, rendered to PDF | `python3 ide/ide_looks.py pdf` |

Each folder's `build.py` writes to its own `out/`, which is not committed: run it before the folder's apply script.

## Quick start

Tested on **Fedora 44, KDE Plasma 6.8 (Wayland)**.

```bash
# tools: Python 3 + Pillow, ImageMagick, Google Chrome (renders previews), starship, fastfetch, Papirus icons
sudo dnf install python3-pillow ImageMagick starship fastfetch papirus-icon-theme

git clone https://github.com/Swayam020/neko-desktop && cd neko-desktop
python3 palettes.py                  # contrast check, every pair must say OK
python3 gen.py                       # builds every target, incl. the JetBrains plugin and the Kate theme
bash apply.sh kuroneko               # KDE + Konsole + VS Code + IDEs (close the IDEs and Kate first)
bash apply.sh ide nekodo             # then the Neko-dō look for the editors only
node check/vscode.mjs                # VS Code contrast scan, exit 1 on text under 2.8:1
```

Fonts (all SIL OFL, install per user into `~/.local/share/fonts`):
[M PLUS 1 Code](https://fonts.google.com/specimen/M+PLUS+1+Code) for the editors, and
[JetBrains Mono Nerd Font](https://www.nerdfonts.com/font-downloads) for Konsole and the prompt icons.
IntelliJ needs **static** M PLUS 1 Code files (Regular + Bold) to show bold keywords; the variable font shows no bold.

## The wallpaper

The colours were sampled from the animated wallpaper *Black Cat Blue Sky*. It is **not included**, because it is not
mine to share. Only the Chrome and Firefox new-tab pages use it, and `chrome/build.py` looks for it at
`~/Videos/Wallpapers/black-cat-blue-sky-1440p30.webm`. Any wallpaper works: the themes themselves only need the palette.

## Licence

Code: MIT. The pixel cat and all generated artwork: CC BY 4.0. Fonts and the wallpaper belong to their authors.
