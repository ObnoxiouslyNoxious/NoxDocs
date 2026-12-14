# **Menu Theme Framework**

<div class="mod-hero" markdown>

![Menu Theme Framework preview](../assets/img/mods/steam/menu-theme-framework/preview.gif){ .mod-icon }

[:fontawesome-brands-steam-symbol: Open Steam Workshop Page](https://steamcommunity.com/sharedfiles/filedetails/?id=3836836552){ .md-button .md-button--primary target="_blank" }

![Menu Theme Framework badge](../assets/img/mods/steam/menu-theme-framework/badge.svg){ .mod-badge .off-glb }

</div>

## Overview

*'Build your own Main Menu Theme with custom Audio, Image and Video. No Java. No Manual Installation.'*

Menu Theme Framework (MTF) hosts compatible Main Menu Theme Mods for Build 42. A Theme registers with MTF, which supplies the Title Menu hook, Button Layouts, Audio playback, Logo handling and a Settings window. MTF has no visible effect until a Theme registers.

The Workshop item also includes the Menu Theme Template as a separate Mod. It is a working example with comments for Theme Authors to copy and adapt.

!!! tip "Creating a Theme?"
    Start with the [Menu Theme Framework Guide](../documentation/menu-theme-framework/index.md) for the file tree, Theme registration, Settings and full API reference.

    For a Theme built from forms with no Lua to write, use [Menu Theme Builder](../documentation/menu-theme-builder/index.md).

## Gallery

<div class="gallery-grid" markdown>
![Menu Theme Framework screenshot 1](../assets/img/mods/steam/menu-theme-framework/1.jpg) ![Menu Theme Framework screenshot 2](../assets/img/mods/steam/menu-theme-framework/2.jpg) ![Menu Theme Framework screenshot 3](../assets/img/mods/steam/menu-theme-framework/3.jpg) ![Menu Theme Framework screenshot 4](../assets/img/mods/steam/menu-theme-framework/4.jpg)
</div>

## Features

- **Title Menu Hook:** Themes draw before and after the vanilla Menu Buttons
- **Image and Video Backgrounds:** A Background Slideshow, or custom Video with its own Sound
- **Button Layouts:** The vanilla list, a Stacked list, a Strip, a Carousel or Horizontal and Vertical Cards
- **Button Colours:** Themes can set the colour of the Button text and of the hover box
- **Mouse and Controller Support:** Every Layout works with a Mouse or Controller. X or Square opens Menu Theme Settings
- **Theme Styling:** Cards, the Strip, Arrows, the Logo and Menu transitions are styled through Style Tables
- **Music Playback:** A Theme playlist with fade-in, Shuffle, Random - Looped and Track selection
- **Music Sources:** Play the Theme's own Tracks, the Zomboid Soundtrack, another Theme's Tracks or the Music Packs of New Music, True Moozic, True Music and Maelstrom's Music
- **Music Widget:** An optional Main Menu control with Previous, Next, Pause and Volume that the Player can drag anywhere
- **Replacement UI Sounds:** Custom click, hover and launch Sounds with their own volume control
- **Logo Handling:** The vanilla Logo is hidden and the Theme's Logo shown, with a vanilla-style Logo when a Theme provides none. Players can also hide the Logo
- **Settings Window:** Display, UI, Audio and Credits tabs, opened from the Title Menu. The Display tab picks the Theme, Button Layout, Button Font and Logo Size, and can reset the Theme to its defaults
- **Clickable Credits:** Themes can add links and pictures to the Credits tab
- **Theme Selection:** Install several Themes and pick the one that runs. Every Theme's Button Fonts are available to all
- **Menu Theme Template:** A bundled working Theme Mod showing registration, Images, Video, Music, Cards and Settings
- **Resolution Support:** Theme elements scale to every aspect ratio, resolution and Font Size
- **No File Replacements:** Lua only, with no changes to vanilla game files and no manual installation
- Translations for all supported Project Zomboid languages

## Mechanics

MTF activates when a Theme calls `MenuThemeFramework.registerTheme`. Every installed Theme registers. The Player picks the one that controls the Title Menu from the Theme dropdown in Menu Theme Settings. Until the Player picks, the first Theme to register runs. With no Theme registered, MTF leaves the vanilla Menu unchanged.

MTF wraps the Title Menu's drawing step. A Theme can draw its Background before the vanilla Menu Buttons and draw its overlay after them. MTF manages the chosen Button Layout, Music, UI Sounds, Logo and Settings window.

Music and Video Sound use the game's shared UI Emitter. Shuffle plays every Track once in a random order. While a Theme is active, MTF silences the game's Sound Effects, and its Music too when the Theme brings Music or Video Sound. It restores the live values before the game leaves the Title Menu without changing the Player's saved Audio settings.

While a Theme is active, MTF switches **Do Video Effects** off on the Title Menu and draws a black layer beneath the Theme to prevent the vanilla Menu Video from playing underneath. MTF restores the Player's saved setting before the Options screen, the Select Spawn Location screen and the Game Loading state. If the Player has Do Video Effects turned off, a Theme Video shows its supplied still frame instead.

Background Images scale to cover and centre on the screen. Build 42 gives Lua no access to shader, blur or colour effects. Bake those effects into the Image itself. Themes with custom Bink Video require Build 42.22 or later. Each Video clip uses a separate Sound file because the base game does not play Bink Video audio. Themes can loop one clip or sequence several clips with an optional fade through black.

MTF keeps Settings locally, with a separate `MTF_Settings.txt` file for each Theme. Music Volume, Video Sound Volume, UI Sound Volume, Hide Main Menu Logo and the Music Widget's Settings are shared by every Theme in `MTF_Shared.txt`.

| Build | Settings Folder |
|:---|:---|
| 42.19 to 42.22 | `Zomboid/Lua/MenuThemeFramework/` |
| 42.23 onwards | `Zomboid/mod_storage/obnoxmenuthemeframeworkb42/` |

On 42.23 Settings already in `Zomboid/Lua` are read until MTF saves its own copy. Settings saved on 42.23 are not visible on earlier Builds.

## Installation

### Singleplayer

Subscribe to Menu Theme Framework on Steam Workshop. Enable MTF and a compatible Theme Mod from the Mods screen. MTF on its own leaves the vanilla Menu unchanged.

### Hosted or Dedicated Multiplayer

Menu Theme Framework runs on the Player's client and has no Server code. Enable it locally with a compatible Theme to use the themed Title Menu. The Server has no MTF gameplay logic.

### Mod Identifiers

| Item | Value |
|:---|:---|
| Workshop ID | `3836836552` |
| Framework Mod ID | `ObnoxMenuThemeFrameworkB42` |
| Bundled Template Mod ID | `ObnoxMenuThemeTemplateB42` |

The bundled Menu Theme Template requires Menu Theme Framework. Enable the Template to view its example Theme.

## Configuration

Open **Menu Theme Settings** with the button at the bottom left of the Title Menu or press X on a Controller. The available controls depend on the active Theme.

### Display Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Theme | First registered | Any enabled Theme | Choose which Theme runs. Shown when more than one is installed |
| Button Layout | Theme-selected | Theme-defined | Select a Layout when the Theme offers two or more |
| Button Font | Theme-selected | Any enabled Theme's Fonts, or Zomboid | Choose the Main Menu Button Font |
| Slideshow Animation | Horizontal Slide | Horizontal Slide, Vertical Slide or Fade | Choose how a list of Background Images transitions |
| Background Images | Slideshow | Slideshow, One Random Image or First Image Only | Choose how the Theme's Background Images show. Appears for Themes using MTF's built-in Slideshow |
| Theme Settings | Theme-defined | Theme-defined | Change options supplied by the active Theme |
| Replace Main Menu Logo | On | On or Off | Show the Theme Logo when one is provided |
| Hide Main Menu Logo | Theme-selected | On or Off | Show no Main Menu Logo. Applies to every Theme |
| Hide Game Version | On | On or Off | Show or hide the version text on the Title Menu |
| Logo Size | 100% | Theme-defined, 50 to 150% by default | Change the size of the Main Menu Logo |
| Transition Speed | 100% | 50 to 300% | Change the speed of MTF's fades and Slideshow transitions. A Theme with nothing to transition between hides it |

**Reset to Theme Defaults**, at the bottom of the tab, takes a second press and returns the active Theme's settings to their defaults.

Slideshow Animation appears when MTF is managing the Theme's Background slideshow. Replace Main Menu Logo appears when the Theme provides a convention Logo.
An active Theme can override the Framework default for Slideshow Animation.

### Menu Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Show/Hide Menu Buttons | All visible | On or Off per Button | Choose which vanilla Menu Buttons appear |

### Audio Settings

| Setting | Default | Range | Description |
|:---|:---|:---|:---|
| Music Source | Theme music | Theme music, Zomboid Soundtrack, another Theme or a Music Pack | Choose where the Main Menu Music comes from |
| Music Album | All | All or one Album | Limit the Track list to one Album. Appears when the Source has Albums |
| Music Track | Shuffle | Shuffle, Random - Looped or a Track | Shuffle plays every Track in a random order. A Theme can make Random - Looped its default. Selecting a Track loops it |
| Music Widget | Hidden | Hidden, Hover or Always Visible | Show a control for the Main Menu Music. Drag it anywhere on screen |
| Music Volume | 30% | 0 to 100% | Set the Theme Music volume |
| Video Sound Volume | 50% | 0 to 100% | Set Video Sound volume when the Theme uses Video Sound |
| UI Sound Volume | 50% | 0 to 100% | Set replacement UI Sound volume, with output gain up to 300% |

Music Volume, Video Sound Volume and UI Sound Volume start at the Framework defaults above unless the active Theme supplies Config overrides. Once the Player moves a slider, that level is shared by every Theme. Each Theme can set its own Settings defaults and default Button Layout. MTF saves the other Settings locally for each Theme.

## Integrations

- [GTA Menu Theme](gta-menu-theme.md): Uses MTF to provide its GTA-inspired Main Menu Theme
- [RDR Menu Theme](rdr-menu-theme.md): Uses MTF to provide its Red Dead Redemption Main Menu Theme
- [Last of Us Menu Theme](last-of-us-menu-theme.md): Uses MTF to provide its The Last of Us Main Menu Theme
- **New Music, True Moozic, True Music and Maelstrom's Music:** Their Music Packs appear in the Music Source setting and play on the Title Menu. Maelstrom's Music needs a game relaunch after its Pack is first enabled

## Compatibility

| Build | SP | Hosted MP | Dedicated MP |
|:---:|:---:|:---:|:---:|
| 42.19+ | ✅ | ✅ | ✅ |
| 41 | ❌ | ❌ | ❌ |

Themes that provide custom Bink Video need Build 42.22 or later. MTF runs on the client only and contains no server code.

Only one Theme runs at a time. The Theme dropdown in the Menu Theme Settings window picks it.

!!! success "Is this Mod safe to add to or remove from existing Saves?"
    Yes. It only changes the Title Menu and does not touch Save data.

!!! success "Is this Mod compatible with 'X' Mod?"
    Compatible with Mods that add Main Menu Buttons. Not compatible with Mods that replace the Main Menu's Background, Logo, Music or Video, or restyle or move its Buttons.

!!! success "Does this Mod support 'X' Language?"
    Yes. It has translations for all supported Project Zomboid languages.

## FAQ / Troubleshooting

!!! question "Why Does the Main Menu Look Unchanged?"
    MTF is a Framework, not a Theme. Enable a Theme Mod that requires MTF, such as GTA Menu Theme, RDR Menu Theme or Last of Us Menu Theme.

!!! question "What Happens When More Than One Theme Is Installed?"
    Every installed Theme registers. The Player picks the one that controls the Title Menu from the **Theme** dropdown on the **Display** tab in Menu Theme Settings, then accepts. The game reloads Lua. Until the Player picks, the first Theme to register runs.

!!! question "Can a Theme's Video Run on Every Build?"
    No. Custom Bink Video requires Build 42.22 or later. MTF supports Build 42.19 and later. Themes can provide a still frame when Video playback is unavailable or disabled.

!!! question "Where Are Settings Saved?"
    MTF stores Settings locally under `Zomboid/Lua/MenuThemeFramework/` on 42.19 to 42.22 and under `Zomboid/mod_storage/obnoxmenuthemeframeworkb42/` on 42.23 onwards, with a separate `<theme folder>/MTF_Settings.txt` file for each Theme.

## Changelog

[:fontawesome-brands-steam-symbol: View Patch Notes](https://steamcommunity.com/sharedfiles/filedetails/changelog/3836836552)
