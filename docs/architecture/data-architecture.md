# Data architecture

Status: **Proposed** ([ADR-0014](../decisions/ADR-0014-identity.md), [ADR-0016](../decisions/ADR-0016-metadata-storage.md), [ADR-0023](../decisions/ADR-0023-temporal.md)). Field-level detail: [building package](../specifications/building-package.md).

## Domain model

```mermaid
erDiagram
  TILE ||--o{ BUILDING : "contains anchor of"
  BUILDING ||--o{ EXTERNAL_ID : "known as"
  BUILDING ||--o{ FACT : "described by"
  BUILDING ||--o| MODEL : "may have"
  BUILDING }o--o{ BUILDING : "replaces, split, merged, part of"
  BUILDING }o--o{ ADDRESS : "has"
  FACT }o--o{ SOURCE : "supported by"
  MODEL }o--o{ SOURCE : "made from"
  MODEL }o--|{ CONTRIBUTOR : "credited to"
  MODEL }o--o{ COMPONENT : "uses"
  COMPONENT }o--|{ CONTRIBUTOR : "credited to"
  TILE ||--|| TERRAIN : "has"
  AREA }o--o{ TILE : "overlaps"
```

| Object | Identity | First version |
|---|---|---|
| Building | `vnb-` permanent ID | Yes |
| Component, material | Name and version | Yes |
| Tile | `15/x/y` | Yes |
| Area (neighbourhood, municipality) | `vna-` ID, boundary as data | Only the pilot area |
| Road, pavement, rail, tram | Generated per tile from NVDB; no own ID | As surfaces |
| Tree, lamp, bench | Instance in tile; no own ID | Trees only |
| Bridge, tunnel, monument | `vns-` ID (structure), same package format | When first needed |
| Property, cadastral unit | Not modelled | No: ownership data has privacy issues and no visual value |

Only things that people improve individually need permanent IDs. Giving every tree one would create millions of records nobody maintains.

### Why not use an official ID as the identity?

| Candidate | Problem |
|---|---|
| Official building number | Best join key, but missing for demolished, planned and historical buildings; may change on splits |
| Address | Changes; many per building; none for some |
| OpenStreetMap ID | Changes when mappers redraw; not guaranteed stable |
| Wikidata | Covers notable buildings only |
| Coordinates | Change with every correction |

The [geodata research](../research/norwegian-open-data.md) suggested the building number as stable ID. We use it as the primary *match key* instead, for the reasons above.

## Source of truth

| Data | Authority | Copies |
|---|---|---|
| Which regions exist and where they are published | `regions.json` in `VirtualNorway` | – |
| Which buildings exist, and their IDs | `registry.json` per tile in the [municipality's repository](repository.md) | Search index |
| Position, height reference, heading | `building.json`, else registry | Tile index |
| Facts, rights, credits | `building.json` | Published record, GLB credit line |
| Geometry | `recipe.json` **or** `model.blend`, as stated in `model.authority` | Every GLB |
| Terrain, baseline volumes | Named dataset version + builder version | Published tiles |
| Components, materials | `library/` in `VirtualNorway` | Appended copies inside `.blend` files |
| Who changed what | Git history | Credits page |
| Hosting location | `assetBase` in each region's manifest | – |

## Storage formats considered

| Format | Verdict |
|---|---|
| JSON with JSON Schema | **Use** for all contributed data: readable, diffable, editable in GitHub |
| GeoJSON | **Use** for area boundaries and exports |
| GeoParquet, FlatGeobuf | **Use** for downloaded inputs and intermediate files, outside Git |
| Static search index | **Use**: small JSON files split by prefix, loaded on demand |
| SQLite | Later, as a local cache for `vn find` if JSON becomes slow |
| PostgreSQL/PostGIS | Not now. Trigger: more than about 100,000 registry entries edited concurrently, or a live contribution service |
| Object storage | Later, for published files; see [migration](infrastructure.md) |

One building per file avoids merge conflicts almost completely. The registry is the exception; only the importer writes it.

## Time

Two kinds of time must never be mixed:

| | Real-world time | Content revision |
|---|---|---|
| Question | When did this building stand? | When did we improve the model? |
| Stored as | `lifespan.from`, `lifespan.to` | Git history |
| Example | 1895 to present | Commit in March 2027 |

**Decided now, because it is expensive later:**

- `status` and `lifespan` exist from the first version. Dates may be uncertain (`1895~`, `1624?`), using a subset of the [EDTF](https://www.loc.gov/standards/datetime/) notation.
- A rebuilt building gets a new ID linked by `replaces`, so two buildings can occupy the same ground at different times.
- Terrain and baseline belong to a named world state. The only state now is `present`.
- `historical-reconstruction` is an evidence class.

**Deliberately not built:** time slider, historical terrain or coastline, old street networks, competing reconstruction hypotheses. When wanted, a world state such as `kristiania-1890` becomes a separate manifest that reuses the same building packages. Alternative hypotheses become alternative states. Nothing in the first version blocks this.
