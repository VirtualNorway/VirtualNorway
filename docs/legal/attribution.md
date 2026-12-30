# Attribution

Research date: 2026-12-30. Legal research, **not legal advice**. Status: **Proposed, needs owner approval**.

## 1. What must be credited

| Who | Why | Applies when |
|---|---|---|
| Virtual Norway contributors | CC BY 4.0 on our models | Always |
| Data providers | NLOD 2.0 or CC BY 4.0 | Their data was used |
| Photographers and texture authors | Their licence, and [åndsverkloven § 5](https://lovdata.no/dokument/NL/lov/2018-06-15-40) | Their work is included |
| Architects and artists | §§ 5 and 25; § 108 extends naming beyond expiry | Known, as good practice requires |
| OpenStreetMap | ODbL | An OSM layer is shown |

Crediting an architect must not suggest that they endorse the model.

## 2. What each licence requires

| Licence | Required content | Placement |
|---|---|---|
| [CC BY 4.0 section 3(a)](https://creativecommons.org/licenses/by/4.0/legalcode.en) | Creator, copyright and disclaimer notices where supplied, link to source, licence link, whether changed | Any reasonable manner for the medium; a link to a page with the details can be enough |
| [NLOD 2.0 section 5](https://data.norge.no/nlod/en/2.0) | Licensor's chosen text, or the standard statement; links to licence and source where practical; state changes | An "About" page is enough if it is not hidden |
| [ODbL 4.3](https://opendatacommons.org/licenses/odbl/1-0/) and [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) | Credit OpenStreetMap and make the ODbL clear, normally by linking to openstreetmap.org/copyright | Map corner, adjacent, or start-up splash. Games may use splash, menu or credits. |
| Apache-2.0, MIT | Licence text and notices | With the distributed code |

## 3. Display rules

### Web viewer

| Place | Content |
|---|---|
| Always visible, bottom corner | `© Virtual Norway contributors, CC BY 4.0 · Data sources` |
| Same line when an OSM layer is active | `© OpenStreetMap contributors`, linked to openstreetmap.org/copyright |
| Building panel | Title, architect, modellers, licence, sources, changes, AI label, "Report a problem" |
| Credits page | Full generated list, searchable by building and source |

- The visible line must work on mobile and must not require interaction.
- Embedded viewers keep the line. Screenshots should include it or carry it in the caption.
- Show only sources that are active in the current scene, with the full list one click away.

### Individual assets

Each download contains the model and a readable `CREDITS.txt`. The GLB also carries the credit internally, because files are often separated from their folder.

Suggested credit line for reusers:

> "[Building]" by [modellers], Virtual Norway, CC BY 4.0, [asset URL]. Based on data from [sources]. [Changes made.]

### Unity package

| Item | Proposal |
|---|---|
| `Third Party Notices.md` | Generated for the exact assets included |
| `LICENSE.md` | MIT for code, CC BY 4.0 for assets, clearly separated |
| Component on each prefab | Asset ID, credit line, licence, source URL |
| Helper | `VirtualNorwayCredits` returns text for all assets used in a scene |
| Guidance | Show credits in a credits screen or menu; a splash or the menu if OSM is included |

Combined credit is acceptable: a game with 500 buildings may show one line plus a link to a generated list.

## 4. Machine-readable scheme (Proposed)

The asset manifest is the single source of truth. Everything else is generated from it.

```json
{
  "id": "no-oslo-example-0001",
  "title": "Example building",
  "license": "CC-BY-4.0",
  "license_scope": "Virtual Norway contributors' rights only",
  "attribution": {
    "line": "Virtual Norway contributors",
    "url": "https://example.org/a/no-oslo-example-0001"
  },
  "creators": [
    { "name": "Contributor A", "role": "modeller", "url": null }
  ],
  "authorship": "ai-assisted",
  "ai_tools": [{ "name": "Example tool", "version": "1.0" }],
  "original_work": {
    "architects": [{ "name": "Example Architect", "died": 1940 }],
    "copyright_status": "expired",
    "permission_ref": null
  },
  "sources": [
    {
      "title": "Example height dataset",
      "provider": "Example agency",
      "url": "https://example.org/data",
      "license": "NLOD-2.0",
      "attribution": "Text specified by the provider",
      "retrieved": "2026-12-30",
      "used_for": ["geometry"],
      "modified": true
    }
  ],
  "modified_from": null
}
```

| Target | Mechanism |
|---|---|
| Repository files | [REUSE 3.3](https://reuse.software/spec-3.3/): SPDX headers, `.license` sidecars for binary files or `REUSE.toml` |
| GLB, basic | Standard glTF [`asset.copyright`](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc) string with credit, licence and asset URL |
| GLB, structured | Ratified [`KHR_xmp_json_ld`](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_xmp_json_ld/README.md) extension with Dublin Core and XMP rights fields |
| Tilesets | Asset IDs per tile, so the viewer can collect credits for what is visible |
| Unity | Data on the prefab, generated at package build |

### CI checks

1. Every asset has a manifest with licence, creators and at least one source.
2. Every source licence is on the accepted list in [licensing-strategy.md](licensing-strategy.md).
3. `asset.copyright` in the GLB matches the manifest, and still exists after compression.
4. OSM is never listed as a geometry source for buildings.
5. `copyright_status` permits the published level of detail.
6. Provider-specified text is copied verbatim.

## 5. Open points

- Final attribution name and permanent asset URL pattern need an owner decision.
- Whether optimisation tools and Unity importers preserve `asset.copyright` and XMP must be tested: **Unverified**.
- SPDX identifiers used above, particularly the one for NLOD 2.0, must be checked against the SPDX list: **Unverified**.
- Each provider's exact credit text must be taken from its own terms.
- CC BY attribution may be unenforceable on purely AI-generated assets. Ask for credit anyway, as a community norm.
