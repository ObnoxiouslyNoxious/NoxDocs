# 42.23 Changes

The 42.23 Pre-Release Build changes how Mods read and write files. This page covers what changed, how Nox's Mods handle it and what action is needed by Players, Server Owners or Modders.

**42.22.2 Stable** is not affected by these changes. The updated Mods work on both versions.

Some Mods also have a new Mod ID. See **[Mod ID Changes](mod-id.md)**.

---

## Shared Files and Nox Core

### What Changed for Files

Before 42.23, every Mod read and wrote its files in one common directory, `Zomboid\Lua`. Any Mod was able to create Folders or Files in this directory as any name. Any Mod could open or edit a file that another Mod had written.

From 42.23 onwards, each Mod gets its own folder:

- The folder belongs to the Mod whose code is doing the reading or writing and is named after its Mod ID in lower case.
- Files in `Zomboid\Lua` are no longer written to. They are only read until the Mod saves its own copy.

| | 42.22.2 Stable | 42.23 Pre-Release |
|:---|:---|:---|
| **`getFileWriter`** | Writes to `Zomboid\Lua` | Writes to `Zomboid\mod_storage\<modid>` |
| **`getFileReader`** | Reads from `Zomboid\Lua` | Reads from the Mod's own folder. If the file is not there, reads the old one in `Zomboid\Lua` |
| **`getModFileWriter`** | Available | Removed. `getModFileReader` remains |
| **Sharing a file between Mods** | Works | Each Mod only sees its own copy |

!!! info "Settings Carry Over"
    The game reads a Mod's old files until the Mod saves new ones in its own folder. This needs a valid Mod ID. Saved progress lives in the save itself.

### Which Mods Share Files

Many of ObnoxiouslyNoxious's Mods use shared Modules - the same code and the same settings file, built into several Mods. They are designed to be **"First Past the Post"**: one Mod owns the authoritative action, and any other relevant Mod passes its data to that Mod.

That works while every Mod reads and writes the same file. With a separate folder for each Mod, the settings would belong to whichever Mod happened to be in charge. Change which Mods are enabled and a different Mod can take over, with its own separate copy of those settings.

| Shared Module | Used By | What Is Shared |
|:---|:---|:---|
| Patch Notes | Most Mods | Auto-show mode, icon visibility and position, and which notes have been seen |
| Notifications | Dynamic Challenges & Leaderboard, XP Ranks, Livestock Traders | The on-screen position and scale of notifications |
| Auto-Drink settings window | Auto-Drink Revert, Auto-Drink Expanded, Auto-Drunk | Icon visibility and window position |

Without a fix, moving a window or changing a Patch Notes setting in one Mod would not carry across to the others.

### Nox Core

**[Nox Core](../documentation/nox-core.md)** (`ObNoxCoreB42`) is a small utility library holding shared UI settings, helper scripts and cross-Mod systems.

Nox Core is currently included inside Mods **and** uploaded as its own Workshop item until 31st March 2027.

!!! question "Why Was It Created?"
    The game loads only one copy of a Mod ID and gives it one storage folder. Every Mod that uses Nox Core reads and writes through that one folder, allowing settings to be shared again.

    The Patch Notes and Notification Modules now run from Nox Core. Mods move across as they are updated for 42.23.

!!! question "Why didn't you build this Core Mod earlier?"

    Because I didn't need to. The previous methods allowed me to do everything I needed. Doing it without a Core Mod was more work for me, but less work for Users, with nothing extra to subscribe to. From 42.23 onwards that is no longer the case. A Core Mod is now a necessity.

!!! question "Why not only a standalone upload? Why include it also in your Mods?"

    One of my core goals in Mod Development is not to cause regressions/break saves. Shipping Nox Core both inside Mods and on its own offers the least path to regression. When I update one of my Mods to require Nox Core, it comes included, keeping your Save or Server working without any action from the User.
    
    Updated Mods need Nox Core to load. Steam only offers a required item as an optional opt-in when subscribing, allowing Users to skip subscribing to it. Existing subscribers are not asked to download it and a server only downloads what is listed in `WorkshopItems=`. If Nox Core only existed on its own, an update to an existing Mod that adds Nox Core as a requirement could leave Saves and Servers without the Mod until someone added it by hand.

    The standalone Workshop item is the permanent home of Nox Core. The included copies are temporary and will be removed on or after **31st March 2027**. Once they are removed, there is one copy for me to maintain and no older copy inside another Mod can be loaded in its place.

!!! warning "Subscribe Before 31st March 2027"
    Nox Core is included as a sub-mod with Mods until on or after **31st March 2027**. Subscribe to the **Nox Core** Mod by then.

#### How You Get It

- It is included inside updated Mods and loads automatically. A Mod that requires another updated Mod gets it through that Mod.
- It is also its own Workshop item, listed as a required item on the pages of Mods that require it. Subscribing to it is recommended as soon as possible.
- Once it is removed from its included copies, Nox Core comes only from its own Workshop item.
- It appears in the Mod list as **[B42] Nox Core**.

!!! info "Having Both Is Safe"
    You can subscribe to Nox Core while using Mods that include it. The game loads only one copy, either from the Nox Core Workshop item or from one of those Mods. Nothing is loaded twice and your settings are loaded and saved the same either way.

    The Mod list may show Nox Core as coming from its own Workshop Item, or a Workshop Item that includes it. This is expected.

!!! warning "Server Owners: Before 31st March 2027"
    Add the Nox Core Workshop ID (`3850039665`) to your server's `WorkshopItems=` line, and `ObNoxCoreB42` to the `Mods=` line. A server without Nox Core after that date starts without the Mods that need it.

---

## Troubleshooting

| Problem | Solution |
|:---|:---|
| **[B42] Nox Core** appears in the Mod list | Expected. It is a small utility library used by updated Mods, and it loads automatically.
| A setting or window position was reset | Set it again once. |
| The server log says `required mod "..." not found`, but that Mod is listed | Something the Mod requires is missing. Check that Nox Core's Workshop ID is in `WorkshopItems=`. Players may join without a warning, with the Mod not active. |
| A Mod shows a red dependency in the Mod list | Subscribe to the Mod named in red. For `ObNoxCoreB42`, subscribe to Nox Core. |
