# Owner decisions, assumptions and open questions

## Decisions needed

The first five block work or publication. The rest can follow the proposal by default.

| # | Decision | Proposal | Blocks | Reference |
|---|---|---|---|---|
| D1 | Building layer without OpenStreetMap, even if first quality is lower | Yes | Baseline | [ADR-0012](../decisions/ADR-0012-baseline-footprints.md) |
| D2 | Licences: Apache-2.0, CC BY 4.0, GPL for Blender code, MIT for Unity, CC0 facts; DCO | Yes, content after legal check | Outside contributions | [ADR-0028](../decisions/ADR-0028-licensing.md) |
| D3 | Area for detailed buildings: Birkelunden, or Røa where the owner started the first test on 2026-12-30 | **Open.** Research recommended Birkelunden; rights at Røa are not researched | Photography, data | [ADR-0027](../decisions/ADR-0027-pilot.md) |
| D4 | Modern protected buildings only as plain volumes until cleared | Yes | Any modern landmark | [Copyright](../legal/copyright.md) |
| D5 | Budget for a Norwegian IP lawyer before public launch | Yes; ask for a quote | Launch | [Questions](../legal/copyright.md#8-questions-for-a-norwegian-ip-lawyer) |
| D6 | One code repository plus one per municipality, starting with `Oslo`; no Git LFS; generated GLB not in Git | **Repositories: accepted 2026-12-30.** Still open: no Git LFS, GLB not in Git (Yes) | Repository setup | [ADR-0015](../decisions/ADR-0015-repository.md), [ADR-0009](../decisions/ADR-0009-binary-storage.md) |
| D7 | Stable tile and ID paths instead of place names | Yes | First data import | [ADR-0014](../decisions/ADR-0014-identity.md) |
| D8 | Recipe plus `.blend`, no SDK | Yes | Tooling | [ADR-0017](../decisions/ADR-0017-procedural-modelling.md) |
| D9 | No React at first | Yes | Viewer | [ADR-0005](../decisions/ADR-0005-typescript-no-framework.md) |
| D10 | Cloudflare R2 rather than Azure when assets move | Decide then | – | [ADR-0026](../decisions/ADR-0026-future-infrastructure.md) |
| D11 | Who becomes second administrator | Owner chooses | Launch | [Governance](../community/governance.md) |
| D12 | Credit name "Virtual Norway contributors" | Yes | Credits | [Attribution](../legal/attribution.md) |
| D13 | When to connect the domain and launch | Demo published on GitHub's address 2026-12-30 at the owner's request. Domain: after POC 11 | Launch | [ADR-0003](../decisions/ADR-0003-github-pages.md) |

## Letters the owner could send now

Nothing has been sent.

| To | Ask |
|---|---|
| Kartverket | Building polygons for tiles 15/17363/9528–9529 under CC BY 4.0; status of the withdrawn INSPIRE polygons; licence of the open Oslo laser and 2022 image-matched data |
| OSMF Licensing Working Group | Do generated 3D buildings count as derivative database? Does replacing some of them with independent models extend share-alike? |
| Snøhetta | Permission for an openly licensed exterior model of the Opera House, including commercial reuse |
| Oslo kommune | Licence for the tree register and any 3D city model |
| 3D Model Repository, worldhood, Sloyd | Cooperation |

## Assumptions to validate

| Assumption | If wrong | Tested by |
|---|---|---|
| Permissive footprints work in closed blocks | Baseline plan changes | POC 01 |
| 1 m surface data shows roof types | Flat roofs at first | POC 05 |
| GLB export is identical on Windows and Linux with textures | Compare geometry instead | POC 07 |
| Unity directions as derived from source code | Fix one rotation | POC 08 |
| AI with own photos reaches Q3 faster than by hand | AI becomes optional help | POC 06 |
| One recipe covers most of the pilot | More hand modelling, faster repository growth | POC 12 |
| Detailed building sizes in the capacity model | Limits move | POC 06, 12 |
| Phones manage 200 draw calls and 150 MB | Lower budgets | POC 14 |
| Strangers will contribute | Different project shape | POC 15 |
| 8 hours a week | Dates move | Time log |

## Open questions

| Question | Who |
|---|---|
| Does *avbilde* in § 31 include 3D models, and up to which detail? | Lawyer |
| Can Kartverket heights and an ODbL layer be combined? | Kartverket, OSMF |
| Does a purely AI-generated model carry any licensable right? | Lawyer; currently unsettled in Norway |
| Are Pages bandwidth limits enforced, and on compressed bytes? | GitHub, or experience |
| Does LFS through Actions work with Pages? | Not needed with this design |
| Is HREF2025A supported by the PROJ version used? | POC 01 |
| Storey heights and window sizes for 1890s buildings | Pilot measurements |
| How old is the Oslo surface model, and how accurate? | Kartverket, POC 01 |
| Rights status of each pilot building | Rights check |

Topic-specific unverified points are listed at the end of each research document.
