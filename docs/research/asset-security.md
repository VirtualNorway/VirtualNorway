# Security of contributed assets

Research date: 2026-12-30. Labels: **[M]** measured with Blender 5.3.1 on Windows, **[I]** inference or design proposal, **Unverified** not confirmed.

## Conclusions

1. **Opening an untrusted `.blend` must be treated as running untrusted code**, even with scripts disabled. The parser itself had exploitable memory errors fixed in October 2026.
2. `--disable-autoexec` works and is mandatory, but it is one layer. The boundary is a disposable VM with a locked-down container, no network and no secrets.
3. Merging does not make a file trusted. The export job after merge must be as isolated as the one for pull requests.
4. Only a **validated GLB** may cross from the untrusted job to the publishing job.
5. Do not execute contributed Python in CI. Prefer declarative JSON for generated buildings.

## Known cases

| Case | What happened | Lesson |
|---|---|---|
| StealC V2 campaign, 2025 | Trojanised `.blend` files on asset sites such as CGTrader held a `Rig_Ui.py` text block that ran on open **if Auto Run was enabled**, then fetched PowerShell and infostealers ([Morphisec](https://www.morphisec.com/blog/morphisec-thwarts-russian-linked-stealc-v2-campaign-targeting-blender-users-via-malicious-blend-files/)) | This project is the same kind of distribution channel |
| CVE-2026-119722 | Out-of-bounds heap access in `read_struct()`; crash or code execution from a crafted `.blend`; CVSS 3.1 7.8. Fixed in 4.5.15 and 5.2.3 ([NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-119722)) | No script needed. Patch level matters |
| CVE-2026-119718 to -119721 | Further flaws in point caches, the thumbnail extractor and ID blocks, same fixed versions ([NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-119719)) | Thumbnailing or browsing a file is also exposure |
| CVE-2026-144472 | Out-of-bounds read in JPEG 2000 decoding, before 5.2.1 ([NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-144472)) | Restrict image formats |
| Blender MCP server | Code injection, path traversal and request forgery flaws in `ahujasid/blender-mcp` ([CVE-2026-10688](https://nvd.nist.gov/vuln/detail/CVE-2026-10688), [CVE-2026-66004](https://nvd.nist.gov/vuln/detail/CVE-2026-66004)) | AI-agent bridges to Blender execute arbitrary code. Do not recommend one without a security review |

The fixes for too-short blocks are also in the history of the 5.3 release branch, dated 2026-10-13, before 5.3.0 was released ([commits](https://github.com/blender/blender/commits/blender-v5.3-release/source/blender/blenloader/intern/readfile.cc)).

Blender's own position is that scripts can do anything Python can, and users should "only run scripts from sources you know and trust" ([manual](https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/advanced/scripting/security.rst)).

## What Blender's switches do

Method: a harmless test file with a registered text block and three drivers. The text block and one driver would write marker files if executed.

| Start mode | Text block | Python driver | Simple driver (`frame*2`) |
|---|---|---|---|
| `--disable-autoexec` | Blocked **[M]** | Blocked **[M]** | Evaluated by the restricted evaluator **[M]** |
| No flag, factory settings | Blocked **[M]** | Blocked **[M]** | Evaluated **[M]** |
| `--enable-autoexec` | **Ran** **[M]** | **Ran** **[M]** | Evaluated **[M]** |
| `--disable-autoexec`, but a script calls `open_mainfile(use_scripts=True)` | **Ran** **[M]** | **Ran** **[M]** | – |

Further findings:

- **`--offline-mode` is not a network block.** A Python socket to an external host still connected. **[M]** Cut the network outside Blender.
- **File content can leak into the GLB.** A `.blend` that referenced an image outside its folder was exported with that image embedded byte for byte. **[M]** Tested with PNG only.
- **Failures are silent.** Missing libraries and Python exceptions give exit code 0. **[M]** Use `--python-exit-code` and check the log and output.
- Freestyle rendering runs its line-style scripts even when auto-execution is off ([manual](https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/advanced/scripting/security.rst)). Preview rendering must not enable it.
- Always use `--factory-startup`, so that user add-ons and preferences do not load.

## Threats by input

| Input | Threats | Main controls |
|---|---|---|
| `.blend` | Parser exploit, embedded scripts, external paths, resource exhaustion, hidden data (texts, unused images, personal paths) | Isolation, patched LTS, no auto-run, allow-list scan |
| Python | Anything the user account can do | Do not run in CI. Review as code. Run locally only after reading |
| Recipe JSON | Extreme values, very large output | JSON Schema, numeric bounds, output budgets |
| GLB | Parser exploits, external URIs, decompression bombs, script injection through strings | Validate, re-export from source, viewer hardening |
| Images | Decoder exploits, metadata with location data, copyright | PNG and JPEG only in sources; KTX2 only in files our pipeline produces; re-encode; strip metadata |
| CI configuration | Stolen tokens, poisoned cache | Rules below |

## GLB parser risk

- Native glTF parsers have a steady flow of flaws: [cgltf](https://nvd.nist.gov/vuln/detail/CVE-2026-112018) (heap write), [Assimp](https://nvd.nist.gov/vuln/detail/CVE-2026-129477) (local file read through `buffers[].uri`) and [VTK](https://nvd.nist.gov/vuln/detail/CVE-2025-57107) (heap overflow).
- [Gitea](https://nvd.nist.gov/vuln/detail/CVE-2026-28737) had stored cross-site scripting through `extensionsRequired` in a glTF file. Names and `extras` must be shown as text, never as HTML.
- [three.js before r188](https://nvd.nist.gov/vuln/detail/CVE-2026-160787) had prototype pollution in several model loaders, published 2026-12-29. `GLTFLoader` is not among those named. Use r188 or later and only `GLTFLoader`.
- An NVD keyword search for libktx, "draco mesh", meshoptimizer and glTFast found no entries. That is not evidence of safety.
- glTFast 6.21 fixed overrunning buffer reads and invalid sparse indices ([changelog](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.22/changelog/CHANGELOG.html)). Its extra safety checks are off by default in version 6; `GLTFAST_SAFE` turns them on ([setup](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Documentation~/ProjectSetup.md)).

### GLB acceptance rules (proposal)

| Check | Rule |
|---|---|
| Container | Correct magic number, declared length equals file size, one JSON and at most one BIN chunk |
| URIs | No `uri` in buffers or images: prevents tracking requests and path tricks |
| Extensions | Allow-list; unknown entries in `extensionsRequired` fail |
| Budgets | File size, nodes, triangles, textures, texture pixels, **decoded** size |
| Bounds | Every accessor inside its buffer view, finite numbers, bounding box near the building's footprint |
| Strings | Length limit; `extras` only from a fixed schema |
| Conformance | Khronos [glTF-Validator](https://github.com/KhronosGroup/glTF-Validator), Apache-2.0. The latest tagged release is a 2024 pre-release, but the repository is active |

## CI design options

| Option | Security | Effort and cost | Verdict |
|---|---|---|---|
| A. Static checks only, no Blender in CI | Best | Low | First stage, but cannot prove that the GLB matches the source |
| **B. GitHub-hosted runner, `pull_request`, Blender in a container without network** | Good: ephemeral VM plus container | Low; standard runners are [free for public repositories](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) | **Recommended** |
| C. Self-hosted runner | Poor: GitHub says self-hosted runners should almost never be used for public repositories ([secure use](https://docs.github.com/en/actions/reference/security/secure-use)) | Medium | Reject |
| D. Maintainers open files locally | Poor: exposes personal machines | None | Reject as routine. Reviewers look at CI previews |
| E. Separate service with micro-VMs | Best isolation with processing | High | Only if B is outgrown |

### Recommended pipeline (proposal)

| Stage | Runs | Rights |
|---|---|---|
| 1. Static gate | File types, sizes, paths, `.blend` header version, JSON Schema | Read-only token, no secrets |
| 2. Untrusted export | Pinned Blender image. Input mounted read-only, one empty output folder | No token, secrets or network inside the container |
| 3. Validate | GLB acceptance rules, in a **separate job** that never opens the `.blend` | Read-only token |
| 4. Review | A person looks at preview images and statistics | – |
| 5. After merge | Stages 2 and 3 again from the merged source | Same limits as before |
| 6. Publish | Copies validated GLB files only | The only job with deployment rights |

Container flags for stage 2: [`--network none`](https://docs.docker.com/engine/network/drivers/none/), `--read-only`, `--cap-drop ALL`, `--security-opt no-new-privileges`, a non-root user, memory, CPU and process limits, and a short timeout.

```
blender -b --factory-startup --disable-autoexec --offline-mode \
  --python-exit-code 1 input.blend -P /opt/vn/export.py -- /out/model.glb
```

`export.py` comes from the image, never from the pull request. Before exporting it should reject:

- text blocks and Python drivers
- unexpected libraries, and any path from `bpy.utils.blend_paths()` that leaves the building folder

Both can be listed with auto-run disabled **[M]**, but the scan runs *after* parsing. It finds policy violations; it does not protect against parser exploits.

### GitHub Actions rules

| Rule | Source |
|---|---|
| Use `pull_request`: forks get a read-only token and no other secrets | [GitHub](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) |
| Do not use `pull_request_target`. It is now blocked by default in public repositories; keep it that way | Same |
| Treat artifacts from other workflows as untrusted data | Same |
| Use `actions/checkout` v7, which refuses fork code in privileged workflows, and set `persist-credentials: false` | [GitHub changelog](https://blog.github.com/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout/); second part **[I]** |
| Read-only default token; pin actions by lockfile or full commit SHA | [GitHub](https://docs.github.com/en/actions/reference/security/secure-use) |
| Require approval before workflows run for first-time contributors | **[I]** |
| Set explicit job timeouts; the platform limit is 6 hours | [Limits](https://docs.github.com/en/actions/reference/limits) |

## Guidance for people who download models

1. Keep **Auto Run Python Scripts** off and never choose to allow scripts for project files. No project file needs them.
2. Use a current patch release of a supported Blender version.
3. Offer GLB as the default download and `.blend` as the option for editing.
4. State clearly that contributed files are checked automatically but not guaranteed safe.

## Residual risk

- An unknown parser exploit can control stage 2. It can then forge its own GLB, but should reach neither tokens nor other buildings' output if jobs are separated. Export one contributor's change per container. **[I]**
- The same exploit still threatens anyone who opens the published `.blend`. CI cannot remove that risk.

## Unverified

- NVD entries were read through the NVD API; the linked detail pages refused automated access.
- Blender in the described container: the flags were not tested, and measurements were made on Windows without a container.
- Whether formats other than PNG can be used to copy local files into a GLB.
- Whether GitHub-hosted runners offer built-in outbound network control on free plans. The design does not depend on it.
