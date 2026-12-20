# Nox Core

Nox Core (`ObNoxCoreB42`) is a small utility library holding shared UI settings, helper scripts and cross-Mod systems used by ObnoxiouslyNoxious' Mods. On its own it adds no gameplay.

[:fontawesome-brands-steam-symbol: Open Steam Workshop Page](https://steamcommunity.com/sharedfiles/filedetails/?id=3850039665){ .md-button .md-button--primary target="_blank" }

---

## What It Provides

| System | What It Does |
|:---|:---|
| **Patch Notes** | One Patch Notes window and icon that lists every supported Mod you have enabled |
| **Notifications** | One on-screen notification style, position and scale for the Mods that show notifications |
| **Auto-Drink Window** | The icon and window position shared by the Auto-Drink Mods |
| **Shared Storage** | One place for the settings these Mods share, on both 42.22.2 and 42.23 |
| **Shared Text and Graphics** | The Translations and Textures these systems use |

---

## Patch Notes

Supported Mods share one Patch Notes icon and window. Each Mod has its own entry, and unread updates are marked. The same information is available in game from the Help button.

### Controls

| Icon | Meaning |
|:---:|:---|
| ![Patch Notes icon](../assets/img/nox-core/closed.png){ .off-glb width="40" } | Opens the Patch Notes window |
| ![Patch Notes icon with alert](../assets/img/nox-core/alert.png){ .off-glb width="40" } | An enabled Mod has had an update and you have not viewed its Patch Notes yet |
| ![Close icon](../assets/img/nox-core/close.png){ .off-glb width="40" } | Closes the Patch Notes window |
| ![Help icon](../assets/img/nox-core/help.png){ .off-glb width="40" } | Opens the Help section, with the F.A.Q and Credits |
| ![Close Help icon](../assets/img/nox-core/help-close.png){ .off-glb width="40" } | Closes the Help section and returns you to the Patch Notes |

### Pop-Up Visibility

The icon in the bottom-left corner of the window controls when it opens by itself. Click it to cycle between the three modes.

| Icon | Mode | Behaviour |
|:---:|:---:|:---|
| ![Auto](../assets/img/nox-core/auto.png){ .off-glb width="40" } | **Auto** | Opens only when a Mod has had an update since you last viewed its Patch Notes |
| ![On](../assets/img/nox-core/on.png){ .off-glb width="40" } | **On** | Always opens, even when no Mod has had an update |
| ![Off](../assets/img/nox-core/off.png){ .off-glb width="40" } | **Off** | Never opens. Use the Patch Notes icon to view it |

Until you choose a mode, these defaults apply:

| Where | Default |
|:---|:---:|
| Main Menu | **Auto** |
| Singleplayer, in game | **Off** |
| Multiplayer, in game: Players | **Off** |
| Multiplayer, in game: Admins and Host | **Auto** |

A mode you choose replaces all of these defaults.

### Icon Visibility

The arrow in the top-left corner of the window controls whether the Patch Notes icon is shown on screen. It does not change Pop-Up Visibility.

| Arrow | State | Behaviour |
|:---:|:---:|:---|
| :material-arrow-collapse-left: | **Shown** | The icon is always visible in the top-right corner. Click the arrow to hide it |
| :material-arrow-collapse-right: | **Hidden** | The icon fades in when you move the mouse near its place in the top-right corner. Click the arrow to show it |

### Bug Reports and Feedback

The Help section has these links:

| Icon | Opens |
|:---:|:---|
| ![Website](../assets/img/nox-core/bug.png){ .off-glb width="40" } | The [Bug Report page](https://obnox.dev/#bug-reports) on the Website |
| ![Discord](../assets/img/nox-core/discord.png){ .off-glb width="40" } | The [Discord Server](https://obnox.dev/discord) |
| ![Steam Workshop](../assets/img/nox-core/steam.png){ .off-glb width="40" } | The [Steam Workshop page](https://steamcommunity.com/id/ObnoxiouslyNoxious/myworkshopfiles/?p=1&numperpage=30) |

---

## Notifications

Mods that use shared notifications show them in the same place and allow multiple Mods to 'queue' notifications, instead of multiple notifications overlapping or overwriting each other.

- **Move:** Drag a notification.
- **Scale and Reset:** Right-click a notification to change its **Scale** or reset its **Position**.

The position and scale are saved once and apply to every Mod that uses them.

---

## Installation

Nox Core is currently included inside the Mods that need it, and is also its own Workshop item. Either way, it loads automatically with a Mod that requires it.

!!! warning "Subscribe Before 31st March 2027"
    The included copies are removed on or after **31st March 2027**. Subscribe to the **Nox Core** Mod by then.

!!! info "Having Both Is Safe"
    You can subscribe to Nox Core while using Mods that include it. The game loads only one copy, either from the Nox Core Workshop item or from one of those Mods. Nothing is loaded twice and your settings are loaded and saved the same either way.

### Singleplayer

Subscribe to Nox Core on the Steam Workshop. A Mod that requires it enables it for you.

### Hosted and Dedicated Servers

Before **31st March 2027**, add both lines to your server's `.ini` file, alongside your other Mods:

- **`WorkshopItems=`** `3850039665`
- **`Mods=`** `ObNoxCoreB42`

---

## Saved Files

| File | Holds |
|:---|:---|
| `PatchNotes\ObNoxPatchNotes.txt` | Patch Notes settings and which notes have been seen |
| `Notifications\ObNoxToastPos.txt` | Notification position and scale |
| `AutoDrink\AutoDrinkIcon.txt` | Auto-Drink icon position and size |
| `AutoDrink\AutoDrinkWindow.txt` | Auto-Drink window position |

- **42.22.2 Stable:** `Zomboid\Lua`. The Patch Notes and Notification files sit directly in it, without their folder.
- **42.23 Pre-Release:** `Zomboid\mod_storage\obnoxcoreb42`. Existing files in `Zomboid\Lua` are read until Nox Core saves its own.

---

## FAQ

!!! question "Does it do anything on its own?"

    Not much. It adds no items or gameplay. Enabled by itself, you'll only see the Patch Notes icon with Nox Core's own notes. Its systems come into use with the Mods that include or require it.

!!! question "Is it safe to add to existing Saves?"

    **Yes.** It adds no items or world content. Mods that require Nox Core won't load without it, so keep it while you use them.

!!! question "Can I use Nox Core in my own Mod?"

    Nox Core is built for my own Mods and isn't offered as a public API. Its internals may change at any point.

!!! question "Why didn't you build this Core Mod earlier?"

    The answer is in the [42.23 Changes Guide](../guides/nox-core.md#nox-core).

---

## Troubleshooting

| Problem | Solution |
|:---|:---|
| **[B42] Nox Core** appears in the Mod list | Expected. It loads with the Mods that need it. |
| The Mod list shows it coming from another Mod | Expected. That Mod includes a copy. |
| **[B42] Nox Core** is not ticked in the Mod list, but its Patch Notes show | Expected if the Mod that needs it was enabled before it required Nox Core. The game still loads it. Disabling and re-enabling that Mod ticks it. |
| A Mod shows a red `ObNoxCoreB42` dependency | Subscribe to Nox Core. |
| The server log says `required mod "..." not found`, but that Mod is listed | Check that Nox Core's Workshop ID is in `WorkshopItems=`. |

For why Nox Core was made and what changed in 42.23, see [42.23 Changes](../guides/nox-core.md).
