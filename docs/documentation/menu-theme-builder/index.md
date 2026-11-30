# Menu Theme Builder

Menu Theme Builder (MTB) is a browser tool that builds a complete Main Menu Theme Mod for Menu Theme Framework from a set of forms, with no Lua to write. It produces a .zip that can be extracted into the Workshop folder and enabled like any other Mod.

[:material-open-in-new: Open Menu Theme Builder](https://obnox.dev/MenuThemeBuilder){ .md-button .md-button--primary target="_blank" }

---

## Introduction

MTB covers the common Theme: a Background Slideshow or Video, Music, a Logo, the Button Layouts, Card Graphics, Button Fonts and Credits. Every choice is made in a tab. A live Preview shows the result as it is built. The finished Theme is a normal Menu Theme Framework (MTF) Mod that can be edited by hand afterwards.

The tool runs entirely in the browser. Files added to it never leave the computer. Nothing is uploaded to the Steam Workshop. The one network request is the optional Google Fonts search in the Font tab, which sends only the font name.

!!! info "Where to Find It"
    **[Menu Theme Builder](https://obnox.dev/MenuThemeBuilder){target="_blank"}** is open to everyone and needs no account. A Desktop version, written in Python, is available from the [NoxMods/MenuThemeBuilder](https://github.com/NoxMods/MenuThemeBuilder){target="_blank"} repository.

!!! note "Active Development"
    MTF and MTB are both in Active Development. MTF compatibility with Themes built on older versions is always aimed for, but never guaranteed. Themes are built for the current MTF release. Keep MTF up to date.

---

## Index

| Page | Contents |
|:---|:---|
| [Reference](reference.md) | Every tab and field, with the limits that apply |
| [Troubleshooting](troubleshooting.md) | The Builder's warnings and errors with their fixes, plus what to check when a Theme does not look right in the game |

---

## First Steps

This section builds a first Theme in the browser and loads it in the game. It assumes no Lua or modding experience. Terms such as the Workshop folder and the console log are explained in [First Steps](../menu-theme-framework/getting-started.md#first-steps) of the Menu Theme Framework documentation.

1. **Install the Framework.** Subscribe to [Menu Theme Framework](https://steamcommunity.com/sharedfiles/filedetails/?id=3836836552){target="_blank"} on the Steam Workshop. Every Theme needs it to run.
2. **Open the Builder.** The page shows eight tabs with a Preview on the right. A new, empty Theme is already started.
3. **Name the Theme.** In the **Theme** tab, fill in the Theme name and the Author. The Theme ID and File Prefix are made from the name.
4. **Add Images.** In the **Backgrounds** tab, drop one or more Images onto the grid. These are the pictures shown behind the Main Menu. A single Image is shown still. Two or more play as a Slideshow. The Preview shows the first one at once.
5. **Add Music.** In the **Music** tab, add `.ogg` files. Music is optional.
6. **Press Build mod (.zip).** Problems are listed first. An error stops the build. A warning does not. When the build works, the browser downloads a .zip.
7. **Extract the .zip.** The folder inside it, named after the Theme ID, goes directly into the Workshop folder, usually `C:\Users\<Name>\Zomboid\Workshop\` on Windows.
8. **Enable it.** Start the game, open **Mods**, enable Menu Theme Framework and the new Theme, then accept. The game reloads Lua and returns to the Main Menu.
9. **Check the result.** The Images and Music should play, with the Menu Theme Settings Button at the bottom left of the screen. The **Theme** dropdown in that window switches between installed Themes.
10. **If nothing changes,** open `Zomboid/console.txt` and look for lines starting `[MTF][WARNING]` or `[MTF][ERROR]`. They name the file or setting at fault. See [Troubleshooting](troubleshooting.md).

---

## What MTB Builds

A built .zip holds one folder named after the Theme ID. Inside it:

| File | Purpose |
|:---|:---|
| `<Prefix>_Theme.lua` | The `registerTheme` call, generated from the tabs |
| `<Prefix>_Config.lua` | Image paths, timings, volumes and Video clips |
| `<Prefix>_Sounds.txt` | The Sound Script, one entry per Track and Video sound |
| `Translate/EN/IG_UI.json` | The English text for the Theme's names and Credits |
| `mod.info` | The Mod description, in both the Mod root and the `42` folder |
| `preview.png` | The Workshop preview, made from the Theme's first Background |
| `ThemeProject.json` | The Builder's project file, used to reopen the Theme later |

Themes built with the current Builder expect Menu Theme Framework 1.0.3 or newer.

Images, Music, Video, Fonts and Card Graphics are copied into the folders [MTF expects](../menu-theme-framework/getting-started.md#the-file-tree). The generated files carry a header saying they were made by MTB. Editing them by hand is possible, but rebuilding the Theme from the project file replaces those edits.

---

## What MTB Does Not Do

- **Custom code.** Painter Slots, intro sequences and other Lua need a hand-written Theme. Start from [Menu Theme Template](../menu-theme-framework/index.md) and the [Menu Theme Framework documentation](../menu-theme-framework/index.md) instead.
- **Uploading.** The .zip is extracted and tested locally. Publishing to the Steam Workshop happens through the game's own Workshop tools.
- **Format conversion.** Music must already be `.ogg` and Video must already be Bink 1 (`.bik`). Images in other formats are converted to PNG during the build.

---

## Editing a Theme Later

**Open built zip** reads a .zip made by MTB and restores every field, Image, Track and Font from the `ThemeProject.json` inside it. Change what is needed, then build again. The rebuilt .zip replaces the old folder when it is extracted over it.

Only .zip files built by MTB can be reopened. A Theme written by hand has no project file. To keep editing it, use the [Menu Theme Framework documentation](../menu-theme-framework/index.md).

!!! note "Keep the Zip"
    The project file is inside the built .zip and nowhere else. Keep the .zip, or the extracted folder with `ThemeProject.json` in it, as the source for later changes.

---

## Publishing

MTB makes the Mod and nothing more. To publish it, use the game's Workshop tools on the folder in the Workshop directory. The Credits tab already says the Theme was built with MTB. The build result also offers a line to paste into the Steam description that links back to the Builder.

---

## Credits

The Builder is based on the Menu Theme Builder Desktop Tool by [JFlowersB](https://github.com/JFlowersB){target="_blank"} (MIT License), developed further by ObnoxiouslyNoxious.

---
