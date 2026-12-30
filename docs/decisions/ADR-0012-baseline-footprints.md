# ADR-0012: No OpenStreetMap geometry in the building layer

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

The best open footprints for Oslo are in OpenStreetMap (ODbL, share-alike). Kartverket's open polygons have been withdrawn and FKB is closed. The project replaces buildings one at a time with CC BY models.

OSMF's guidelines offer a safe route only when a feature type in a region is entirely OSM or entirely not, and define a region as at least a country. A mixed building layer in one district is therefore the least safe pattern. No guideline covers 3D models.

**Decision drivers:** CC BY models must stay CC BY; public release without legal doubt; early visible result.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Permissive footprints: Microsoft (CDLA), height-derived, building points | No share-alike | Quality in closed blocks unknown |
| Kartverket polygons by permission | Best quality | Requires an answer |
| OSM baseline, replaced by CC BY models | Best data today | Share-alike may reach the whole building layer |
| Accept ODbL for all building geometry | Legally simple, best data | Commercial and game reuse discouraged; contributors must agree; needs legal advice |
| Buy FKB | Roof lines | Price unknown; redistribution probably not allowed |

## Proposed decision

Build the baseline from permissive sources. OSM may be used privately to measure quality, and as an ID reference. Test footprints in the first data experiment and ask Kartverket and OSMF at once.

## Consequences

- **Gain:** Clean licence for every asset.
- **Trade-off:** Worse outlines at first; loses OSM roof and level tags.

## Outstanding

- **Questions:** Kartverket's answer; OSMF's view on 3D models; whether height data may be combined with ODbL data.
- **Validation:** POC 01. **If it fails, the owner must choose between lower quality, waiting and ODbL**.

## References

- [Geodata](../research/norwegian-open-data.md)
- [Collective Database Guideline](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Collective_Database_Guideline_Guideline)
- [Horizontal Layers](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Horizontal_Map_Layers_-_Guideline)
- [Regional Cuts](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Regional_Cuts_-_Guideline)
- [Licensing](../legal/licensing-strategy.md#4-openstreetmap)
