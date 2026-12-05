# Mod ID Changes

Some Mods have a new Mod ID for 42.23. This page covers what changed for Mod IDs, which Mods are affected, how the change works and what Players, Server Owners or Modders need to do.

**Builds 42.19 to 42.22** keep using the old Mod ID. The new Mod ID applies to **42.23 and newer**. Both come from the same Workshop item.

---

## What Changed for Mod IDs

From 42.23 onwards, a Mod can only read and write files if its ID is valid under the new rules. An ID may only contain letters, numbers and single `_`, `.` or `-` characters between them. IDs that contain brackets, such as `[B42]AutoDrunk`, are no longer valid.

A Mod that has not been updated may show errors on 42.23. Some features or settings may not work or save correctly.

## Affected Mods

| Mod | ID on 42.19 to 42.22 | ID on 42.23+ | Status |
|:---|:---|:---|:---|
| Auto-Drink Revert | `[B42.19]AutoDrinkRevert` | `ObNoxAutoDrinkRevertB42` | Updated |
| Auto-Drink Expanded | `[B42]AutoDrinkExpanded` | `ObNoxAutoDrinkExpandedB42` | Updated |
| Auto-Drunk | `[B42]AutoDrunk` | `ObNoxAutoDrunkB42` | Updated |
| Sidebar Drawer | `[B42]SidebarDrawer` | `ObNoxSidebarDrawerB42` | Updated |
| NPC Tiles | `[B42]NPCTiles` | `ObNoxNPCTilesB42` | Yet to be Updated |
| Dynamic Challenges & Leaderboard | `[B42]DailyChallengeSystem` | `ObNoxDynamicChallengesB42` | Yet to be Updated |
| XP Ranks | `[B42]XPRanks` | `ObNoxXPRanksB42` | Yet to be Updated |



## How the Change Works

Each updated Mod carries a separate `mod.info` for each range of builds:

- **42.19 to 42.22** read the old ID.
- **42.23+** reads the new ID. It also tells the game the Mod's former ID through a setting called `renamedFromId`.

On 42.23 the game recognises the old ID as the same Mod:

- **Saves:** A save that lists the old ID loads the Mod. The save then records the new ID.
- **Servers:** A `Mods=` line that lists the old ID loads the Mod. The game rewrites that line with the new ID.
- **Other Mods:** A Mod with `require=` set to the old ID still loads. The 42.23 Mod screens do not recognise the old ID yet.
- **Settings:** Existing settings are read until the Mod saves new ones in its own folder. Progress stored in the save stays in the save.

Nothing extra appears in the Mod list. There is no second Mod to enable or remove.

!!! warning "A dependency shows red on 42.23?"
    1. Enable the renamed Mod yourself.
    2. Enable the Mod that needs it. Its dependency still shows red.
    3. Press **Accept** on the Mods screen.

    On the Load Order screen **Accept** is greyed out. Press **Back** instead. Do not press **Auto** because it removes both Mods from the list.

!!! question "Why does the Workshop page list only the old ID?"
    The old ID works on every build the Mod supports. On 42.19 to 42.22 it is the Mod's ID. On 42.23+ the game recognises it as the former name even though it is an invalid ID format. A 42.22 server does not know the new ID.

### Version Folder Structure

This is the approach used for Nox's Mods. It is not the only way to handle a Mod ID change. It is shared here for reference.

One Mod folder serves both ID formats. `common/` holds the content used by every build. Each version folder holds its own `mod.info`:

```
ExampleMod/
    common/
        media/
            lua/
                client/
                server/
                shared/
            textures/
    42/
        mod.info
        poster.png
        icon.png
    42.23/
        mod.info
        poster.png
        icon.png
```

`42/mod.info` keeps the old ID:

```ini
name=Example Mod
id=[B42]ExampleMod
versionMin=42.19.0
versionMax=42.22
```

`42.23/mod.info` gives the new ID and names the old one:

```ini
name=Example Mod
id=ExampleModB42
renamedFromId=[B42]ExampleMod
versionMin=42.23.0
```

Findings from testing:

- The game reads one version folder together with `common/`. A version folder does not inherit from another version folder.
- Another Mod that still uses the old ID, such as a helper Mod or a spare copy, takes priority for that ID. While one is installed, saves and settings do not move to the new ID.
- Missing `media/AnimSets` or `media/actiongroups` folders logged errors. In Nox's Mods each version folder and `common/` has both, each holding a small placeholder file.

## What You Need to Do

Update the Mod. No other steps are needed.

!!! warning "Back Up Before Moving to 42.23"
    Saves and server settings move to the new ID on 42.23. They can't be taken back to an older build afterwards. Copy these to a safe location first.

    !!! note "Singleplayer"
        Folder: `Zomboid\Saves\GameMode\SaveName`

    !!! note "Multiplayer"
        Folder: `Zomboid\Saves\Multiplayer\ServerName`

        File: `Zomboid\Server\ServerName.ini`

### Singleplayer

Load your save as usual.

For a new game, choose the Mod from the Mod list. It shows the same name on every build.

### Hosted and Dedicated Servers

1. Update the server and its Mods.
2. Leave the `WorkshopItems=` line as it is. The Workshop item has not changed.
3. Start the server. On 42.23 the `Mods=` line is rewritten with the new ID.

A new server on 42.19 to 42.22 uses the old ID in `Mods=`. A new server on 42.23+ can use either ID.

## For Mod Authors

If your Mod works with one of the Mods above:

1. **`require=`:** The old ID still loads on every build. On 42.23+ the Mod screens show it as a missing dependency. To avoid this, require the new ID in a `42.23/mod.info`. Your Mod's content then belongs in `common/`.
2. **Checking whether a Mod is enabled:** The active ID differs between builds. Accept both:

    ```lua
    local activeMods = getActivatedMods()
    for i = 0, activeMods:size() - 1 do
        local id = activeMods:get(i)
        if id == "[B42]NPCTiles" or id == "ObNoxNPCTilesB42" then
            return true
        end
    end
    return false
    ```

3. **`loadModAfter=`, `loadModBefore=` and `incompatible=`:** List both IDs. In testing on 42.23, these lines did not recognise an old ID.

---

## Troubleshooting

| Problem | Solution |
|:---|:---|
| Errors mentioning `Mod storage is unavailable` or `broken modid` | That Mod has not been updated yet or an old copy is still installed. Update it then restart. |
| A 42.23 save or server does not move to the new ID | Check for a second copy of the Mod under the old ID, such as a manual copy in `Zomboid\mods`. Remove it. |
| A server on 42.19 to 42.22 starts without the Mod | Use the old ID in `Mods=`. Those builds do not know the new ID. |
| The Mod is missing after going back from 42.23 | Restore the backup taken before moving to 42.23. |
