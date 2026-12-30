# Oslo demo

Walk and fly through Røa and western Oslo: **[virtualnorway.net](https://virtualnorway.net/)**

A quick test with Three.js and open map data. It is **not** the planned viewer: the file format, IDs and quality checks from the [specifications](../docs/specifications/) are not used yet. [Results and measurements](../docs/research/roa-demo.md).

| Part | Where |
|---|---|
| Page, controls, selection | `src/main.ts` |
| Which tiles to load, walls | `src/world.ts` |
| Meshes of one tile | `src/tile.ts` |
| Projection and tile grid | `src/frame.ts` |
| Which region to load | `public/regions.json` |
| Tile builder and checker | `tools/` |
| Map data | [`site/` in the Oslo repository](https://github.com/VirtualNorway/Oslo) |

## Run it

Needs Node.js 24 or newer.

```powershell
npm ci
npm run dev
```

It reads the published data. To see data you have just built, clone `Oslo` next to `VirtualNorway` and run these in two terminals:

```powershell
npm run data
```

```powershell
npm run dev:local
```

## Add more of Oslo

Needs Python 3.11 or newer with `numpy` and `tifffile`. Name the tiles as columns and rows, for example two columns east of today's area:

```powershell
python tools/build_tiles.py C:/temp/oslo-cache ../../Oslo 17356-17357/9520-9527
```

Then check the result:

```powershell
python tools/check_tiles.py ../../Oslo
```

- Only the named tiles are built. All others stay as they are.
- Tiles outside Oslo are skipped, and buildings, trees and roads are cut at the border.
- Today's area is `17350-17355/9520-9527`. Columns grow eastwards, rows **southwards**. The numbers for any place are the standard zoom 15 map tile.
- The builder needs `.local/left-out.geojson` in the Oslo folder: properties the maintainer leaves out. The file is not in Git. Ask the maintainer.
- Heights come from Kartverket one file at a time, about 3 seconds a tile.

## Correct a building

Add an entry to `changes.json` in the Oslo folder, then rebuild its tile. An entry can replace a wrong outline, clear a plot of trees, and add a building that is newer than the map data. Set `planned` to `true` for a building that does not exist yet: it is drawn in pale blue. Name a public source for every figure, and keep modern buildings as plain volumes.

A planned road or tunnel goes in `routes`: a line, a width, and `dash` in metres for the parts underground. It is drawn in blue and shows faintly through buildings when you fly. Say in the notes what is decided and what is not.

## Give a building its real colours

Add it to `colours.json` in the Oslo folder, by its building number, with a link to the photo page. Choose a wall and a roof colour, and if you like a colour for the short ends and stripes for the rows of windows. Use only photos you may use, never copy the photo, and rebuild the tile.

## Describe a building with a recipe

A recipe gives a building windows, balconies and entrances. It is a file in `recipes/` in the Oslo folder; [`setra-borettslag.json`](https://github.com/VirtualNorway/Oslo/blob/main/recipes/setra-borettslag.json) is the first. Change a number and rebuild the tile. [`recipes.py`](tools/recipes.py) turns the recipe into coloured boxes, and the viewer only draws boxes. The recipe replaces the detected outline that holds the middle of the building.

Before you add a recipe, check the [copyright policy](../docs/legal/copyright.md#6-conservative-policy-proposed-needs-owner-approval). A building whose architect may still have rights needs the owner's review first. This format is an experiment, not the [planned recipe](../docs/specifications/building-package.md).

## Publish

Changes in `demo/` are published when they reach `main`. Changes to the data are published from the Oslo repository. Neither can write to the other.
