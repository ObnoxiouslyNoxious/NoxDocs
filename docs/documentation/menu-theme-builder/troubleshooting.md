# Troubleshooting

## Troubleshooting

Messages from the Builder come first, then symptoms in the game. Errors stop a build. A build with only warnings still produces the Theme.

---

## Errors

| Message | Fix |
|:---|:---|
| `The Theme needs a name.` | Fill in **Theme name** in the Theme tab |
| `Theme ID may only contain letters and digits (and must start with a letter).` | Correct **Theme ID** under Advanced in the Theme tab |
| `Prefix must be 2-10 letters/digits and start with a letter (e.g. MMT).` | Correct **File Prefix** under Advanced in the Theme tab |
| `Add at least one background Image or one Video clip.` | Add an Image in Backgrounds, or a clip in Video |
| `<field>: file not found (<path>).` | A file the project points at is missing. Add it again |
| `Music must be .ogg: <file>` | Convert the Track to Ogg Vorbis and add it again |
| `Video clip N has no .bik file.` | Add the Bink Video to that clip, or remove the clip |
| `Video clip N: the sound must be .ogg.` | Convert the clip's sound to Ogg Vorbis |
| `Font N has no file.` | Add a Font file to that entry, or remove the entry |
| `Credits link N: the address must start with https:// and have no spaces or quotes.` | Correct the address of that link |

---

## Warnings

| Message | Meaning |
|:---|:---|
| `<file> is WxH; 1920x1080 or larger is recommended.` | A Background below `1920x1080` looks soft on large screens |
| `Track '<title>' has no length; MTF needs the real length to advance to the next track.` | The Ogg length could not be read. The playlist may stop after that Track. Re-export the file |
| `Video clip N: '<mode>' mode needs the clip length (ms).` | Order and Shuffle need each clip's length to chain the clips. Fill in **Clip length** |
| `Dark button text may be unreadable on the <Layout> Layout: the bar or picture behind it can be dark. ...` | Add light **Strip bar art** (for the Carousel, also turn its bar on), or pick a lighter text colour |
| `The default layout is not among the enabled layouts; the first enabled one will be used.` | Tick the Layout, or choose another as **Layout shown first** |
| `Drift moves the Image N px, so a strip of the screen can show at its edge. Set Image scale to at least M%.` | Raise **Image scale** in Backgrounds to the stated value, or lower the Drift distance |

---

## Opening a Zip

| Message | Fix |
|:---|:---|
| `This is not a zip file.` | Choose the `.zip` that MTB built |
| `This zip has no ThemeProject.json. Only mods made with Menu Theme Builder (web or desktop) can be opened.` | The zip was not built by MTB, or the project file was removed. A Theme written by hand cannot be reopened |

---

## In the Game

### The Theme Is Not in the Mods List

The folder named after the Theme ID must sit directly inside the Workshop folder, with `Contents` inside it. An extra folder around it, such as `SimpsonsMenuTheme/SimpsonsMenuTheme/Contents`, hides the Mod. Move the inner folder up one level.

### Nothing Changed After Enabling

Menu Theme Framework must be enabled as well as the Theme. Open `Zomboid/console.txt` and look for lines starting `[MTF][WARNING]` or `[MTF][ERROR]`. They name the file or setting at fault. See also [Troubleshooting](../menu-theme-framework/troubleshooting.md) in the Menu Theme Framework documentation.

### The Video Does Not Play

Video needs game Build 42.22 or later with Video Effects on. Otherwise the clip's still Image is shown. MTB copies the `.bik` unchanged. A Video that is not Bink 1, or that has sound inside, will not play.

### The Card Name Bar Is Black

The bar is plain black when **Colour the bar** is off and no Name bar art is given. Tick **Colour the bar** in the Cards tab and choose a colour.

### A Font Is Missing From the List

Fonts appear in Menu Theme Settings, Display, **Button Font**. Fonts cover Latin letters only. Languages such as Russian, Chinese, Japanese and Korean keep the game's font.

---

## Reporting a Problem

Include the Builder version shown under the title, the Theme's `ThemeProject.json` and the lines from `console.txt`. The source is in the [NoxMods/MenuThemeBuilder](https://github.com/NoxMods/MenuThemeBuilder){target="_blank"} repository.

---
