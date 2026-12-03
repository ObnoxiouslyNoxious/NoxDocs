# Reference

## Reference

Every tab of the Builder and the fields in it, in tab order. Sizes are the recommended ones. The Preview is approximate, as MTF draws the real positions, sizes and animations in the game.

---

## Theme

The Theme's name, author and files for the Mods list.

| Field | Notes |
|:---|:---|
| **Theme name** | Shown in the game's Mods list and in the Theme's settings window. Required |
| **Author** | Added to the Credits when automatic credits are on |
| **Description** | Written into `mod.info` |
| **Version** | Raise it when publishing an update, for example `1.0.0` then `1.0.1` |
| **Poster** | `256x256`. Made from the first Background when empty |
| **Icon** | Small Mod icon. Made from the first Background when empty |

**Advanced** holds three fields that normally stay as generated.

- **File Prefix:** A tag of 2 to 10 letters or digits, starting with a letter, put in front of every file and Sound the Theme creates (`MMT_Background_1.png`). It keeps two Themes from overwriting each other's files. Made from the Theme name.
- **Theme ID:** The internal name and the folder name in the Workshop folder. Letters and digits only, starting with a letter. Made from the Theme name.
- **Minimum game version:** The lowest Build 42 version the Theme is declared to work on.

The Mod ID is shown beneath them as the Theme ID followed by `B42`. It is the ID the game uses for the Mod.

!!! warning "Changing the ID After Publishing"
    The game treats a different Mod ID as a different Mod. Once a Theme is published, keep its Theme ID.

---

## Backgrounds

The Images shown behind the Main Menu. PNG is recommended and other formats are converted to PNG during the build. `1920x1080` or larger is recommended. A smaller Image triggers a warning. Drop files on the grid, select an Image, then reorder or remove it with the buttons.

| Field | Notes |
|:---|:---|
| **Time each Image stays** | Milliseconds an Image is held between animations |
| **Change Images instantly** | No animation at all |
| **Animation time** | Milliseconds for one change. With the slide styles and Seamless Background Slides, this is the length of the whole push |
| **Animation style** | Horizontal Slide, Vertical Slide or Fade. Players can still change the style in the Theme's settings window |
| **Seamless Background Slides** | On by default. The slide styles push the old Image out as the new one arrives, with no black between them. Fade is unchanged |
| **Slowly drift sideways** | Moves the Image sideways while it is shown. **Drift distance** is in pixels at `1080p` |
| **Slowly zoom in and out** | Grows the Image to the **Zoom amount** (1 to 50 %) at the middle of its time on screen |
| **Image scale** | `100` to `150` %. Draws every Image this much larger than the screen and crops it |

A single Image is shown still, with no animation. Drift moves an Image sideways. A strip of the screen shows at its edge unless the Image scale is large enough. The Builder warns when that happens and names the smallest scale that hides it.

---

## Music

The Menu Music. Only Ogg (`.ogg`) files are accepted. The length is read from each file. MTF needs the length to move on to the next Track.

| Field | Notes |
|:---|:---|
| **Title** | Shown to the player. Made from the file name |
| **Play ONE track per menu visit and repeat it** | Turns off the playlist. Unavailable while Sequential playback is selected to start or always on |
| **Sequential playback** | Plays the Tracks in the order listed. **Not offered**, **Players can choose it**, **Selected to start (players can change it)** or **Always (players cannot change it)** |
| **Starting volume** | The volume players start with. They can change it in the Theme's settings window |

A Track whose length cannot be read triggers a warning.

---

## Video

An optional looping Video background. It needs game Build 42.22 or later. Older builds show the still Image instead.

Videos must be Bink 1 (`.bik`) with no sound inside. The sound goes in a separate `.ogg`. MTB copies the `.bik` unchanged and cannot convert Video. Convert with RAD Video Tools. See [Video](../menu-theme-framework/video.md) for the requirements.

| Field | Notes |
|:---|:---|
| **Playback mode** | **Random** plays one clip per Main Menu visit, looped. **Order** chains the clips in list order. **Shuffle** chains them in random order |
| **Default background** | Images or Video, when a Theme has both |
| **Starting Video sound volume** | The volume players start with |

Each clip has its own fields.

- **Video (.bik) and Sound (.ogg):** The two files.
- **Still image:** Shown when the Video cannot play. The first Background is used when empty.
- **Video width and height:** Read from the `.bik` header when possible.
- **Clip length:** Needed only for Order and Shuffle. Read from the files when possible.
- **Sound volume:** The clip's own volume.
- **Restart the Video** and **Restart the sound:** Whether to restart when the next clip uses the same file.

---

## Menu and Logo

### Layouts

The Layouts offered to the player. With two or more, the player gets a **Button Layout** choice in the Theme's settings window. With none, the vanilla list is kept. **Layout shown first** is the one in use until the player picks another.

| Layout | Look |
|:---|:---|
| **Zomboid (vanilla list)** | The game's own Button list |
| **Raised** | The game's list moved up to the middle of the screen. It stays below the logo |
| **Stacked** | The Buttons stacked in a column |
| **Strip** | One row of Buttons in a bar along the bottom |
| **Carousel** | One Button at a time with arrows |
| **Horizontal Cards** | Every Button is a Card in a row |
| **Vertical Cards** | Every Button is a Card in a column |

Two settings go with them.

