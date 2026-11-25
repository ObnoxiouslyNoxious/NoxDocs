# Project Calcoid

Project Calcoid is a browser tool that converts Project Zomboid tile coordinates between absolute coordinates and the WorldX, WorldY, PosX and PosY format.

[:material-open-in-new: Open Project Calcoid](https://obnoxiouslynoxious.github.io/ProjectCalcoid){ .md-button .md-button--primary target="_blank" }

---

## Introduction

Mods and map tools write the same tile in two ways. Spawn point files such as `spawnpoints.lua` use WorldX, WorldY, PosX and PosY, while the map and the in-game debug tools show absolute X and Y. Project Calcoid converts either form to the other and gives a line that can be pasted straight into a file.

The tool runs in the browser. Nothing is sent anywhere.

---

## How Coordinates Work

The world is divided into square cells of 300 by 300 tiles. An absolute coordinate counts tiles from the world origin. The cell format names the cell and the position inside it.

| Name | Meaning |
|:---|:---|
| **Absolute X** (`TileX`) | The tile's X coordinate from the world origin |
| **Absolute Y** (`TileY`) | The tile's Y coordinate from the world origin |
| **WorldX** | The cell's X index. Absolute X divided by 300, rounded down |
| **WorldY** | The cell's Y index. Absolute Y divided by 300, rounded down |
| **PosX** | The tile's X position inside its cell, from 0 to 299 |
| **PosY** | The tile's Y position inside its cell, from 0 to 299 |
| **Z** | The floor. `0` is ground level |

For example, the tile at absolute `8743, 1231` is in cell `29, 4`, at position `43, 31` inside it.

```text
8743 / 300 = 29, remainder 43
1231 / 300 = 4,  remainder 31
```

---

## Absolute to World

Enter **Absolute X (TileX)** and **Absolute Y (TileY)**. **Z / Floor** is optional. Press **Convert**. The result shows WorldX, WorldY, PosX, PosY and PosZ, with a line in `spawnpoints.lua` format and a **Copy** button.

```lua
{ worldX=29, worldY=4, posX=43, posY=31 },
```

`posZ` is added to the line only when Z is a number other than `0`.

**Quick Parse** fills the fields from pasted text and converts at once. It accepts these forms.

| Form | Example |
|:---|:---|
| X and Y with `x` or a comma | `8743x1231` or `8743,1231` |
| Dashes, with an optional floor | `1811 - 13441 - 0` |
| Named values | `x=8743, y=1231, z=0` |

---

## World to Absolute

Enter **WorldX**, **WorldY**, **PosX** and **PosY**. **PosZ** (the floor, `0` by default) is optional. Press **Convert**. The result shows Absolute X, Absolute Y and Z, with a **Copy** button for a line in this form.

```text
x=8743, y=1231, z=0,
```

**Quick Parse** accepts named values and needs all four of WorldX, WorldY, PosX and PosY. PosZ is optional.

```text
WorldX=29, WorldY=4, PosX=43, PosY=31
```

---

## Notes

- Every field takes whole numbers. A field left empty or holding text shows `Please enter valid numbers.`
- **Copy** places the line on the clipboard and shows **Copied to Clipboard** for a moment.

---
