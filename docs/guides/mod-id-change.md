# Mod ID Change (42.23)

The rules for Mod IDs are now stricter in the 42.23 Pre-Release Build, and some Mod IDs are no longer valid to read or write files from 42.23 onwards. Affected Mods are updated with a new Mod ID. Existing saves and servers continue to load the Mod while they move over to the new Mod ID because the Legacy Mod ID stays as a small extra Mod helper.

This page explains what changed, which Mods are affected and what action is needed by Players, Server Owners or Modders.

---

## What Changed

From 42.23 onwards, a Mod can only read and write files if its ID is valid under the new rules. An ID may only contain letters, numbers and single `_`, `.` or `-` characters between them. IDs that contain brackets, such as `[B42]AutoDrunk`, are no longer valid.

- **42.22.2 Stable:** Not affected by this change. The updated Mods work on both versions.
- **42.23 Pre-Release:** If you have opted in to 42.23 Pre-Release, a Mod that has not been updated may show errors, and some features or settings may not work or save correctly.

!!! info "Nothing Is Lost"
    Settings and saved progress are kept. The new Mod ID reads the files the Legacy Mod ID left behind and saves its own copy from then. Saved progress lives in the save itself and does not depend on the Mod ID.

---

## Affected Mods

| Mod | Legacy Mod ID | New Mod ID | Status |
|:---|:---|:---|:---|
| Auto-Drink Revert | `[B42.19]AutoDrinkRevert` | `ObNoxAutoDrinkRevertB42` | Yet to be Updated |
| Auto-Drink Expanded | `[B42]AutoDrinkExpanded` | `ObNoxAutoDrinkExpandedB42` | Yet to be Updated |
| Auto-Drunk | `[B42]AutoDrunk` | `ObNoxAutoDrunkB42` | Yet to be Updated |
| NPC Tiles | `[B42]NPCTiles` | `ObNoxNPCTilesB42` | Yet to be Updated |
| Dynamic Challenges & Leaderboard | `[B42]DailyChallengeSystem` | `ObNoxDynamicChallengesB42` | Yet to be Updated |
| XP Ranks | `[B42]XPRanks` | `ObNoxXPRanksB42` | Yet to be Updated |
| Sidebar Drawer | `[B42]SidebarDrawer` | `ObNoxSidebarDrawerB42` | Yet to be Updated |

The three Auto-Drink Mods share files and are updated together. Keep all three on the same version.

NPC Tiles, Dynamic Challenges and XP Ranks detect each other and are updated together/in sync.

---

## The "(Legacy Mod ID)" Mod

Each updated Mod ships with a second small Mod that has a **(Legacy Mod ID)** suffix.

- It has no content. It keeps the Legacy Mod ID alive and loads the new Mod. It is used for migration and to ensure the Mod is not prevented from loading.
- Both Mods (the Legacy Mod ID and the new Mod ID) appear in the Mod list and in the in-game Mod list (Pause Menu > Mods). This is expected.
- Saves and Servers that use the Legacy Mod ID continue to load the Mod.
- Mods that require the Legacy Mod ID continue to load it without errors.
- Legacy Mod IDs are removed on or after **31st March 2027**. Switch to the new ID before then - Instructions are below.

---

## What You Need to Do

Update the Mod and nothing else is required straight away. Saves and servers use the Legacy Mod ID for a one time migration. Keeping the Legacy Mod ID active alongside the new Mod ID is safe. Enabling/adding the new Mod ID and disabling/removing the Legacy Mod ID is recommended before the Legacy Mod ID is removed on or after **31st March 2027**.

!!! warning "Back Up First"
    It is recommended to copy these Folders & Files to a safe location. If you encounter any regressions or issues, you can paste your backups into their location and try again.

    !!! note "Singleplayer:"
        Folder: `Zomboid\Saves\GameMode\SaveName`
    
    !!! note "Multiplayer:" 
        Folder: `Zomboid\Saves\Multiplayer\ServerName`

        File: `Zomboid\Server\ServerName.ini`

