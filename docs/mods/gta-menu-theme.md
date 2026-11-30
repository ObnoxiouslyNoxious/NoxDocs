# **GTA Menu Theme**

<div class="mod-hero" markdown>

![GTA Menu Theme preview](../assets/img/mods/steam/gta-menu-theme/preview.gif){ .mod-icon }

[:fontawesome-brands-steam-symbol: Open Steam Workshop Page](https://steamcommunity.com/sharedfiles/filedetails/?id=3836840382){ .md-button .md-button--primary target="_blank" }

![GTA Menu Theme badge](../assets/img/mods/steam/gta-menu-theme/badge.svg){ .mod-badge .off-glb }

</div>

## Overview

*'Bring Liberty to Louisville on your way to Leonida'*

GTA Menu Theme brings Music, Graphics and Menu styling inspired by the Grand Theft Auto series to Project Zomboid. A layered Slideshow places moving Backgrounds and Characters inside cut-out Frames composed from the Project Zomboid Map.

It requires [Menu Theme Framework (MTF)](../documentation/menu-theme-framework/index.md). The Theme runs on the Main Menu and its sub-screens. Its Music and Graphics stop when game loading begins.

## Gallery

<div class="gallery-grid" markdown>
![GTA Menu Theme screenshot 1](../assets/img/mods/steam/gta-menu-theme/1.jpg) ![GTA Menu Theme screenshot 2](../assets/img/mods/steam/gta-menu-theme/2.jpg) ![GTA Menu Theme screenshot 3](../assets/img/mods/steam/gta-menu-theme/3.jpg) ![GTA Menu Theme screenshot 4](../assets/img/mods/steam/gta-menu-theme/4.jpg) ![GTA Menu Theme screenshot 5](../assets/img/mods/steam/gta-menu-theme/5.jpg) ![GTA Menu Theme screenshot 6](../assets/img/mods/steam/gta-menu-theme/6.jpg) ![GTA Menu Theme screenshot 7](../assets/img/mods/steam/gta-menu-theme/7.jpg) ![GTA Menu Theme screenshot 8](../assets/img/mods/steam/gta-menu-theme/8.jpg)
</div>

## Features

- **Menu Music:** Choose from 13 handpicked Tracks from GTA III, Vice City, San Andreas, Liberty City Stories, Chinatown Wars, GTA IV, GTA V and GTA VI. Shuffle plays the Tracks in a random order and is the default. Random - Looped repeats one random Track. Select one Track to loop it
- **Music Sources:** Play the Zomboid Soundtrack, another Menu Theme's Tracks or the Music Packs of New Music, True Moozic, True Music and Maelstrom's Music on this Theme
- **Music Widget:** Show an optional Widget on the Main Menu with Previous, Next, Pause and Volume controls
- **Parallax Slideshow:** View 40+ Background and Character pairs inside cut-out Frames based on the Project Zomboid Map
- **Slideshow Animation:** Choose Horizontal Slide, Vertical Slide or Fade
- **Button Layouts:** Select Zomboid, Raised, Stacked, Strip, Carousel, Horizontal Cards or Vertical Cards. All seven Layouts support Mouse and Controller input. Use the Scroll Wheel to move through Cards and Carousel options
- **Menu Font:** Choose Barlow, Inter, the classic Zomboid Menu Font or any Font provided by another enabled Menu Theme. If a selected Font does not support the current language, the game default Font is used
- **Menu Button Visibility:** Hide Main Menu options that are not needed. Exit remains visible
- **GTA Logo:** Replace the default Main Menu Logo with the optional GTA themed Logo
- **Intro Sequence:** Play a short intro once each time the game launches, or skip it from Menu Theme Settings
- **Hide Game Version:** Hide the game version line at the bottom of the Main Menu
- **Client-side Theme:** Change the Main Menu without adding Server code or modifying vanilla game files

## Mechanics

GTA Menu Theme registers with MTF. The Framework manages the Theme Settings window, Music controls and Main Menu Button Layouts. Several Menu Themes can be installed. The Player picks the one that runs from the Theme dropdown in Menu Theme Settings.

The Slideshow layers Backgrounds, Character art and map cut-out Frames. The default animation moves each Slide horizontally. Vertical Slide and Fade are also available. The intro sequence plays once per game launch unless Skip Intro Sequence is on.

The Theme appears on the Main Menu and its sub-screens, including Solo, Multiplayer, Mods and Options. Music and Graphics stop when the game loading state begins. GTA Menu Theme runs on each Player's client and contains no Server code.

## Installation

Subscribe to Menu Theme Framework and GTA Menu Theme on Steam Workshop. Enable both from the Mods screen. In Multiplayer, enable both on each client that needs the themed Main Menu. The Theme is client-side and does not require Server-side code.

The Workshop IDs below can be added to a Server mod list when a host wants to distribute these client-side Mods through Steam Workshop. Server installation is optional.

```ini
Mods=ObnoxMenuThemeFrameworkB42;ObnoxGTAMenuThemeB42
WorkshopItems=3836836552;3836840382
```

## Configuration

Open **Menu Theme Settings** from the button at the bottom-left of the Main Menu. The window groups controls under Display, Audio, UI and Credits.

### Theme Display Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Theme | GTA Menu Theme | Any enabled Menu Theme | Chooses which Menu Theme runs. Shown when more than one is installed |
| Button Font | Barlow | Barlow, Inter, Zomboid or a Font from another enabled Menu Theme | Sets the Main Menu Button Font. Unsupported language scripts use the game default Font |
| Slideshow Animation | Horizontal Slide | Horizontal Slide, Vertical Slide or Fade | Changes how the Slideshow moves between Scenes |
| Skip Intro Sequence | Off | On or Off | Skips the intro sequence at game launch when enabled |

### Main Menu Display Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Replace Main Menu Logo | On | On or Off | Replaces the vanilla Main Menu Logo with the GTA Logo |
| Hide Main Menu Logo | Off | On or Off | Shows no Main Menu Logo. Applies to every Menu Theme |
| Hide Game Version | On | On or Off | Shows or hides the game version line |
| Logo Size | 100% | 50 to 100% | Changes the size of the Main Menu Logo |
| Transition Speed | 100% | 50 to 300% | Changes the speed of the Slideshow transitions and fades |
| Button Layout | Horizontal Cards | Zomboid, Raised, Stacked, Strip, Carousel, Horizontal Cards or Vertical Cards | Changes the position and style of the Main Menu Buttons |

### Audio Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Music Source | Theme music | Theme music, Zomboid Soundtrack, another Menu Theme or a Music Pack | Chooses where the Main Menu Music comes from |
| Music Track | Shuffle | Shuffle, Random - Looped or one of 13 Tracks | Shuffle plays the Tracks in a random order. Random - Looped repeats one random Track. Selecting a Track plays it repeatedly |
| Music Widget | Hidden | Hidden, Hover or Always Visible | Shows a small control for the Main Menu Music. Drag it anywhere on screen |
| Music Volume | 30% | 0 to 100% | Sets the Main Menu Music volume |
| UI Sound Volume | 50% | 0 to 100% | Sets the Menu interface Sound volume |

Music Volume, UI Sound Volume and the Music Widget are shared by every Menu Theme.

The available Tracks are:

- IV - Loading Theme
- IV - Pause Theme
- SA - Main Theme
- V - Main Theme
- V - Loading Theme
- III - Main Theme
- LCS - Main Theme
- Vice - Main Theme
- SA - C.R.A.S.H Theme
- CW - Xin Shan's Theme
- V - No Happy Endings
- VI - Main Theme
- VI - Menu Theme

### Menu Button Visibility

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Main Menu Buttons | All shown | Show or Hide, except Exit | Hide Latest Save, Singleplayer, Load, Tutorial, Multiplayer, Co-op, Options, Mods, Workshop or Credits |

## Integrations

| Mod | What It Adds |
|:---|:---|
| [Menu Theme Framework](../documentation/menu-theme-framework/index.md) | Required Framework for registering and displaying the Theme. MTF supplies the Settings window, Music controls and Button Layouts |
| New Music, True Moozic, True Music, Maelstrom's Music | Their Music Packs appear in the Music Source setting and play on the Main Menu. Maelstrom's Music needs a game relaunch after its Pack is first enabled |

## Compatibility

| Build | SP | Hosted MP | Dedicated MP |
|:---:|:---:|:---:|:---:|
| 42.19+ | ✅ | ✅ | ✅ |
| 41 | ❌ | ❌ | ❌ |

!!! success "Does it require another Mod?"
    Yes. Menu Theme Framework is required

!!! success "Can it be added or removed from an existing Save?"
    Yes. It changes only client-side Main Menu Audio and Graphics. It stops at game loading, adds no gameplay data and does not modify vanilla game files

!!! success "Can it run with another Menu Theme?"
    Yes. Several Themes can be installed. The Theme dropdown in Menu Theme Settings picks the one that runs

!!! success "Can it run with other Mods that modify the Main Menu?"
    No. Other Mods that modify the Main Menu are listed as incompatible

!!! success "Does it support all resolutions and controllers?"
    Yes. It supports all Aspect Ratios, Resolutions and Font Sizes plus Controller input

!!! success "Does this Mod support 'X' Language?"
    Yes. It has translations for all supported Project Zomboid languages. Fonts that lack characters for a language fall back to the game default Font

## FAQ / Troubleshooting

!!! question "How Can the Main Menu Music Be Changed?"
    Open **Menu Theme Settings**, choose the **Audio** tab and use the Music Source and Music Track options. Shuffle plays the playlist in a random order. Random - Looped and a single Track repeat.

!!! question "How Can the Intro Be Skipped?"
    Open **Menu Theme Settings**, choose the **Display** tab and enable **Skip Intro Sequence**.

!!! question "How Can the Menu Theme Be Changed?"
    MTF runs one Menu Theme at a time. Pick it from the **Theme** dropdown on the **Display** tab in **Menu Theme Settings**, then accept. The game reloads Lua.

!!! question "Does GTA Menu Theme Change Gameplay?"
    No. The Theme changes the Main Menu and its sub-screens. Its Music and Graphics stop when game loading begins.

## Credits

- Music remixes kindly provided by [1DERER1](https://www.youtube.com/@1DERER1)
- Special thanks to [RedChili - PZ Survivor Studio](https://pz-icon-maker.vercel.app/) and [Scrubblie](https://twitch.tv/scrubblie)

This is an unofficial fan-made Theme. It is not affiliated with or endorsed by Rockstar Games or Take-Two Interactive.

## Changelog

[:fontawesome-brands-steam-symbol: View Patch Notes](https://steamcommunity.com/sharedfiles/filedetails/changelog/3836840382)