| Field | Notes |
|:---|:---|
| **Bar behind the Carousel** | Draws the Strip bar art behind the Carousel, or a plain black bar without it |
| **Stacked Horizontal Button Offset** | Moves the Stacked Buttons left or right, in pixels at `1080p` |

### Logo

| Field | Notes |
|:---|:---|
| **Hide the main menu logo** | The Theme starts with no logo. Players can still turn it on in Menu Theme Settings |
| **Logo Stroke** | An outline around the logo, in a colour of your choice. **Logo Stroke thickness** is 1 to 10 pixels at `1080p` |
| **Main menu logo** | Transparent PNG, `697x450` |
| **Alternative logo** | Adds a **Logo** choice to the Theme's settings window |
| **Size** | `100` % is the picture's own size. Needs a logo |
| **Position** | The vanilla position at the top left, or a chosen **X** and **Y** |

Turn on **Grid** in the Preview to see the screen centre and the logo's centre.

### Menu Animations

| Field | Notes |
|:---|:---|
| **Logo fade-in time** | Milliseconds. `0` shows the logo at once |
| **Logo also slides down** | A small drop while it fades in. Needs a fade time |
| **Menu buttons appear instantly** | No fade-in |
| **Turn off ALL animations** | Sets instant Background changes, no Drift and an instant logo and Buttons in one step |

### Hover Highlight

How a Button looks under the mouse in the **Zomboid (vanilla list)** Layout.

- **MTF default:** The Framework's own highlight.
- **Inverted Hover:** A white block with dark text.
- **Caption bar:** The painted bar from the Cards tab. **Colour the highlight** tints it. Without Caption art, the Builder makes a plain white bar to tint.

### Button Text Colour

| Field | Notes |
|:---|:---|
| **Colour the button text** | The text of the menu Buttons in every Layout |
| **Colour the text on the Inverted Hover box** | What the text turns on that box, including on the Strip and Carousel. Black when off |

Dark text can be unreadable on the Strip and Carousel, whose plain bar is black. The Builder [warns](troubleshooting.md#warnings) when that is likely.

### Hover Box

The box behind the Button under the mouse: Inverted Hover in the Zomboid list, and always on the Strip and Carousel.

| Field | Notes |
|:---|:---|
| **Colour the hover box** | White when off. On a dark or faint box the text keeps its colour |
| **Hover box opacity** | 0 to 100 % |

### Button Art

| Field | Size |
|:---|:---|
| **Settings button icon** | `240x240`. MTF has its own when empty |
| **Strip bar art** | `1920x128`. Used by Strip, and by Carousel when its bar is on |
| **Horizontal arrow** | `128x128`, facing left |
| **Vertical arrow** | `256x64`, facing up |

---

## Cards

Used by the two Card Layouts, where every Main Menu Button becomes a Card with a picture and a name bar.

| Field | Notes |
|:---|:---|
| **Card picture** | `1820x1024`. Used by every Card without a picture of its own |
| **Name bar art** | `1024x128`, white art. Without it the bar is plain black, or the chosen colour when **Colour the bar** is on |
| **Colour the bar** | Tints the bar. A white bar is made when no art is given to carry the colour |
| **A different picture for each button** | One optional picture per Main Menu Button |
| **Card Hover Colour** | Colours the outline drawn round the hovered Card. White when off. The border of the Cards is not changed |
| **Colour the card border** | Colours the border round every Card. Black when off |

---

## Font

The Button Fonts. Fonts are added from a file (`.ttf` or `.otf`) or from the **Free font from Google Fonts** search. The first Font is used until the player picks another in Menu Theme Settings, Display, **Button Font**. A Theme can carry up to four.

MTB turns each Font into the game's bitmap font in five sizes during the build. Nothing is uploaded. A Google Font sends only its name.

| Field | Notes |
|:---|:---|
| **Name in the Button Font list** | What players see. Made from the Font |
| **Size adjustment** | A percentage. Every Font is drawn at the same size. A Font that looks big or small can be corrected here, with a sample to check |
| **Licence text** | The Font's licence file, shipped next to the Font. Open Fonts such as the SIL Open Font License need it |

The Fonts also appear in the Button Font choice of other Themes. Fonts cover Latin letters. Languages such as Russian, Chinese, Japanese and Korean keep the game's font.

---

## Credits

The text of the Theme's Credits tab, shown in Menu Theme Settings. Each line has a **Role** and a name or text. Lines with the same role are grouped.

| Field | Notes |
|:---|:---|
| **Add my Author name automatically** | Adds the Author under Theme |
| **Auto generate for Music** | Appears when a Music role exists. Adds the Track titles |
| **Auto generate for Fonts** | Appears when a Fonts role exists. Adds the Font names |
| **About this mod** | A short text shown at the very bottom of the Credits tab |

### Links

A clickable link or picture under a Credits heading, opened in the Steam overlay. Players can open them with a mouse or controller.

Each link has a **Role** (the heading it sits under), **Text**, an address and an optional picture. The address must start with `https://`.

**How it will look in the game** shows the whole tab in order.

1. The Theme's credits.
2. `Menu Theme Builder:` with its authors, which every built Theme carries.
3. The Framework's own `Menu Theme Framework:` line.
4. The About text, when there is one.
5. `Built with Menu Theme Builder (Version X.X.X)`, a link to the Builder.

---
