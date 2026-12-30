# Validation

Status: **Proposed** ([ADR-0021](../decisions/ADR-0021-validation.md)). The same program runs locally (`vn check`) and in CI. Local results help the contributor; only CI results count.

**B** blocks merging, **W** warns, **R** requires a person.

| ID | Check | Result |
|---|---|---|
| **Files** | | |
| V-01 | Only allowed file types, names and folder location | B |
| V-02 | Size limits: `.blend` 25 MB, texture 4 MB, preview 300 KB, package 40 MB | B; W at 40% of limit |
| V-03 | One building per pull request, no pipeline files mixed in | W |
| **Metadata** | | |
| V-10 | JSON Schema valid | B |
| V-11 | ID exists in registry and matches the folder | B |
| V-12 | Every referenced source ID exists; no unused source | B / W |
| V-13 | Source licence accepted; OSM not used for geometry, placement or height | B |
| V-14 | `rights.status` permits the proposed completeness | B |
| V-15 | AI use declared with tool | B when AI commit trailers contradict the declaration, else honour system |
| V-16 | Q3 and above has an approved dossier | B |
| **Geography** | | |
| V-20 | Anchor unchanged against the registry | B |
| V-21 | Outline, heading and height within [accuracy limits](quality-and-lod.md#accuracy-computed) | W between pass and warning level, R beyond |
| V-22 | Lowest wall point at least 1 m below Z = 0 | W |
| V-23 | No overlap above 0.3 m with neighbouring detailed models | W |
| **Blend file** (isolated, see [security](../architecture/security.md)) | | |
| V-30 | Blender version is supported | B |
| V-31 | No text blocks, Python drivers or linked libraries | B |
| V-32 | No path leaves the package; no missing file | B |
| V-33 | `EXPORT` collection exists, transforms applied, scale 1 | B |
| **Geometry** (on exported GLB) | | |
| V-40 | Khronos glTF validator has no errors | B |
| V-41 | No external URI, only allow-listed extensions | B |
| V-42 | Finite coordinates; bounding box within footprint + 5 m | B |
| V-43 | Triangle, material and texture budgets | W above budget, B above 2× |
| V-44 | Degenerate or duplicate faces, flipped normals, open edges | W |
| V-45 | Textured surfaces have UVs | B |
| V-46 | ID, credit and licence present in final GLB | B |
| V-47 | Mid level keeps silhouette within 0.3 m of near **[H]** | W |
| V-48 | Second export gives an identical file | W |
| **Images** | | |
| V-50 | No EXIF, GPS or embedded extra data | B |
| V-51 | Faces, plates, names, trademarks | R |
| **Unity** | | |
| V-60 | GLB stays inside the shared profile | B |

Real Unity imports are tested manually by a maintainer with each profile change, not per contribution: Unity Personal may not be used with Unity's build server licence, so the check above stands in for it.

## Previews

Rendered by CI with a fixed scene, light and camera set: front, rear, left, right, aerial, street-level perspective and wireframe, plus a view with neighbours. For changed buildings, the previous version is rendered with the same cameras.

The contributor commits one contact sheet (`preview.jpg`), so the pull request shows an image comparison [natively in GitHub](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files) without giving any workflow write access. CI renders the full set as a downloadable artifact and warns if the committed sheet clearly differs.

## Pull request report

Written to the job summary, which needs no write permission: building and link, completeness before and after, evidence per part, triangles, texture and download sizes, accuracy figures, sources with licences, rights status, and failed checks with the exact fix.

## What a person decides

| Always | Never automated |
|---|---|
| Looks like the real building | AI may comment, not approve |
| Rights status and originality | AI may list facts, not decide |
| Privacy and security-sensitive content | |
| Raising completeness to Q4 or Q5 | |

An AI visual reviewer may add comments such as "main facade has seven bays, dossier says eight". It is advisory, runs on the reviewer's own subscription, and treats all contributed text as untrusted.
