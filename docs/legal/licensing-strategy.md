# Licensing strategy

Research date: 2026-12-30. Legal research, **not legal advice**.

**Status: Proposed, needs owner approval. No licence files have been added to the repository, and nothing here grants any rights yet.**

## 1. Recommendation

| Layer | Proposed licence |
|---|---|
| Platform code, tools, CI | Apache-2.0 |
| Unity package C# code | MIT |
| Blender add-ons and scripts that use `bpy` | GPL-3.0-or-later |
| Original models, textures and documentation | CC BY 4.0 |
| Original factual metadata | CC0 1.0 |
| Assets with input under other terms | Keep and record the source licence; never relabel |
| OpenStreetMap data | Separate ODbL layer only; **no OSM geometry in building models** |

This confirms the initial preference, with three changes: GPL for `bpy` code, OSM isolation, and an express statement that the content licence covers only *our* rights, not the architect's (see [copyright.md](copyright.md)).

## 2. Licence comparison

| Licence | Suited to | Commercial use | Share-alike | Attribution | Fit |
|---|---|---|---|---|---|
| MIT | Code | Yes | No | Keep notice | Good; no express patent grant |
| [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | Code | Yes | No | Keep notices, state changes, NOTICE file | Best for the platform: express patent licence |
| GPL-3.0 | Code | Yes | Yes, when distributed | Keep notices | Only for `bpy` code; unsuitable for the Unity package |
| AGPL-3.0 | Server code | Yes | Yes, also network use | Keep notices | Deters embedding; conflicts with the reuse goal |
| [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) | Data, content | Yes | No | None | Good for facts |
| [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) | Content, databases | Yes | No | Yes | Best for models |
| CC BY-SA 4.0 | Content | Yes | Yes, adaptations | Yes | Creates doubt for games and combined scenes |
| [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) | Databases | Yes | Yes, derivative databases | Yes | Required for OSM-derived databases; not for models |
| [NLOD 2.0](https://data.norge.no/nlod/en/2.0) | Norwegian public data | Yes | No | Yes | Inbound only; works with CC BY 4.0 |

Notes:

- Creative Commons [advises against](https://creativecommons.org/faq/) its licences for software, but accepts CC0 for it.
- From version 4.0, CC licences also cover database rights.
- CC BY 4.0 section 2(a)(5) forbids technical measures that stop recipients using the licensed material. Shipping models inside DRM-protected stores is a question for the lawyer.
- CC0 cannot fully remove Norwegian moral rights, because [§ 5](https://lovdata.no/dokument/NL/lov/2018-06-15-40) allows only limited waiver. CC0 has a fallback licence for such cases.
- GPL and AGPL summary points, and Apache-2.0's one-way compatibility with GPLv3, come from general knowledge. The GNU licence list refused our fetch: **Unverified this session**.

## 3. Proposal per asset class

| Asset class | Proposed licence | Conditions and reasons |
|---|---|---|
| Application source code | Apache-2.0 | Patent grant; widely accepted |
| Blender scripts using `bpy` | GPL-3.0-or-later | Blender states that published scripts using its Python API must be GPL-compliant. Keep in a separate folder. |
| Blender add-ons | GPL-3.0-or-later | Same |
| Python libraries without `bpy` | Apache-2.0 | Keep reusable logic here |
| `.blend` source models | CC BY 4.0 | A user's own Blender output is not covered by Blender's GPL. Check embedded scripts and appended third-party assets. |
| Generated meshes | CC BY 4.0, subject to inputs | Purely automatic conversion may add no new copyright |
| GLB models | CC BY 4.0 | Licence and credit embedded; see [attribution.md](attribution.md) |
| Unity package | Code MIT, assets CC BY 4.0 | No GPL code in the package. Include third-party notices. |
| Textures | CC BY 4.0 if original | CC0 or CC BY inputs only; no CC BY-SA, NC or ND |
| Materials, node groups | CC BY 4.0 | CC0 preferred for simple shared presets |
| Building metadata | CC0 for facts we collected | Data extracted from an NLOD or CC BY database keeps its attribution duty and **cannot be relabelled CC0** |
| Databases, catalogue | CC0 for our own compilation; mixed sources carry source terms per field | [§ 24](https://lovdata.no/dokument/NL/lov/2018-06-15-40) database right may exist |
| Documentation | CC BY 4.0 | Code samples under Apache-2.0 |
| Reference photographs | CC BY 4.0 or CC0 from the photographer | Otherwise link only, no redistribution |
| AI-generated assets | CC BY 4.0 *to the extent rights exist*, with an AI flag | See section 5 |
| Derived geodata, NLOD or CC BY source | CC BY 4.0 with source credit | NLOD section 9 lists CC BY 4.0 as compatible |
| Derived geodata, OSM source | ODbL 1.0 | See section 4 |

**Blender sources:** the wording above comes from search extracts of the [Blender licence page](https://www.blender.org/about/license/), [FAQ](https://www.blender.org/support/faq/) and [manual](https://docs.blender.org/manual/en/latest/getting_started/about/license.html). These sites refused automated fetches, so **a person should confirm it**. The [GNU FAQ](https://www.gnu.org/licenses/gpl-faq.html) independently says that program output is generally not covered by the program's licence, and that code using an interpreter's GPL bindings must be GPL-compatible.

**Accepted inbound licences:** CC0, public domain, CC BY 4.0, CC BY 3.0 and NLOD 2.0. **Rejected for models:** NC, ND, CC BY-SA, ODbL, "free for personal use", editorial-only and unknown.

## 4. OpenStreetMap

### What the ODbL says

- A *Derivative Database* that is publicly used must be under ODbL (section 4.4).
- A *Produced Work*, defined with examples such as images, audiovisual material, text and sounds, may carry other terms. It needs a notice (4.3), and the underlying derivative database must be offered (4.4 c, 4.6).
- A *Collective Database* may combine independent databases without share-alike spreading (4.5 a).

### Is a 3D model a Produced Work?

**No authoritative answer found.** The ODbL does not list 3D models, and no OSMF guideline we read decides it.

| Source | What it suggests |
|---|---|
| [OSMF Produced Work guideline](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Produced_Work_-_Guideline) | The test is whether the result is intended for extracting the original data. If so, it is a database. |
| [OSMF Attribution Guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) | A Produced Work used to recreate substantial OSM data is treated as a Derivative Database. |
| [OSMF Substantial guideline](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Substantial_-_Guideline) | Under 100 features is insubstantial, but repeated small extracts count as one large one. |
| [3D Model Repository issue 112](https://github.com/fossgis/3dmr/issues/112), December 2026 | OSM community members consider a single model *likely* a Produced Work. Discussion only; unresolved. |

**Interpretation:** one artistic model based on an OSM outline is probably a Produced Work. A georeferenced, city-wide set of accurate footprints in GLB, published for reuse, looks much more like a database. Virtual Norway aims at the second, so relying on the Produced Work argument is unsafe.

> **Reconciled 2026-12-30.** Reading the OSMF guidelines again for our exact case showed that option D is weaker than it looks: replacing single OSM buildings with independent models mixes one feature type within a region, and a region is at least a country. See [ADR-0012](../decisions/ADR-0012-baseline-footprints.md).

### Handling options

| Option | How | Effect | Verdict |
|---|---|---|---|
| A. No OSM in models | Footprints and heights from NLOD or CC BY sources, or own survey | Models stay CC BY 4.0 | **Recommended** |
| B. Isolated context layer | OSM roads, paths or trees in a separate ODbL dataset and tile set, joined only by reference | Fits the [Collective Database guideline](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Collective_Database_Guideline_Guideline) if each feature type in a region is all OSM or all non-OSM | **Allowed as an add-on** |
| C. OSM fills gaps in buildings | Mix sources within the building layer | Share-alike can reach the whole building layer | **Do not use** |
| D. Separate ODbL buildings | Whole regions with OSM-only buildings, labelled ODbL | Legally cleaner, but splits the asset library | Fallback for areas without open data |
| E. Ask OSMF | Write to the Licensing Working Group | Could settle the question; no guaranteed reply | Do in parallel |

Practical rules:

- Comparing our data with OSM is acceptable, but corrections must come from another source ([OSMF FAQ, section 4](https://osmfoundation.org/wiki/Licence/Licence_and_Legal_FAQ)).
- OSM IDs may be stored as references. Do not copy heights, outlines or tags into CC BY or CC0 files.
- CI should reject any building manifest that lists OSM as a geometry source.

## 5. AI-generated content

**Ownership under provider terms**

| Provider | Output ownership | Restrictions worth noting |
|---|---|---|
| Anthropic | [Consumer terms](https://www.anthropic.com/legal/consumer-terms) (effective 2025-10-08) assign Anthropic's rights in outputs to the user; [commercial terms](https://www.anthropic.com/legal/commercial-terms) say the customer owns them | User must have rights to inputs; no building competing products or models |
| OpenAI | [Terms](https://openai.com/policies/row-terms-of-use/) (effective 2026-01-01): user owns output as between the parties | No claiming output is human-made; no competing models. This is the rest-of-world version; EEA users should check the European one. |
| Google | [Terms](https://policies.google.com/terms) (effective 2026-07-30): Google does not claim ownership of generated original content | No misleading claims of human authorship; limits on using output to develop AI models |
| GitHub Copilot | [Terms, section J](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service) (effective 2026-04-27): GitHub claims no ownership | User must check third-party licences; input and output may train models unless opted out |

These terms only settle matters between user and provider. They do not make the output copyrightable or non-infringing.

**Copyright in AI output in Norway**

- **Law:** § 2 requires an expression of original and individual creative effort.
- **Law:** in [Prop. 41 LS (2025–2026)](https://www.regjeringen.no/no/dokumenter/prop.-41-ls-20252026/id3154279/) the Ministry said it was too early to draw the line between human works and AI output, and left it to the courts and later assessment.
- **Interpretation:** purely AI-generated models probably have no copyright. AI-assisted models may, to the extent a person made creative choices. For unprotected assets the CC BY attribution duty may be unenforceable.

**Policy (Proposed):**

1. Record `authorship`: `human`, `ai-assisted` or `ai-generated`, plus tool and version.
2. License as "CC BY 4.0, to the extent copyright or related rights exist". Never claim more.
3. Contributors confirm they had the right to use every input, including reference images.
4. A human reviews each asset for similarity to third-party models.
5. Tell reusers that model-training restrictions in provider terms bind the *contributor's* account use. Whether they can affect downstream users is a lawyer question.

## 6. Contributor agreement: DCO or CLA

| | [DCO 1.1](https://developercertificate.org/) | CLA |
|---|---|---|
| What it does | Contributor certifies the right to submit under the stated licence | Contract granting the project specified rights |
| Friction | Low: `Signed-off-by` line | High: signature and records |
| Relicensing later | Needs each contributor's consent | Possible if the CLA grants it |
| Needs a legal entity | No | In practice yes |
| Community trust | High | Often lower |
| Weak point | Written for source code; "created by me" fits AI output poorly | Heavy administration |

**Recommendation: DCO plus a mandatory asset provenance manifest; no CLA.** The manifest adds what the DCO lacks: sources, source licences, AI use, building copyright status and photographer.

GitHub's terms (section D.6) also provide that contributions come in under the repository's licence, but only where a licence notice is present. **So do not accept outside contributions until licence files are approved.**

Known costs:

- Changing the content licence later will be hard. Decide carefully now.
- Sign-offs are permanent and public; see [privacy.md](privacy.md).
- Employers may own rights in contributions. Contributors should confirm permission.

## 7. Approval checklist

| Decision for the owner | Proposal |
|---|---|
| Apache-2.0 or MIT for the platform | Apache-2.0 |
| CC BY 4.0 for models | Yes |
| GPL-3.0-or-later for `bpy` code | Yes |
| OSM excluded from building models | Yes |
| DCO, no CLA | Yes |
| Attribution name | "Virtual Norway contributors" |

After approval: add `LICENSES/` following the [REUSE specification](https://reuse.software/spec-3.3/), then a contribution guide and the DCO check.

## 8. Questions for a lawyer

1. Does a city-wide GLB set with accurate footprints form a database under § 24 or the ODbL?
2. Can we license AI-assisted models as CC BY "to the extent rights exist" without misleading users?
3. Does CC BY 4.0 section 2(a)(5) cause problems for games on DRM-protected platforms?
4. Is the DCO effective for non-code assets and under Norwegian law, or is a short tailored declaration better?
5. Does a CC0 dedication work as intended given § 5?
6. Who should hold the project's rights and liabilities before a legal entity exists?
