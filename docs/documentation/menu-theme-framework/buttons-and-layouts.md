# Buttons and Layouts

## Buttons and Layouts

MTF owns the vanilla Main Menu Buttons. The Theme chooses **which Layouts to offer**. MTF handles the sizes, scrolling, hit boxes, hover and focus, the d-pad and mouse wheel. It also handles Buttons that other Mods add late.

---

## Layout Presets

```lua
layouts = {
    { id = "rail",  name = "IGUI_X_LayoutRail",  preset = "keep" },
    { id = "strip", name = "IGUI_X_LayoutStrip", preset = "strip" },
},
defaultLayout = "rail",
```

With **two or more** Layouts, the Menu Theme Settings window gets a **Button Layout** choice. `defaultLayout` is the one used until the Player picks; without it, the first Layout in the list is the default. With no `layouts` at all, the vanilla list is left alone.

| Field | Meaning |
|:---|:---|
| `id` | Unique key for the Layout (saved in the Player's Settings) |
| `name` | Display name, plain text or a translation key. Defaults to the `id` |
| `preset` | One of the presets below. Defaults to `"keep"`. An unknown preset prints a warning and uses `"keep"` |
| `layout` | Instead of a preset, a `function(ctx, buttons)` written by the Theme to place the Buttons itself |
| `cardWidth` | `cards` preset only: design width of one Card (overrides `cards.geometry.baseW`) |
| `cardOrientation` | `cards` preset only: `"vertical"` for a column on the left. Anything else is the horizontal row |
| `alignY` | `function(ctx)` returning a screen y. On a `keep` Layout the vanilla list moves, as a whole, up or down until the vertical centre of its middle visible Button sits at that y. On a vertical `cards` Layout the column of Cards is centred on that y. Return `nil` to leave things where they are. The list is never pushed past the bottom of the screen |
| `alignX` | `keep` Layout: `function(ctx)` returning the x of the list's left edge (where the Button text starts). Never left of the screen edge |
| `offsetX` | `keep` Layout: a number of pixels at 1080p added to `alignX` (positive moves the list right). Only used with `alignX` |
| `shiftY` | `keep` Layout: `function(ctx)` returning a number of pixels to move the vanilla list up (negative) or down from where vanilla puts it. Ignored when `alignY` is set |
| `carouselAlign` | `carousel` preset only: `"centre"` centres the row on the screen width. The default is bottom left, beside the options icon |
| `carouselBar` | `carousel` preset only: `true` draws the Strip bar behind the row, only as wide as the row needs |
| `underLogo` | `cards` preset only: `false` lets a vertical column start at the top margin instead of staying below the Logo, for a Theme whose Logo is centred |

### Presets

| Preset | Result |
|:---|:---|
| `"keep"` | The vanilla list, left as the game draws it |
| `"strip"` | A bar along the bottom with the options as text in a row |
| `"carousel"` | One option shown at a time, with arrows either side |
| `"cards"` | Graphic Cards. A horizontal row by default, a vertical column with `cardOrientation = "vertical"` |

GTA Menu Theme offers all four, with two further `keep` Layouts (Raised and Stacked) and two flavours of Cards:

From `GMT_Theme.lua`:

```lua
	layouts = {
		{ id = "rail", name = "IGUI_GMT_LayoutRail", preset = "keep", alignY = GMT_RailCentreY },
		{ id = "raised", name = "IGUI_GMT_LayoutRaised", preset = "keep", alignY = GMT_RaisedCentreY },
		{ id = "left", name = "IGUI_GMT_LayoutLeft", preset = "keep", alignY = GMT_LeftCentreY, alignX = GMT_LeftX },
		{ id = "strip", name = "IGUI_GMT_LayoutStrip", preset = "strip" },
		{ id = "carousel", name = "IGUI_GMT_LayoutCarousel", preset = "carousel" },
		{ id = "cards_wide", name = "IGUI_GMT_LayoutCardsWide", preset = "cards", cardWidth = 1228 },
		{ id = "cards_vertical", name = "IGUI_GMT_LayoutCardsVertical", preset = "cards", cardOrientation = "vertical" },
	},
```


In the `rail` Layout above, `alignY` is `GMT_RailCentreY`, a function GTA Menu Theme defines. It returns the vertical centre the list should sit on (a little below the middle of the window), or `nil` when the window is not close to 16:9. `nil` leaves the list where vanilla puts it.

### The Raised Layout

Raised is the vanilla list moved up so that its middle sits at the middle of the screen. It is a `keep` Layout with an `alignY`:

```lua
{ id = "raised", name = "Raised", preset = "keep", alignY = function(ctx) return ctx.height / 2 end },
```

MTF keeps the list below the Logo, and scrolls it when it cannot fit.

### The Stacked Layout

The `left` Layout above is a Stacked list: a `keep` Layout that moves the vanilla list beside the Menu Theme Settings button, level with the middle of the screen. It combines `alignY` and `alignX`. `MenuThemeFramework.optionsButtonRect()` returns `{ x, y, w, h }` for the Settings button as it is on screen right now, or `nil` when there is no Main Menu. A Layout uses it to line up with the button.

From `GMT_Theme.lua`:

```lua
local function GMT_LeftCentreY(ctx)
	return ctx.height / 2
end

local function GMT_LeftX(ctx)
	local icon = MenuThemeFramework.optionsButtonRect and MenuThemeFramework.optionsButtonRect()
	if icon then
		local theme = MenuThemeFramework.theme
		local pad = theme and type(theme.menu) == "table" and theme.menu.listHighlightPad
		return icon.x + (type(pad) == "number" and pad or 6)
	end
	return nil
end
```

`GMT_LeftX` adds the Theme's `listHighlightPad` to the Settings button's left edge. The hover box then lines up with the button and the text sits inside it. Returning `nil` leaves the list where vanilla puts it.

### Placing the Buttons

A Layout function runs when the Layout is first applied and again whenever a Mod adds, removes, shows or hides a Main Menu Button. Players can also hide Buttons themselves in the Menu Theme Settings window (UI tab, see [Settings and Translations](settings-and-translations.md#the-menu-theme-settings-window)); a hidden Button is left out of the list. Use:

```lua
ctx.menu.buttons()                 -- list of { element, id, group = "play"/"system"/"mods", visible }
ctx.menu.moveButton(element, x, y) -- move one button label (the original position is restored on a layout change)
ctx.menu.layoutId()                -- the active layout id
ctx.menu.restoreButtons()          -- put every moved button back where vanilla placed it
```

`hooks.onLayoutChange(ctx, layoutId)` fires when the Layout is first applied to a Main Menu and whenever the choice changes.

### Telling MTF Where the Art Ends

The Strip is centred halfway between the bottom of the Theme's art and the bottom of the screen. Report where the art ends every frame it is laid out:

```lua
ctx.menu.setArtBottom(y)          -- screen y where the art ends
ctx.menu.freeRect()               -- { x, y, w, h } of the screen area not covered by the buttons, or nil
```

`freeRect()` is how a Theme fits a Graphic or a frame into the space the Buttons leave over (GMT fits its frame to the right of the vertical Cards with it).

---

## Highlights

The hover highlight of the vanilla list, the Strip and the Carousel can use the Theme's caption art instead of vanilla's grey box. Set these in `menu`:

| Field | Usage |
|:---|:---|
| `listHighlight` | `"caption"`: the vanilla list's hover highlight is the painted caption bar (`media/ui/cards/captions/<Prefix>_Caption.png`). `"white"`: a solid white box, like the Strip and the Carousel, with the text turning black |
| `stripHighlight` | `"caption"`: the Strip's and the Carousel's hover highlight is the painted caption bar, with the text left as it is |
| `listHighlightTint` | `{ r, g, b }`: tint of the caption art when used as a highlight |
| `listHighlightPad` | Pixels, making the highlight the longest Button text plus this much on each side instead of vanilla's box |
| `highlightColor` | `{ r, g, b, a }`, each 0 to 1: the colour and opacity of the hover box of the `"white"` highlight, the Strip and the Carousel. Default: white. The text turns black only on a light box |
| `highlightBackedFonts` | `false` draws no hover box under a font with its own backing. Its label still swaps to black on white |
| `textColor` | `{ r, g, b }`, each 0 to 1: the colour of the Button text in the vanilla list, the Strip, the Carousel and the Cards. It is multiplied into the colour each place already uses |
| `textColorInverted` | `{ r, g, b }`: the colour the text turns on a hover box that inverts it. Default: black |

---

## The Button Font

A Theme ships its own Button Fonts as bitmap font files in its own Mod. MTF draws them itself, which keeps a font from colliding with another Theme's. List them in `menu.fonts`:

From `GMT_Theme.lua`:

```lua
		fonts = {
			{ id = "inter", name = "IGUI_GMT_FontInter", fnt = "media/fonts/GMT/GMT_Inter.fnt" },
			{ id = "barlow", name = "IGUI_GMT_FontBarlow", fnt = "media/fonts/GMT/GMT_Barlow.fnt" },
		},
		defaultFont = "barlow",
		fontSetting = "MenuFont",
```

| Field | Usage |
|:---|:---|
| `fonts` | One entry per font: an `id`, a `name` (plain text or a translation key, shown to the Player) and the `fnt` file |
| `defaultFont` | The `id` of the font used until the Player chooses. Without it, the first font in the list |
| `fontSetting` | Optional. The `key` of an older Setting of the Theme whose saved value (a font `id`, or `"vanilla"`) is still honoured. A Player keeps a choice made before MTF drew the fonts |

The Menu Theme Settings window gets a **Button Font** choice on the Display tab. It lists the fonts of **every** installed Theme, plus the base game's own font. A Player can use one Theme's font in another. Name each file after the Theme (`GMT_Inter.fnt` with its atlas `GMT_Inter_0.png` in the same folder). The Player's Font Size picks the matching copy from `media/fonts/<Prefix>/1x` to `4x` when the Theme ships them. Otherwise it uses the file in `media/fonts/<Prefix>/` itself.

!!! note "The Older Method"
    `menu.buttonFont` (with `menu.buttonFontCheck`) still works. It fills one of the base game's two font slots, `MainMenu1` and `MainMenu2`, with files named `mainfont.fnt` and `mainfont2.fnt` in `media/fonts/EN/`. Those names are fixed and cannot be prefixed. Two Themes shipping them collide, whichever is active. MTF falls back to the base game's font for the Theme that lost. New Themes should use `fonts`. See [Files MTF Finds by Name](reference.md#files-mtf-finds-by-name).

### Fonts with Their Own Backing

A font can draw a strip behind each label, like a label maker tape. Add one line to its `.fnt` file, with values in the font's own pixels:

```
backing top=2 bottom=30 pad=6
```

The label turns black on white when hovered. The Strip draws no bar behind such a font unless `strip.keepBar` is `true`.

### Forcing a Font

`menu.fontOverride` is a `function(ctx)` that returns the `id` of one of the Theme's fonts, or `nil`. While it returns an `id`, that font is used whatever the Player chose, and the **Button Font** choice is hidden. For example, to force a font on the Cards Layouts:

```lua
fontOverride = function(ctx)
    if ctx.menu.layoutId() == "cards_wide" then return "label" end
    return nil
end,
```

### Making a Font from a .ttf or .otf File

Build 42 draws text with bitmap fonts. A bitmap font is a `.fnt` file (the glyph positions, in the AngelCode text format) and a PNG atlas (the glyphs). The game cannot load a `.ttf` or `.otf` directly. Convert it first.

1. Open a free bitmap font generator that exports the AngelCode format with PNG output, such as [SnowB Bitmap Font](https://snowb.org/) (in the browser) or [AngelCode BMFont](https://www.angelcode.com/products/bmfont/). Choose the text `.fnt` format.
2. Load the font file and generate the glyph atlas. Check that the `.fnt` opens as plain text and starts with lines such as `info face=...`.
3. Name the files after the Theme, for example `EMT_Inter.fnt` and `EMT_Inter_0.png`. The atlas name must match the `page file=` line inside the `.fnt`.
4. Generate five sizes, one for each Font Size option in the game's Settings. Place the smallest in `media/fonts/EMT/` and the others in `media/fonts/EMT/1x`, `2x`, `3x` and `4x`, each with the same file names.
5. List the font in `menu.fonts` with its `id`, `name` and `fnt` path.
6. Include the font's licence text in the Mod. Open fonts such as the SIL Open Font License ones need it shipped alongside.

The Menu Theme Template ships two fonts set up this way (Pixelify Sans and Germania One), offered in the Button Font choice.

---

## Holding the Menu for an Intro

With `menu = { holdUntilReady = true }`, the vanilla Buttons panel and the Theme's Logo stay hidden from the first frame until the Theme releases them. Release both when the intro is done, or the Player has no Main Menu.

```lua
ctx.menu.releaseLogo(1000)     -- show the logo, fading in over 1000 ms
ctx.menu.releaseButtons()      -- show the vanilla buttons (and the options button)
ctx.menu.panelBounds()         -- x, y, w, h of the buttons panel, or nil
ctx.menu.logoReleased()        -- booleans, for the Theme's own state
ctx.menu.buttonsReleased()
```

Release before anything that can fail (such as loading an Image that might be missing). A mistake then can never leave the Main Menu hidden. This is how GTA Menu Theme decides when its Buttons may show:

From `GMT_MainMenuSlideshow.lua`:

```lua
local function tryShowMenuButtons(mainScreen, now)
    if menuButtonsReleased or not currentCtx or not isRootTitleMenu(mainScreen) then
        return
    end
    if not menuButtonsReadyMs then
        menuButtonsReadyMs = now
    end
    if now - menuButtonsReadyMs >= (GMT_Config.MENU_BUTTON_DELAY_MS or 0) then
        menuButtonsReleased = true
        currentCtx.menu.releaseButtons()
    end
end
```


### Once per Launch

Many intros should play on a fresh launch but not each time the Player quits a game back to the Main Menu. A quit to the Main Menu rebuilds Lua, wiping anything kept in memory. MTF keeps a marker in a file instead.

```lua
if ctx.boot.isFirstMenuThisLaunch() then
    ctx.boot.markShown()
    -- start the intro here
end
```

Call `isFirstMenuThisLaunch()` once at the start and store the answer. Do not call it every frame, as it reads a file.

### Detecting a New Menu

Every time the Player returns to the Main Menu there is a new MainScreen. Compare `ctx.screen` with the one seen last to restart per-visit state:

```lua
local run = nil
local function renderBackground(ctx)
    if not run or run.screen ~= ctx.screen then
        run = { screen = ctx.screen, startMs = ctx.now }
    end
    local elapsed = ctx.now - run.startMs
    -- ...
end
```

---

## Menu Holding versus Reveal Style

`holdUntilReady` is a mechanism, with the Theme deciding **when** to release. How the Buttons then appear (fade, slide) is style. See [Logo and Reveal](cards-and-styling.md#logo-and-reveal).

---

## Other Menu Helpers

```lua
ctx.menu.setVersionLineHidden(true)   -- hide the "Version 42.x" line at the bottom of the title screen
```

The click on that line (which copies the git revision) is removed along with its text. It is safe to call every frame and affects the title screen only. Players can also hide the line themselves with **Hide Game Version** in the Menu Theme Settings window.

```lua
ctx.menu.listCrowded()                -- true when the vanilla list is too tall to sit under the Logo
```

`listCrowded()` returns `true` at 1080p or lower, in a plain `keep` Layout, when the Player's Font Size is large enough for the vanilla list to run into the Logo. A Theme can use it to move the Logo out of the way. GTA Menu Theme does this in its `logo.place` function, moving the Logo to the top-right corner.

---
