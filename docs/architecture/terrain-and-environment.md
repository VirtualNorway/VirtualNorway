# Terrain and environment

Status: **Proposed** ([ADR-0011](../decisions/ADR-0011-coordinates.md), [ADR-0025](../decisions/ADR-0025-terrain.md)). Data and licences: [dataset catalogue](../research/dataset-catalogue.md).

## Terrain

- **Source:** Kartverket DTM1, 1 m grid, CC BY 4.0.
- **Form:** one GLB mesh per tile, simplified by error rather than by grid, so flat streets cost little and slopes stay correct. Target 0.25 m maximum error, about 20,000 triangles **[H]**.
- **Seams:** neighbours use identical edge points; a short downward skirt hides the rest.
- **Not heightmaps:** quays, retaining walls and steps need vertical edges, and the same mesh works in Unity. Revisit with nationwide coverage, where height tiles stream better.

## Where buildings meet the ground

| Problem | Solution |
|---|---|
| Sloped sites | Building Z = 0 at the lowest ground along the outline; walls continue 1 m below |
| Uphill side buried | Accepted: that is how it stands in reality |
| DTM interpolated under buildings | Terrain under large buildings may be uneven; hidden by the building |
| Courtyards | Kept as terrain; footprint holes respected |

## Layers

| Layer | Source | Method | Stage |
|---|---|---|---|
| Street and pavement surfaces | NVDB Vegnett Pluss, CC BY 4.0 | Buffered centre lines draped on terrain, width from data or class default **[A]** | Pilot, simple |
| Kerbs, road markings | None suitable found | Procedural approximation, marked as such | Later |
| Tram tracks | NVDB or manual | Two rails set in the road surface | Pilot, manual |
| Trees | NVDB trees; surface minus terrain model for canopy. Oslo's tree register if a licence is confirmed | Instanced models, three species shapes, height from data | Pilot |
| Parks and lawns | Land-cover areas or manual polygon | Ground material | Pilot |
| Fjord and lakes | Terrain mask and official water polygons | Flat surface at 0 m NN2000 for the fjord; own level per lake | When coast is included |
| Rivers | Terrain follows the bed | Sloped ribbon | Later |
| Bridges | Manual or recipe | Structure package; terrain below untouched | When first needed |
| Tunnels | Portals only | Hole in terrain at the portal | Later |
| Lamps, benches, signs | Library components | Manual placement, instanced | Community tasks |
| Railways, harbours, islands, forest | Various | Defined when an area needs them | Later |

OpenStreetMap would supply several of these well. Because it must stay in a separate layer with a different licence, it is avoided in the first version; [reasoning](../decisions/ADR-0012-baseline-footprints.md).

## Minimum for a convincing first scene

In order of visual effect per hour of work **[A]**:

1. Correct terrain slope and sun shadows.
2. Trees: they hide simple facades and give scale.
3. Coloured ground: street, pavement, grass.
4. Sky with light haze, which hides the edge of the world.
5. Neighbouring baseline buildings a few blocks beyond the pilot.
6. Muted, varied wall colours on baseline buildings, labelled as artistic.

People, cars, water and signs are not needed in the [recommended pilot](../roadmap/oslo-pilot.md).
