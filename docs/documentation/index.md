# **Documentation**

<div class="section-banner" markdown>

![Documentation Banner](https://i.obnox.dev/NoxDocsDocumentation)

</div>

This section is for Modders and Developers who want to build on top of or integrate into **ObnoxiouslyNoxious's** Project Zomboid Mods. 
Documentation is split into three Categories:

| Category |Purpose| Integration |
|:---|:---|:---|
| **Framework** | Provides the core structure for a Mod to build on, leaving its Author free to focus on content instead of recreating the foundation | Register the Mod with the Framework, then build within the structure it provides |
| **API** | Offers a set of functions that let one Mod use another Mod's features directly | Check the API is loaded, then call its functions from the Mod's own code |
| **Tools** | Standalone helpers that assist with Mod Development | Use the Tool independently, based on Development needs |

## Framework

<div class="grid cards" markdown>

-   ![Nox Core](../assets/img/cards/nox-core.png){ .card-thumb }
    **[Nox Core](nox-core.md)**
    <span class="pz-tag">B42</span><span class="pz-tag">Library</span>

    A utility library holding the shared UI, helper scripts and cross-Mod systems used by ObnoxiouslyNoxious' Mods.

-   ![Menu Theme Framework](../assets/img/cards/menu-theme-framework.png){ .card-thumb }
    **[Menu Theme Framework](menu-theme-framework/index.md)**
    <span class="pz-tag">B42</span><span class="pz-tag">Framework</span>

    The Framework for building Main Menu Themes with custom Audio, Images and Video. No Java and no manual installation.

</div>

## API

<div class="grid cards" markdown>

-   ![Dynamic Challenges API](../assets/img/cards/dynamic-challenges.png){ .card-thumb }
    **[Dynamic Challenges API](api/dynamic-challenges.md)**
    <span class="pz-tag">B42</span><span class="pz-tag">API</span>

    Allows other Mods to read Challenge progress and react to Challenge events.

-   ![NPC Tiles API](../assets/img/cards/npc-tiles.png){ .card-thumb }
    **[NPC Tiles API](api/npc-tiles.md)**
    <span class="pz-tag">B42</span><span class="pz-tag">API</span>

    Enables other Mods to place and manage persistent NPC Tiles from server-side code.

-   ![XP Ranks API](../assets/img/cards/xp-ranks.png){ .card-thumb }
    **[XP Ranks API](api/xp-ranks.md)**
    <span class="pz-tag">B42</span><span class="pz-tag">API</span>

    Lets other Mods award Rank XP, read Ranks and react to Rank Ups.

</div>

## Tools

<div class="grid cards" markdown>

-   ![Menu Theme Builder](../assets/img/cards/menu-theme-builder.png){ .card-thumb }
    **[Menu Theme Builder](menu-theme-builder/index.md)**
    <span class="pz-tag">B42</span><span class="pz-tag">Tool</span>

    Builds a complete Main Menu Theme for Menu Theme Framework from a set of forms, in the browser. No Lua to write.

-   ![Project Calcoid](../assets/img/cards/project-calcoid.png){ .card-thumb }
    **[Project Calcoid](tools/project-calcoid.md)**
    <span class="pz-tag">Tool</span>

    Converts Project Zomboid tile coordinates between absolute coordinates and WorldX, WorldY, PosX and PosY.

-   ![PZ Log Viewer](../assets/img/cards/pz-log-viewer.png){ .card-thumb }
    **[PZ Log Viewer](tools/pz-log-viewer.md)**
    <span class="pz-tag">Tool</span>

    Shows the client and server logs side by side, with errors, warnings and stack traces highlighted. Runs in the browser and reads the logs locally.

</div>
