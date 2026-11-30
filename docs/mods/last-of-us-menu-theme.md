# **Last of Us Menu Theme**

<div class="mod-hero" markdown>

![Last of Us Menu Theme preview](../assets/img/mods/steam/last-of-us-menu-theme/preview.gif){ .mod-icon }

[:fontawesome-brands-steam-symbol: Open Steam Workshop Page](https://steamcommunity.com/sharedfiles/filedetails/?id=3848468706){ .md-button .md-button--primary target="_blank" }

![Last of Us Menu Theme badge](../assets/img/mods/steam/last-of-us-menu-theme/badge.svg){ .mod-badge .off-glb }

</div>

## Overview

*'Remember, when you're lost in the darkness, look for the light...'*

Last of Us Menu Theme brings the Menus, Music and Opening Scene of The Last of Us series to Project Zomboid. It includes three Sub-Themes, four looping Videos, seven Button Layouts and its own Menu Fonts.

It requires [Menu Theme Framework (MTF)](../documentation/menu-theme-framework/index.md) 1.0.3 or newer and Build 42.19 or newer. Build 42.22 or newer plays the Videos. Earlier Builds show a still image instead. The Theme runs on the client and affects the Main Menu.

## Gallery

<div class="gallery-grid" markdown>
![Last of Us Menu Theme screenshot 1](../assets/img/mods/steam/last-of-us-menu-theme/1.jpg) ![Last of Us Menu Theme screenshot 2](../assets/img/mods/steam/last-of-us-menu-theme/2.jpg) ![Last of Us Menu Theme screenshot 3](../assets/img/mods/steam/last-of-us-menu-theme/3.jpg) ![Last of Us Menu Theme screenshot 4](../assets/img/mods/steam/last-of-us-menu-theme/4.jpg) ![Last of Us Menu Theme screenshot 5](../assets/img/mods/steam/last-of-us-menu-theme/5.jpg) ![Last of Us Menu Theme screenshot 6](../assets/img/mods/steam/last-of-us-menu-theme/6.jpg) ![Last of Us Menu Theme screenshot 7](../assets/img/mods/steam/last-of-us-menu-theme/7.jpg) ![Last of Us Menu Theme screenshot 8](../assets/img/mods/steam/last-of-us-menu-theme/8.jpg) ![Last of Us Menu Theme screenshot 9](../assets/img/mods/steam/last-of-us-menu-theme/9.jpg)
</div>

## Features

- **Sub-Themes:** Choose The Last of Us, The Last of Us Part II or Opening Scene
- **Menu Video:** Four looping Videos. The Last of Us picks one of two at random, while Part II and Opening Scene have their own
- **Ambient Sound:** The Last of Us and Part II Videos each have an ambient sound effects track with its own volume slider
- **Opening Scene:** A recreation of the Opening Scene and credits made for Project Zomboid, with its own Music and a radio voiceover
- **Menu Music:** Nine Tracks, four from The Last of Us and five from The Last of Us Part II, shared by both of those Sub-Themes. Shuffle is the default
- **Music Sources:** Play the Zomboid Soundtrack, another Menu Theme's Tracks or the Music Packs of New Music, True Moozic, True Music and Maelstrom's Music on this Theme
- **Music Widget:** Show an optional Widget on the Main Menu with Previous, Next, Pause and Volume controls
- **Button Layouts:** Choose Zomboid, Raised, Stacked, Strip, Carousel, Horizontal Cards or Vertical Cards. Every Layout supports Mouse and Controller input. The Scroll Wheel moves through Cards and Carousel options
- **Menu Font:** Choose Barlow, Inter, Label Maker, the classic Zomboid Menu Font or any Font provided by another enabled Menu Theme. Unsupported language scripts use the game default Font
- **Menu Logo:** Replace the Main Menu Logo with a The Last of Us style Logo, or hide the Logo
- **Menu Button Visibility:** Hide Main Menu options that are not needed. Exit remains visible
- **Intro Sequence:** Play a short intro once each time the game launches, or skip it from Menu Theme Settings
- **Hide Game Version:** Hide the game version line at the bottom of the Main Menu
- **Client-side Theme:** Change the Main Menu without adding Server code or modifying vanilla game files

## Mechanics

Last of Us Menu Theme registers with MTF. The Framework manages the Theme Settings window, Main Menu Button Layouts, Music controls and Video playback. Several Menu Themes can be installed. The Player picks the one that runs from the Theme dropdown in Menu Theme Settings.

Each time the Main Menu is entered, the Video fades in first, then the Logo and Buttons fade in together. The Last of Us Sub-Theme picks one of its two Videos at random each time.

Menu Music plays on The Last of Us and Part II, and both draw from all nine Tracks. Opening Scene plays the Music cut to its Video instead, so its Audio settings differ: there is no Music Track list, and the slider for its Video's sound is labelled Music Volume. The voiceover follows the Ambient Volume slider.

The Card Layouts and the Opening Scene always use the Label Maker Font, and the Button Font setting is hidden while they do.

The Theme appears on the Main Menu and its sub-screens, including Solo, Multiplayer, Mods and Options. Video and Audio stop when the game loading state begins. The Theme runs on each Player's client and contains no Server code.

## Installation

Subscribe to Menu Theme Framework and Last of Us Menu Theme on Steam Workshop. Enable both from the Mods screen. In Multiplayer, enable both on each client that needs the themed Main Menu. The Theme is client-side and does not require Server-side code.

The Workshop IDs below can be added to a Server mod list when a host wants to distribute these client-side Mods through Steam Workshop. Server installation is optional.

```ini
Mods=ObnoxMenuThemeFrameworkB42;ObnoxLastOfUsMenuThemeB42
WorkshopItems=3836836552;3848468706
```

## Configuration

Open **Menu Theme Settings** from the button at the bottom-left of the Main Menu. The window groups controls under Display, Audio, UI and Credits.

### Theme Display Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Theme | Last of Us Menu Theme | Any enabled Menu Theme | Chooses which Menu Theme runs. Shown when more than one is installed |
| Sub-Theme | The Last of Us | The Last of Us, The Last of Us Part II or Opening Scene | Changes the Video and its sound |
| Button Font | Barlow | Barlow, Inter, Label Maker, Zomboid or a Font from another enabled Menu Theme | Sets the Main Menu Button Font. Hidden on the Card Layouts and Opening Scene |
| Skip Intro Sequence | Off | On or Off | Skips the intro sequence at game launch when enabled |

### Main Menu Display Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Replace Main Menu Logo | On | On or Off | Shows the Theme's Logo instead of the vanilla Main Menu Logo |
| Hide Main Menu Logo | Off | On or Off | Shows no Main Menu Logo. Applies to every Menu Theme |
| Hide Game Version | On | On or Off | Shows or hides the game version line |
| Logo Size | 100% | 50 to 100% | Changes the size of the Main Menu Logo |
| Button Layout | Raised | Zomboid, Raised, Stacked, Strip, Carousel, Horizontal Cards or Vertical Cards | Changes the position and style of the Main Menu Buttons |

### Audio Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Music Source | Theme music | Theme music, Zomboid Soundtrack, another Menu Theme or a Music Pack | Chooses where the Main Menu Music comes from |
| Music Track | Shuffle | Shuffle, Random - Looped or one of 9 Tracks | Shuffle plays every Track in a random order. Random - Looped repeats one random Track. A selected Track loops |
| Music Widget | Hidden | Hidden, Hover or Always Visible | Shows a small control for the Main Menu Music. Drag it anywhere on screen |
| Music Volume | 50% | 0 to 100% | Sets the Main Menu Music volume. On Opening Scene it sets the Video's music |
| Ambient Volume | 50% | 0 to 100% | Sets the ambient sound effects and the Opening Scene voiceover |
| UI Sound Volume | 50% | 0 to 100% | Sets the Menu interface Sound volume |

Music Volume, UI Sound Volume and the Music Widget are shared by every Menu Theme.

The available Music Tracks are:

The Last of Us:

- All Gone
- Astray
- Partners
- The Outside

The Last of Us Part II:

- Collateral
- Home
- It Can't Last
- The Last of Us Part II
- The Obsession

### Menu Button Visibility

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Main Menu Buttons | All shown | Show or Hide, except Exit | Hide Latest Save, Singleplayer, Load, Tutorial, Multiplayer, Co-op, Options, Mods, Workshop or Credits |

## Integrations

| Mod | What It Adds |
|:---|:---|
| [Menu Theme Framework](../documentation/menu-theme-framework/index.md) | Required Framework for registering and displaying the Theme. MTF supplies the Settings window, Music controls, Video playback and Button Layouts |
| New Music, True Moozic, True Music, Maelstrom's Music | Their Music Packs appear in the Music Source setting and play on the Main Menu. Maelstrom's Music needs a game relaunch after its Pack is first enabled |

## Compatibility

**Videos:** Require Build 42.22+

| Build | SP | Hosted MP | Dedicated MP |
|:---:|:---:|:---:|:---:|
| 42.22+ | ✅ | ✅ | ✅ |
| 42.19 to 42.21 | ✅ (still images in place of the Videos) | ✅ | ✅ |
| 41 | ❌ | ❌ | ❌ |

!!! success "Does it require another Mod?"
    Yes. Menu Theme Framework is required

!!! success "Can it be added or removed from an existing Save?"
    Yes. The Theme changes only client-side Main Menu Audio and Graphics. It stops at game loading, adds no gameplay data and does not modify vanilla game files

!!! success "Can it run with another Menu Theme?"
    Yes. Several Themes can be installed. The Theme dropdown in Menu Theme Settings picks the one that runs

!!! success "Can it run with other Mods that modify the Main Menu?"
    Mods that add Main Menu Buttons are compatible. Mods that replace the Main Menu's Background, Logo, Music or Video, or restyle or move its Buttons, are not

!!! success "Does it support all Aspect Ratios and Controllers?"
    Yes. It supports all Aspect Ratios, Resolutions and Font Sizes plus Controller input

!!! success "Does this Mod support 'X' Language?"
    Yes. It has translations for all supported Project Zomboid languages. Fonts that lack characters for a language fall back to the game default Font

## FAQ / Troubleshooting

!!! question "Why Do the Videos Need Build 42.22 or Newer?"
    The Theme uses custom Bink Video files, which need Build 42.22 or later. On Build 42.19 to 42.21 the Theme shows still images in their place.

!!! question "How Can the Sub-Theme Be Changed?"
    Open **Menu Theme Settings**, choose the **Display** tab and pick from **Sub-Theme**.

!!! question "Why Is There No Music Track List on Opening Scene?"
    Opening Scene plays the Music cut to its Video, so there is no Track to choose. The Music Source setting can still play other Music.

!!! question "How Can the Intro Be Skipped?"
    Open **Menu Theme Settings**, choose the **Display** tab and enable **Skip Intro Sequence**.

!!! question "Does the Server Need the Theme?"
    No. The Theme is client-side and contains no Server code. Each client that wants the themed Main Menu enables the Framework and Last of Us Menu Theme locally.

## Credits

- Opening Scene voiceovers: [Espaidi](https://steamcommunity.com/id/espaidermanvr/myworkshopfiles/?p=1&numperpage=30), from [Radio Voices - Every Broadcast Fully Voiced [B42]](https://steamcommunity.com/sharedfiles/filedetails/?id=3828360540), used with permission

This is an unofficial fan-made Theme. It is not affiliated with, endorsed by or sponsored by Naughty Dog or Sony Interactive Entertainment.

## Changelog

[:fontawesome-brands-steam-symbol: View Patch Notes](https://steamcommunity.com/sharedfiles/filedetails/changelog/3848468706)
