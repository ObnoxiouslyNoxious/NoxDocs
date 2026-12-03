# Settings and Translations

## Settings and Translations

MTF draws and stores the Theme's own Player Settings, shows its Credits and reads every Player-facing string as a possible translation key.

---

## Player Settings

The Theme declares its options and MTF draws them on the DISPLAY tab of the Menu Theme Settings window. MTF stores them, keeping the Player's choices between sessions. There are three types.

```lua
settings = {
    -- tick box. default 1 = on, 0 = off
    { key = "SkipIntro", type = "bool", default = 0, label = "IGUI_EMT_SkipIntro" },

    -- dropdown. default is one of values; labels (optional) are shown instead of the raw values
    { key = "Style", type = "choice", default = "soft", values = { "soft", "hard" },
        labels = { "IGUI_EMT_Soft", "IGUI_EMT_Hard" }, label = "IGUI_EMT_Style" },

    -- slider
    { key = "Speed", type = "slider", default = 20, min = 10, max = 60, step = 2, label = "IGUI_EMT_Speed" },
},
```

| Field | Applies to | Meaning |
|:---|:---|:---|
| `key` | all | The Theme's name for the option. Unique within the Theme |
| `type` | all | `"bool"`, `"choice"` or `"slider"` |
| `default` | all | `1` or `0` for bool; one of `values` for choice; a number for slider |
| `label` | all | Row text, plain or a translation key |
| `values` | choice | The list of stored values |
| `labels` | choice | Optional display names, in the same order as `values` |
| `min`, `max`, `step` | slider | Range and increment |
| `percent` | slider | `true` shows the slider as a percentage while the saved value stays between 0 and 1 |
| `first` | all | `true` shows this Setting at the very top of the Display tab, above MTF's own rows. Without it, the Theme's Settings come after them |
| `tab` | all | `"audio"` shows this Setting on the Audio tab, after the video sound slider and before UI Sound Volume, instead of the Display tab |
| `before` | all | `"replaceLogo"` shows this Setting directly above **Replace Main Menu Logo**. A Setting whose `key` starts with `Logo` is placed there without it |

