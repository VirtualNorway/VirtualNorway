# AI-assisted modelling and agent conventions

Research date: 2026-12-30. Many cited papers are preprints, and authors usually test their own systems. "Judgement" marks our own assessment; "Unverified" marks what we could not confirm.

## Answer

**The AI premise is realistic if agents fill in a structured description of a building and ordinary code builds the geometry. It is not realistic to expect a free-form agent to deliver accurate buildings unchecked.**

| Question | Short answer |
|---|---|
| Can agents build recognisable buildings? | Yes. [3,788 Manhattan buildings](https://arxiv.org/abs/2612.07444) were reconstructed at about $1.77 each |
| Are they accurate? | Overall shape can be good. Facade accuracy was not measured there, and other work finds clear counting and placement errors |
| What makes the difference? | Reference data, a building toolkit, tested instructions and automatic checks, more than the choice of model |
| What is our bottleneck? | Legally usable facade photos, then human review time (judgement) |

## Evidence

### Closest precedent: New York with agents

[Building New York City with Agents](https://arxiv.org/abs/2612.07444) (Stanford and Google, December 2026) follows nearly the workflow we plan: collect references, write a specification, generate building code with a toolkit, then compile, check and render in a loop.

Results on 50 held-out buildings:

| Setup | 3D overlap (IoU) | Footprint overlap | Cost per building |
|---|---|---|---|
| Strong model alone | 0.794 | 0.853 | $18.35 |
| Cheaper model + harness | 0.778 | 0.878 | $1.70 |
| Same + distilled skills | 0.824 | 0.938 | **$1.58** |
| Strong model + harness | **0.856** | **0.939** | $20.22 |

- A cheap model with the harness and distilled skills beat an expensive model alone, at under a tenth of the cost.
- 85 merged skills worked better than 368 or 1,421 unmerged ones. Curate, do not accumulate.
- **Limits:** overlap was measured against a coarse city model, so it says nothing about windows or ornament. Neighbours were built separately despite shared walls, which matters for Oslo's closed blocks.
- It used Mapillary street imagery and aerial images. [Our licensing review](dataset-licensing-matrix.md) marks Mapillary as "ask first" for AI analysis and geometry.

### Benchmarks

| Study | Finding | Meaning for us |
|---|---|---|
| [Visual-to-executable buildings](https://arxiv.org/abs/2611.03143) (Nov 2026) | Structured intermediate succeeded in 95% of facade-tile cases; direct code in 68% | **Use a facade specification, not free code** |
| Same | After two rounds of visual feedback: floors 86% correct, doors 81%, windows per floor 80% | Counts still need human confirmation |
| [SELFPro](https://arxiv.org/abs/2612.25137) (Dec 2026) | One photo to an editable floor-and-bay layout. Window layout F1 0.95, against 0.92 for a strong general model, in 21 s instead of 181 s | Both work on near-frontal, unobstructed photos; the specialised tool is mainly faster |
| [SVI2LoD3](https://arxiv.org/abs/2608.29992) (Aug 2026) | From Mapillary photos, 77% of windows detected; doors over-detected; scale errors from uncalibrated images | Never take dimensions from photos alone |
| [Zero-shot LoD3](https://isprs-archives.copernicus.org/articles/XLVIII-1-W6-2025/59/2025/) (2025) | Openings: 84% precision, 79% recall; windows more reliable than doors | Consistent with the above |
| [BlenderWorld](https://arxiv.org/abs/2610.23986) (Oct 2026) | Best model scored 81 on architecture and interiors. An agent's self-check could confirm a wrong dimension | Checks must be independent of the agent |
| [P3D-Bench](https://arxiv.org/abs/2606.11152) (2026) | Best model about 0.8 on semantics, about 0.35 on geometry | "Looks right" does not mean "is right" |
| [3DCodeBench](https://arxiv.org/abs/2606.01057) (2026) | Feeding errors back raised the overall script success rate from 70% to 97%. Failures were mostly Blender 5.0 API changes | Pin the Blender version; hide its API behind our toolkit |
| [DreamHouse](https://arxiv.org/abs/2603.24866) (2026) | Best joint structural and visual pass rate on timber frames was 7% | Do not ask for real construction |
| [BlenderGym](https://arxiv.org/abs/2504.01786) (CVPR 2025) | Models well behind humans in 3D editing | Older models; the direction still holds |

There is little ground truth for detailed facades. [GT-LOD3](https://github.com/gdslab/GT-LOD3-Benchmark), described as the first such benchmark, has 32 reference buildings. **Nobody has tested any of this on Oslo's murgårder.** We need our own small test set.

Earlier systems that shaped the field: [3D-GPT](https://arxiv.org/abs/2310.12945), [SceneCraft](https://arxiv.org/abs/2403.01248), [CityCraft](https://arxiv.org/abs/2406.04983), [LL3M](https://arxiv.org/abs/2508.08228) (multi-agent Blender code, qualitative results), [FaçAID](https://arxiv.org/abs/2406.01829) and [Google's inverse procedural buildings](https://arxiv.org/abs/2501.17044) (point cloud to parameters).

## What AI can reliably reconstruct

| Aspect | AI alone | Evidence | Recommended method |
|---|---|---|---|
| Position, footprint, height | Poor | Scale errors in SVI2LoD3 | **Deterministic**, from map and height data |
| Roof form | Partial | No photo-to-roof accuracy study found | **Deterministic** where data allows; human picks the type otherwise |
| Number of floors | Good, not certain | 86% correct | AI proposes; check against height and OSM levels |
| Windows per floor | Medium | 80% correct; 77% detected | AI proposes, person confirms |
| Window and door layout | Good on frontal photos | F1 0.92-0.95 on 100 test facades | AI fills the grid, code places elements |
| Doors and shopfronts | Weak | Doors over-detected and less reliable | Person confirms |
| Window type | Medium | SELFPro beat a general model on pane structure | Choose from the component library |
| Materials and colours | Plausible, approximate | No Oslo-relevant accuracy study found | Choose from a fixed palette |
| Architectural style | Probably good for broad classes (judgement) | No Oslo test found | Suggest from year, area and photo |
| Decoration | Poor to medium | The visual-to-executable method does not handle complex decoration | Standard components; manual work on landmarks |
| Unseen sides | **Invented** | Completed rather than reconstructed | Mark as "assumed" in metadata |

## Method comparison

Ratings are judgements based on the linked sources.

| Method | Accuracy | Editable | Reproducible | Needs | Browser fit | Role |
|---|---|---|---|---|---|---|
| **Specification + building toolkit** | As good as its input | High | High | Normal PC | Excellent | **Main method** |
| Free-form Blender scripts by agents | Variable | Medium | Medium | Normal PC, AI subscription | Good after checks | Unusual shapes |
| Manual Blender | High with good references | High | Low | Skill and time | Good after optimisation | Landmarks |
| Roof reconstruction from laser data | High on dense scans | Medium | High | Suitable open data | Excellent | Baseline |
| Photogrammetry | High where photographed | Low | Medium | Many photos, usually a GPU | Heavy | Reference, sculptures |
| Gaussian splatting | High visual, weak as geometry | Low | Medium | GPU, many photos | Heavy | Reference only |
| Image-to-3D models | Plausible, not measured | Low | Low | Often 6-24 GB GPU memory | Needs clean-up | Props and ornament only |
| Monocular depth | Approximate | n/a | Medium | GPU helps | n/a | Reading aid |

### Tools and licences

| Tool | Licence | Notes | Verdict |
|---|---|---|---|
| [roofer](https://github.com/3DBAG/roofer) | GPL-3.0 | Good results at [about 10 points/m²](https://3dbag.github.io/roofer/); open Oslo data is coarser | Test |
| [City3D](https://github.com/tudelft3d/City3D), [PolyFit](https://github.com/LiangliangNan/PolyFit) | GPL-3.0 | See [prior art](existing-solutions.md) | Fallback |
| [COLMAP](https://github.com/colmap/colmap) | BSD | Standard camera alignment | Recommend to contributors |
| [Meshroom](https://github.com/alicevision/Meshroom) | MPL-2.0 | Graphical workflow | Recommend to contributors |
| [OpenDroneMap](https://github.com/OpenDroneMap/ODM) | AGPL-3.0 | Drone images; flight and privacy rules apply | Optional |
| [gsplat](https://github.com/nerfstudio-project/gsplat), [Spark](https://github.com/sparkjsdev/spark) | Apache-2.0 / MIT | Training and Three.js display. glTF now has a [ratified splat extension](https://github.com/KhronosGroup/glTF) | Later experiment |
| [Original Gaussian Splatting code](https://github.com/graphdeco-inria/gaussian-splatting) | Non-commercial | | **Avoid** |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | MIT; some dependencies have own terms | Linux, 24 GB GPU memory | Props only |
| [TripoSR](https://github.com/VAST-AI-Research/TripoSR), [TripoSG](https://github.com/VAST-AI-Research/TripoSG) | MIT | TripoSR needs about 6 GB | Props only |
| [Stable Fast 3D](https://github.com/Stability-AI/stable-fast-3d) | Stability community licence | Commercial use limited | Avoid |
| [SAM 3D Objects](https://github.com/facebookresearch/sam-3d-objects) | Custom SAM licence | [Better building shapes than TRELLIS](https://arxiv.org/abs/2512.22452) from overhead images, without metric accuracy | Review licence first |
| **Hunyuan3D** | [Tencent licence](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE) | See below | **Prohibit** |
| [Depth Anything 3](https://github.com/ByteDance-Seed/Depth-Anything-3) | Code Apache-2.0; largest weights non-commercial | Choose Apache weights | Reading aid |
| [MapAnything](https://github.com/facebookresearch/map-anything) | Apache-2.0 | Use the Apache weights | Reading aid |

**Hunyuan3D:** the licence excludes the EU, the UK and South Korea. Norway is not named, since it is in the EEA but not the EU. However, section 5(c) also bars using or displaying *outputs* outside the permitted territory. A public website reaches the EU, so contributors should not submit Hunyuan3D output. This is our reading, not legal advice.

## Where deterministic methods should win

| Task | Why |
|---|---|
| Position, scale, footprint, terrain contact | Measured data exists; errors are visible and spread to neighbours |
| Shared walls in closed blocks | Agents working one building at a time do not coordinate |
| Repeated windows and floors | Exact repetition is trivial for code |
| Export, levels of detail, compression, naming | Must be identical every time |
| Validation | Agents can approve their own mistakes |
| Mass generation of the baseline | Free to rerun, reviewable as code |

Use AI for reading photos and documents, proposing a specification, choosing components, adding new parametric components, and writing documentation.

## Recommended workflow

1. The tool creates a work package: footprint, height, neighbours and allowed references.
2. A person or agent fills in the facade specification: floors, bays, components, materials, and what is assumed.
3. The toolkit builds the model in a pinned Blender version, running in the background.
4. Automatic checks cover size, position, floating parts, triangle count and licences.
5. Fixed-camera images are rendered.
6. A person compares them with the references and approves.

The specification is small, readable and easy to compare in Git. It can be rebuilt when components improve, and filled in by hand, so **AI stays optional**.

| Cost driver | Estimate |
|---|---|
| AI cost per building | $1.6-20 in the New York study; ours is unknown |
| Human review | Probably the real limit for one maintainer (judgement). Measure it in the pilot |

### Pilot test

Ten buildings of different types, each made three ways: by hand, by agent with the toolkit, and by free-form agent. Record time, cost, floor and window count errors, height error, file size and review minutes. Continue with agents only if the toolkit route saves total human time.

## Blender MCP and security

MCP servers let an agent control a running Blender. Useful for exploration, but not needed for our workflow.

| Server | Facts | Concern |
|---|---|---|
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) (formerly blender-mcp) | Community project, 42,531 stars, GPL-3.0 since v2.4.0 | The README warns that it runs arbitrary Python. Two published flaws: [code injection](https://nvd.nist.gov/vuln/detail/CVE-2026-10688) and [path traversal](https://nvd.nist.gov/vuln/detail/CVE-2026-66004), the latter fixed in commit 30a3308 |
| [Blender Lab MCP server](https://www.blender.org/lab/mcp-server/) (official) | [Listed as a Claude connector](https://claude.com/connectors/blender). Blender 5.1+, GPL-3.0, no authentication, warns that generated code runs without guards ([third-party review](https://www.developersdigest.tech/mcp-servers/blender-mcp)) | Details are second-hand; the official page blocked automated reading |

**Policy proposal:**

- Default to Blender in the background with our scripts. MCP is a personal choice, never a requirement.
- Treat `.blend` files and scripts from others as untrusted code.
- Never run contributed scripts with secrets or write access in CI.
- Recommend a virtual machine or a separate user account for agent-driven Blender.

See [asset-security.md](asset-security.md) for file handling.

## Agent conventions

### AGENTS.md

An open format [stewarded by the Agentic AI Foundation](https://agents.md/) under the Linux Foundation, used by over 60,000 projects according to its site.

| Tool | Reads AGENTS.md? | Note |
|---|---|---|
| OpenAI Codex | [Yes](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Combines files from root to current folder; 32 KiB default limit |
| GitHub Copilot | [Yes](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) | Nearest file wins. Code review reads the version in the pull request branch, so outsiders can change it |
| Claude Code | [Yes, conditionally](https://code.claude.com/docs/en/memory) | Recent versions read it only when no `CLAUDE.md` exists |
| Gemini CLI | [Only if configured](https://geminicli.com/docs/cli/gemini-md/) | Defaults to `GEMINI.md`; set `context.fileName` |
| Cursor, Jules and others | [Listed as supporting it](https://agents.md/) | Not checked individually |

**Recommendation:** one short `AGENTS.md`, plus a `CLAUDE.md` containing only `@AGENTS.md` for older versions. Avoid symbolic links, which are unreliable on Windows.

Keep it short: [one study](https://arxiv.org/abs/2602.11988) found that context files generally did not improve success and raised cost by about 20%.

### Agent Skills

An [open standard](https://agentskills.io/specification) that began at Anthropic. A skill is a folder with a `SKILL.md` file. Required fields are `name` (up to 64 characters, matching the folder) and `description` (up to 1,024). Optional folders are `scripts/`, `references/` and `assets/`. The standard does not fix a location.

| Tool | `.agents/skills` | `.claude/skills` | Other |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/skills) | Yes | Not documented | |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | Yes | Not documented | `.gemini/skills` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | Yes | Yes | `.github/skills` |
| [Claude Code](https://code.claude.com/docs/en/skills) | Not documented | Yes | |

**Recommendation:** keep the originals in `.agents/skills/` and generate a copy in `.claude/skills/`, with a CI check that they match.

Curated skills help: [SkillsBench](https://arxiv.org/abs/2602.12670) measured about 16 percentage points higher pass rates on average, though some tasks got worse. Skills that models wrote for themselves gave no average benefit. Start with two or three and test each.

### MCP or command line?

| Study | Result | Caveat |
|---|---|---|
| [Scale Labs](https://labs.scale.com/blog/mcp-vs-cli) | No general winner. Cost per solved task favoured MCP for one model ($18.9 against $25.1) and command line for another ($12.8 against $25.2) | 50 tasks |
| [Scalekit](https://www.scalekit.com/blog/mcp-vs-cli-use) | Command line used far fewer tokens (1,365 against 44,026 on the simplest task) and succeeded 25 of 25 times, against 18 of 25 | Vendor test of one server; all failures were connection timeouts |

**Recommendation: command line first.** The choice does not rest on these mixed results. The same commands serve people, CI and every agent, and there is no server to run or secure. Add MCP later only as a thin layer, if users ask.

## Confidence and open points

| Statement | Confidence |
|---|---|
| Specification plus deterministic building beats free code for regular facades | High |
| Agents can produce useful regular Oslo buildings with a toolkit | Medium-high; untested on Oslo |
| Agents can handle landmarks and rich ornament well | Low |
| Costs stay near the New York figures | Low |
| Tool support for AGENTS.md and skills | High today; changes quickly |

**Unverified:** whether the New York code will be released; official Blender MCP details; how well any facade method handles Oslo's building types.
