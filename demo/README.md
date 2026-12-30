# Røa demo

Walk and fly through Røa and Hovseter: **[virtualnorway.github.io/VirtualNorway](https://virtualnorway.github.io/VirtualNorway/)**

A quick test with Three.js and open map data. It is **not** the planned viewer: the file format, IDs and quality checks from the [specifications](../docs/specifications/) are not used yet.

| Part | Where |
|---|---|
| Page, controls, drawing | `src/` |
| Which data to load | `public/regions.json` |
| Data builder | `tools/build_data.py` |
| Data for Røa | [`site/roa/` in the Oslo repository](https://github.com/VirtualNorway/Oslo) |

## Run it

Needs Node.js 24 or newer.

```powershell
npm ci
npm run dev
```

It reads the published data. To test data you have just built, serve the Oslo repository's `site` folder and set `VITE_REGION_DATA` to its `roa/` address.

## Rebuild the data

Needs Python with `numpy` and `tifffile`. The first run downloads about 80 MB to the cache folder.

```powershell
python tools/build_data.py C:/temp/roa-cache ../../Oslo/site/roa
```

## Publish

Changes in `demo/` are published when they reach `main`. Changes to the data are published from the Oslo repository. Neither can write to the other.