Two keys have a fixed place on the Display tab. A Setting with the key `SubTheme` sits directly under the Theme choice. One with the key `Transition` sits under the Button Font. See [The Menu Theme Settings Window](#the-menu-theme-settings-window) for the full order.

GTA Menu Theme has two Settings, a choice (the Slideshow animation, using the `Transition` key) and a tick box (Skip Intro). Skip Intro is marked `first = true` to sit at the top of the tab. Its Button Fonts are not a Setting, as MTF draws the Button Font choice itself ([The Button Font](buttons-and-layouts.md#the-button-font)).

From `GMT_Theme.lua`:

```lua
	settings = {
		{ key = "Transition", type = "choice", default = GMT_Config.MAIN_MENU_TRANSITION_STYLE or "slide",
			values = { "slide", "slidedown", "fade" }, labels = { "IGUI_GMT_AnimSlide", "IGUI_GMT_AnimSlideDown", "IGUI_GMT_AnimFade" },
			label = "IGUI_GMT_SlideshowAnimation" },
		{ key = "SkipIntro", type = "bool", default = 0, first = true, label = "IGUI_GMT_SkipIntro" },
	},
```


### Reading Them

Read a Setting by its declared `key`, from any callback:

```lua
if ctx.settings.getBoolean("SkipIntro") then ... end
local style = ctx.settings.get("Style")            -- "soft" or "hard"
local seconds = ctx.settings.getNumber("Speed")    -- 10..60
```

Settings are saved per Theme in `<settingsFolder>/MTF_Settings.txt` (the folder defaults to the Theme's `id`) under `<id>.<key>`. Reading is cheap. There is no need to cache a value.

Music Volume, Video Sound Volume, UI Sound Volume and the Music Widget's Settings are not per Theme. Every Theme shares them, saved in `MTF_Shared.txt`.

### Where Settings are Saved

| Game Build | Folder |
|:---|:---|
| Before 42.23 | `Zomboid/Lua/MenuThemeFramework/` |
| 42.23 onwards | `Zomboid/mod_storage/obnoxmenuthemeframeworkb42/` |

From MTF 1.0.4, Settings saved before 42.23 carry over. Themes need no changes, as MTF handles the files.

Outside a callback (where there is no `ctx`), read through the store directly with the full key:

```lua
local choice = MTF_Settings.get("EMT.Style")
```

### Links and Pictures

An entry may also carry `links`, shown under its `rows`. The Player can open them with a mouse or controller.

```lua
credits = {
    { header = "Voices:", links = {
        { before = "Recorded by ", text = "Their Name", url = "https://steamcommunity.com/id/example" },
        { image = "media/ui/credits/EMT_Link.png", height = 96, url = "https://steamcommunity.com/sharedfiles/filedetails/?id=1" },
    } },
},
```

| Field | Usage |
|:---|:---|
| `text` | The link's words (plain text or a translation key) |
| `url` | An `https://` address, opened in the Steam overlay. Other addresses are ignored. Without a `url`, the entry is only a line or a picture |
| `image` | A picture to show, or to click when there is a `url`. Picture links sit side by side |
| `height` | The picture's height in pixels |
| `before` | Plain text ahead of a text link, on the same line |

---

## The Menu Theme Settings Window

The Settings Button at the bottom left of the Main Menu opens the window. It has four tabs:

| Tab | Contents |
|:---|:---|
| **DISPLAY** | The Theme's Settings and MTF's own display rows (below) |
| **AUDIO** | Music Source, Music Album (when the Source has Albums), Music Track (Shuffle, Random - Looped, Sequential when the Theme offers it, or one forced Track), Music Widget, Music Volume, Video Sound Volume (when the Theme has a Video clip with a Sound), the Theme's own Audio Settings and UI Sound Volume. Music Volume is left out while the Zomboid Soundtrack's **Menu Music** plays |
| **UI** | Show/Hide Menu Buttons, letting the Player hide any title-menu Button except Exit in every Layout |
| **CREDITS** | The Theme's `credits`, MTF's own entry, then the Theme's `creditsFooter` |

The DISPLAY tab lists, in this order:

1. **Theme**, when more than one Theme is installed
2. The Theme's Setting with the key `SubTheme`, if it has one
3. **Button Layout**, when the Theme offers two or more Layouts
4. **Button Font**, hidden while the Theme forces one with `menu.fontOverride`
5. **Slideshow Animation**: the Theme's Setting with the key `Transition`, or MTF's own row for a Theme using the built-in `backgrounds` Slideshow
6. The Theme's Settings marked `first = true`
7. **Background Images**, only for the built-in Slideshow
8. The Theme's Settings that sit above the Logo row (a `key` starting with `Logo`, or `before = "replaceLogo"`)
9. **Replace Main Menu Logo**, only if the Mod ships `<assetPrefix>_Menu_Logo.png`
10. **Hide Main Menu Logo**, always shown
11. **Hide Game Version**, always shown
12. **Logo Size**
13. **Transition Speed**, unless the Theme sets `transitionSpeed = false`
14. The Theme's other Settings
15. The **Reset to Theme Defaults** button

**Reset to Theme Defaults** takes a second press to confirm. It returns the active Theme's settings, the volumes and **Hide Main Menu Logo** to their defaults. The chosen Theme and the Music Widget's settings stay as they are.

Changing the Theme or the Music Source waits for **Accept**. A hint beside the button says so.

---

## Credits

A list of headed sections for the CREDITS tab. Headers and rows are plain text or translation keys.

From `GMT_Theme.lua`:

```lua
	credits = {
		{ header = "IGUI_GMT_CreditsCreatedBy", rows = { "ObnoxiouslyNoxious" } },
		{ header = "IGUI_GMT_CreditsMusic", rows = { "IGUI_GMT_CreditsMusicRemixes" } },
		{ header = "IGUI_GMT_CreditsSpecialThanks", rows = { "RedChili - PZSurvivorStudio" } },
	},
```


`creditsFooter` takes the same shape. Its entries are shown at the very bottom of the CREDITS tab, after MTF's own entry (for a disclaimer, for example):

```lua
creditsFooter = {
    { header = "IGUI_EMT_Disclaimer", rows = { "IGUI_EMT_DisclaimerText" } },
},
```

---

## Translations

Anything shown to Players (`name`, `credits`, `creditsFooter`, `label`, `labels`, Music `displayName`, Layout `name`) can be a translation key. Put the keys in `common/media/lua/shared/Translate/EN/IG_UI.json`:

```json
{
    "IGUI_EMT_Title": "Example Menu Theme",
    "IGUI_EMT_SkipIntro": "Skip Intro Sequence"
}
```

- Prefix every key with the Theme's own Abbreviation. Keys then cannot clash with another Mod's.
- Plain text also works but cannot be translated.
- For common words such as Close, Save or Cancel, prefer the game's own translation keys. The same goes for vanilla place names. Only fall back to the Theme's own keys.

---