### Singleplayer

1. Open the save's Mod list from the **Load Game** screen > Choose Mods.
2. Enable the Mod's new ID, if it is not already.
3. Disable the Mod called **'Mod Name (Legacy Mod ID)'**.
4. Load the save. The save remembers the new list.

A new game needs no extra steps. Choose the new Mod, do not enable the Legacy Mod ID.

### Hosted and Dedicated Servers

1. Stop the server (for a Hosted game, close the game).
2. In the `Mods=` line, replace the Legacy Mod ID with the new Mod ID.
3. Leave the `WorkshopItems=` line as it is. The Workshop item is the same and has not and will not change.
4. Start the server. Players update the Mod and join as before.

A server that still lists only the Legacy Mod ID continues to load the Mod because the Legacy Mod ID requires the new Mod ID and loads it automatically.

!!! note "A Mod Cannot Be Disabled While Another Mod Needs It"
    If another Mod you use requires the Legacy Mod ID, disabling the Legacy Mod ID disables that Mod too. Keep the Legacy Mod ID enabled until that Mod is updated. Livestock Traders requires the NPC Tiles Legacy Mod ID until it is updated alongside NPC Tiles.

!!! warning "Check the Mod ID Spelling"
    A server logs a warning and starts without the Mod when a listed Mod ID is not found. If a Mod is missing after the change, check that the new ID in `Mods=` is spelled exactly as in the table above.

---

## For Mod Authors

If your Mod depends on one of the Mods above:

1. **`require=`:** `require=[B42]NPCTiles` is still accepted until the Legacy Mod ID is removed. Change your **`require=`** line to the new ID before **31st March 2027**.
2. **Checking whether a Mod is enabled:** A player who enables only the new ID does not have the Legacy Mod ID active. Accept both IDs, for example:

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

3. **`loadModAfter=`:** List both IDs.
4. **Your own Mod ID:** If your Mod ID contains brackets, 42.23 blocks its file access. A new ID plus a legacy-ID stub is one way to handle it. The stub is a second Mod in the same Workshop item, next to the real Mod. It needs only these files and folders:

    ```
    <StubFolder>/
        common/
            .gitkeep
        mod.info
        42/
            mod.info
    ```

    - **`mod.info` and `42/mod.info`:** Ship both, with the same contents, like the real Mod. Give them the legacy `id=`, a `name=` that marks it as the Legacy Mod ID, and `require=<new ID>`. Keep `versionMin` the same as the real Mod's.
    - **`common/`:** Keep the folder, even though it has nothing to load.
    - **No Lua, media or poster files.** The stub only keeps the Legacy Mod ID alive and loads the real Mod.
    - **Keep the empty folder from being pruned.** Steam and git can both drop an empty folder. Add a `.gitkeep` file or a small `.txt` file in `common/` to avoid potential pruning.

    ```ini
    name=<Mod name> (Legacy Mod ID)
    id=[B42]ExampleMod
    description=Legacy Mod ID for Example Mod. Lets older saves and servers continue to load the Mod. Please switch to the new ID.
    versionMin=42.19.0
    require=ObNoxExampleModB42
    ```

    Saves and servers that use the Legacy Mod ID continue to load the Mod.

---

## Troubleshooting

| Problem | Solution |
|:---|:---|
| The Mod appears twice in the Mod list | Expected. One is the Mod and one is the **(Legacy Mod ID)** Mod. |
| A setting or window position was reset | Set it again once. It is saved under the new ID. |
| Errors mentioning `Mod storage is unavailable` or `broken modid` | The Mod has not been updated yet, or an old copy is still loaded. Update the Mod and restart. |
| A server starts without the Mod | Check `Mods=` for the exact new ID and that the Workshop item is still listed. |
| I disabled the Legacy Mod ID and another Mod turned off | That Mod requires the Legacy Mod ID. Re-enable the Legacy Mod ID until it is updated. |
