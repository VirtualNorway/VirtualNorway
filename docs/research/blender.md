# Blender as modelling tool and source format

Research date: 2026-12-30. Labels: **[M]** measured locally (see [Measurements](#measurements)), **[I]** inference from the evidence, **Unverified** could not be confirmed. Security is covered in [asset-security.md](asset-security.md), Unity in [unity.md](unity.md).

## Conclusions

1. Pin **one Blender LTS for the repository: 5.2 LTS** (supported to July 2028). Do not accept files saved by newer versions until the pin moves.
2. Use a **hybrid source of truth with exactly one authority per building**: a declarative recipe (JSON) while the building is generated, a `.blend` once anyone edits the mesh by hand. The switch is one-way.
3. GLB is a **build product**. With a fixed Blender version it was byte-reproducible in our tests; `.blend` files were not reliably so. Compare GLB, not `.blend`.
4. CI must check for missing files and exceptions itself: Blender exits with code 0 in both cases. **[M]**

## Versions and support

| Version | Released | LTS | Supported until |
|---|---|---|---|
| 5.3 (local: 5.3.1) | 2026-11-10 | No | Release of 5.4 |
| 5.2 | 2026-07-14 | Yes | July 2028 |
| 4.5 | 2025-07-15 | Yes | July 2027 |
| 4.2 | 2024 | Yes | Ended July 2026 |

Source: [Blender release notes index](https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/index.md).

Security fixes make the *patch* level matter too: use at least 5.2.3 or 4.5.15 ([NVD, CVE-2026-119722](https://nvd.nist.gov/vuln/detail/CVE-2026-119722)). The newest builds on PyPI are 5.2.6 and 4.5.18, both dated 2026-12-15 ([PyPI](https://pypi.org/project/bpy/#history)).

## File compatibility

| Direction | Policy |
|---|---|
| Old file in newer Blender | Expected to open; files from major *n* open in *n* and *n+1* without significant data loss |
| Newer file in older Blender, same major | Some data loss expected, no critical breakage allowed |
| Newer file across a major version | Critical breakage allowed, about every two years; the last LTS of the previous major acts as converter |

Source: [compatibility guideline](https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/handbook/guidelines/compatibility_handling_for_blend_files.md).

Changes in 5.0 ([core release notes](https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.0/core.md)):

- Larger buffers changed the file header and every block header. **4.5 LTS can load the new format, older versions cannot**, and every third-party `.blend` parser needs an update.
- Data-block names may be 255 bytes; 4.5 truncates them.
- Compression on save is on by default.
- Linked data can be *packed* into the file and survives a missing library. 4.5 opens it as local data.

## Repository-relevant behaviour

| Topic | Finding | Consequence |
|---|---|---|
| Compression | 764,550 bytes uncompressed, about 101,000 compressed **[M]** | Compressed saves storage per version. Uncompressed deltas better: a one-vertex edit changed 8 bytes **[M]** |
| Git diff | `.blend` is binary; an independent rebuild of the same scene changed 168 bytes **[M]** | No useful text diff. Reviewers need rendered previews and GLB statistics **[I]** |
| Linking | Links can be relative; linked data is read-only and placeholders appear if a library is missing ([manual](https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/files/linked_libraries/link_append.rst)) | Require relative paths inside the repository |
| Windows paths | Files saved on Windows stored `//..\outside\secret.png` **[M]** | Normalise and check; behaviour on Linux is Unverified |
| Library overrides | "Edit Mode is not allowed for overrides"; a resync can delete overrides ([manual](https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/files/linked_libraries/library_overrides.rst)) | Overrides **cannot** hold hand-made mesh edits on top of a regenerated model |
| Asset libraries | A folder of `.blend` files plus a plain-text `blender_assets.cats.txt` ([manual](https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/files/asset_libraries/catalogs.rst)) | Suits a shared window, door and material library in the repository |
| Self-contained files | Images and libraries can be packed **[M]** | Prefer packed or appended assets, so each building opens alone **[I]** |

## Geometry Nodes

Usable for modelling, risky as the long-term interchange layer:

- 5.0 changed the output values of the Random Value node ([release notes](https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.0/geometry_nodes.md)). The same file can therefore give different geometry after an upgrade.
- 5.2 moved modifier inputs from `modifier["identifier"]` to `modifier.properties.inputs` and changed socket identifiers on Compare and Random Value ([Python API notes](https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.2/python_api.md)). Scripts that set node inputs break.

Rule: allow node groups from the shared library, export with modifiers applied, and compare GLB output before moving the version pin. A complete list of versioned nodes is **Unverified**.

## Python and `bpy`

- `bpy` is published on PyPI (latest 5.3.1, 2026-12-08, GPL-3.0). It needs an **exact** Python minor: 3.13 for 5.1 and later, 3.11 for 4.2 to 5.0 ([PyPI](https://pypi.org/project/bpy/)).
- The Linux wheel for 5.2.6 is about 384 MiB, so cache it or use a prepared container image.
- `bpy` has the same privileges and the same file parser as the application. It is not a sandbox.
- For contributors, `blender -b -P script.py` avoids Python version problems. For CI either works.

## glTF export

The exporter ships with Blender ([Khronos repository](https://github.com/KhronosGroup/glTF-Blender-IO), Apache-2.0).

| Option | 4.5.18 | 5.2.6 | 5.3.1 | Note |
|---|---|---|---|---|
| Custom properties to `extras` | Yes | Yes | Yes | Off by default |
| GPU instancing (`EXT_mesh_gpu_instancing`) | Yes | Yes | Yes | Only children of an Empty |
| Draco | Yes | Yes | Yes | |
| WebP textures | Yes | Yes | Yes | Not readable by glTFast, see [unity.md](unity.md) |
| Meshopt (`EXT_` or `KHR_`) | No | Yes | Yes | [New in 5.2](https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.2/pipeline_io.md) |
| KTX2 textures, native | No | No | Yes | [New in 5.3](https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.3/pipeline_io.md). Older versions can only get it through gltfpack |
| gltfpack post-processing | Yes | Yes | Yes | External tool |
| `MSFT_lod` | – | – | No | Not in the 5.3.1 exporter source |

Sources: option definitions in the exporter at tags [v4.5.18](https://github.com/blender/blender/blob/v4.5.18/scripts/addons_core/io_scene_gltf2/__init__.py) and [v5.2.6](https://github.com/blender/blender/blob/v5.2.6/scripts/addons_core/io_scene_gltf2/__init__.py), and in the local 5.3.1 installation.

With the 5.2 pin, KTX2 has to be produced by a post-processing step outside Blender. That is preferable anyway: compression stays independent of the modelling tool. **[I]**

### Axes **[M]**

| Direction | Blender | glTF and Three.js |
|---|---|---|
| East | +X | +X |
| North | +Y | **−Z** |
| Up | +Z | +Y |

`(x, y, z)` in Blender becomes `(x, z, −y)`. Object origins convert the same way: `(100, 200, 30)` became `[100, 30, -200]`.

## Source-of-truth options

| Option | Editable by artists | Reviewable diff | Reproducible | Untrusted-input risk | Survives hand edits |
|---|---|---|---|---|---|
| `.blend` only | Yes | No | GLB yes, `.blend` no | Memory-unsafe parser, embedded scripts | Yes |
| Python script per building | No | Yes | GLB yes **[M]** | **Arbitrary code by design** | No |
| Declarative JSON plus project generator | Only through parameters | Yes | Yes, if the generator is pinned **[I]** | Low: data, validated by schema | No |
| Project SDK called from contributed scripts | No | Yes | Yes **[I]** | Still arbitrary Python | No |
| **Hybrid, one authority per building** | Yes | Partly | Yes | Isolated per path | **Yes, by switching authority** |

### When a generated model is edited by hand

Mesh edits have no stable mapping back to generator parameters, and overrides cannot store them. Three possible policies:

| Policy | Result |
|---|---|
| Regenerate and overwrite | Loses contributor work. Rejected |
| Merge edits into new output | No Blender mechanism found for this. Rejected |
| **Detach** | The `.blend` becomes the authority. The recipe is kept as provenance and never run against that building again |

Suggested metadata: `source.authority: recipe | blend`, `source.blenderVersion`, `source.generatorVersion`, `source.derivedFrom`. CI rejects a change that edits both, or that edits a `.blend` whose authority is still `recipe`. Small changes to generated buildings should go into parameters first; detach only when parameters are not enough.

Python remains useful as a *tool*: contributors and agents may run scripts locally and submit the resulting `.blend`. Contributed scripts should not be a source that CI must execute.

## Measurements

Blender 5.3.1 (hash 6dba84d904e6), Windows 11, Intel i9-9900KF, `--factory-startup`, mostly `--offline-mode`. Scene: a 10 × 20 × 12 m box, 40 window boxes and one marker triangle; 42 objects, 493 triangles, two untextured materials.

| # | Question | Method | Result |
|---|---|---|---|
| a1 | File size | `save_as_mainfile(compress=False / True)` | 764,550 / 101,323 bytes (−87%). `gzip -9` of the uncompressed file: 105,116 |
| a2 | Saving twice, uncompressed | Twice in one process; also load and save in two processes | Byte-identical in both cases |
| a3 | Saving twice, compressed | Repeated saves in one process | First and second differ (101,323 and 102,019 bytes); in a second run, saves two and three were identical |
| a4 | Same script, new process | `cmp` of uncompressed files | Same size, 168 bytes differ |
| a5 | Move one vertex | `cmp` against a plain re-save | 8 bytes differ |
| b | GLB reproducibility | Five exports from two independent builds and three save variants | All five **byte-identical** (45,716 bytes). Draco and `EXT_meshopt` output was also identical across two runs each |
| c | Axes | Vertices at (1,0,0), (0,2,0), (0,0,3); GLB parsed directly | (1,0,0), (0,0,−2), (0,3,0) |
| d | Time, five runs each | Wall clock of the whole process | Start only 1.74–2.07 s; start, load and export 2.43–2.56 s. The first two export calls took 0.76 and 0.63 s |
| e | Compression of this model | Same scene | None 45,716; Draco 31,164; `EXT_meshopt` 45,564; `KHR_meshopt` 43,732 bytes |
| f | Instancing, 20 cubes sharing a mesh | `export_gpu_instances` off / on | 21 nodes, 3,232 bytes / 1 node, 3,008 bytes. **Per-instance `extras` were lost** |
| g | Missing image and library | Export after moving the folder | Warnings, **exit code 0**, GLB written with an empty mesh and no image |
| h | Python exception | `--python-expr` that raises | Exit code 0. With `--python-exit-code 7`: 7 |

Notes:

- (e) 48% of the uncompressed GLB is JSON because every window is its own object. Meshopt cut the binary part from 23,768 to 9,852 bytes, but its JSON grew by almost as much. Joining static parts by material matters more than the codec for small buildings. **[I]**
- (b) covers one machine and one version. Identical output across operating systems, CPUs or Blender versions, and with textures or Geometry Nodes, is **Unverified**.

## Unverified

- Reproducibility across platforms, and Linux handling of Windows-style relative paths.
- Export behaviour of 5.2 LTS itself: all measurements used 5.3.1.
- Rendered pages on developer.blender.org and docs.blender.org refused automated access (HTTP 403). The documentation sources on projects.blender.org were read instead, partly through a summarising fetch tool.
