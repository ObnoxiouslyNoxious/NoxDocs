# **Nox Core**

<div class="mod-hero" markdown>

![Nox Core preview](../assets/img/mods/steam/nox-core/preview.gif){ .mod-icon }

[:fontawesome-brands-steam-symbol: Open Steam Workshop Page](https://steamcommunity.com/sharedfiles/filedetails/?id=3850039665){ .md-button .md-button--primary target="_blank" }

![Nox Core badge](../assets/img/mods/steam/nox-core/badge.svg){ .mod-badge .off-glb }

</div>

## Overview

Nox Core is a small utility library holding shared UI settings, helper scripts and cross-Mod systems used by ObnoxiouslyNoxious' Mods. On its own it adds no gameplay.

!!! tip "Looking For The Details?"
    See the [Nox Core Documentation](../documentation/nox-core.md) for each system, saved files and troubleshooting.

!!! question "Wondering Why This Was Made?"
    See the [42.23 Changes Guide](../guides/nox-core.md) for a full explanation.

## Features

- **Shared Patch Notes:** One window and icon listing every supported Mod you have enabled
- **Shared Notifications:** One notification style, position and scale
- **Shared Storage:** Common settings kept in one place on both 42.22.2 and 42.23
- **Shared Text and Graphics:** The Translations and Textures these systems use
- Translations for all supported Project Zomboid languages

## Installation

Nox Core is currently included inside the Mods that need it, and is also its own Workshop item.

!!! warning "Subscribe Before 31st March 2027"
    The included copies are removed on or after **31st March 2027**. Subscribe to the **Nox Core** Mod by then.

**Singleplayer:** Subscribe to Nox Core on the Steam Workshop. A Mod that requires it enables it for you.

**Multiplayer (Hosted & Dedicated):** Before **31st March 2027**, add the lines below to your Server's `.ini` file, alongside your other Mods.

```ini
WorkshopItems=3850039665
Mods=ObNoxCoreB42
```

## Mod Identifiers

| Item | Value |
|:---|:---|
| Workshop ID | `3850039665` |
| Mod ID | `ObNoxCoreB42` |

## Compatibility

| Build |  SP | Hosted MP | Dedicated MP |
|:---:|:---:|:---:|:---:|
| 42.x | ✅ | ✅ | ✅ |
| 41 | ❌ | ❌ | ❌ |

!!! success "Is it safe to add to existing Saves?"

    Yes. It adds no items or world content. Mods that require Nox Core won't load without it, so keep it while you use them.

## FAQ / Troubleshooting

!!! question "Does it do anything on its own?"

    Not much. It adds no items or gameplay. Enabled by itself, you'll only see the Patch Notes icon with Nox Core's own notes. Its systems come into use with the Mods that include or require it.

!!! question "Can I use Nox Core in my own Mod?"

    Nox Core is built for my own Mods and isn't offered as a public API. Its internals may change at any point.

!!! question "Why didn't you build this Core Mod earlier?"

    The answer is in the [42.23 Changes Guide](../guides/nox-core.md#nox-core).

## Credits

- **Translations:** Nycotex (IT) and ifrit_47 (ES_CL).
