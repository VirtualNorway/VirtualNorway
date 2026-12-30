# Critical evaluation and risks

## The uncomfortable summary

- **The technology is the easy part.** Two projects have already put Oslo in a browser with open data, and one of them ships an AI skill for adding cities.
- **The hard parts are lawful sources, reviewers' time and people who stay.**
- The long-term vision of all Norway in detail is **not realistic by hand modelling**. It is realistic as good automatic baseline plus a few thousand cared-for buildings, and that is still something nobody offers today.

| Is it… | Assessment |
|---|---|
| Technically unrealistic? | Pilot: no. Nationwide baseline: possible, limited by data. Nationwide detail: yes |
| Financially unsustainable? | No, if assets avoid paid traffic and AI stays with contributors |
| Too dependent on AI? | It would be if models were free AI creations. Recipes, measured data and human approval reduce that. The project must also work with no AI at all |
| Legally problematic? | Yes, in three places: modern architecture, footprints, reference images |
| Hard to scale? | Files scale further than reviewers do |
| Hard to maintain? | Main danger is unnecessary own tools: generator, viewer, `vn`, kit, builder. Each needs a reason. Every extra municipality repository also adds updates, so none is created without a maintainer |
| Hard for contributors? | Blender plus GitHub is a high threshold. The kit and small non-3D tasks lower it |
| Duplicating others? | The viewer does. The building archive does not |
| Over-engineered? | The brief leans that way: many engines, agents, historical layers. The proposal cuts Unity package, SDK, MCP servers, LFS, submodules, 3D Tiles and database from the first version |

## Ten largest risks

Likelihood and impact: L low, M medium, H high.

| # | Risk | L | I | Mitigation | Alternative | Experiment |
|---|---|---|---|---|---|---|
| 1 | **Too few contributors.** Comparable projects depend on a handful | H | H | Small tasks, fast visible result, local angle, personal invitations | Continue as curated solo project; join worldhood or 3D Model Repository | POC 15; stop signal after three months |
| 2 | **No good footprints under a permissive licence** | M | H | Ask Kartverket; combine Microsoft, heights and building points | Block volumes; owner accepts ODbL layer | POC 01, before any builder is written |
| 3 | **3D models of protected architecture infringe copyright** | M | H | Expired rights first, traffic light, takedown | Written permissions; plain volumes | Lawyer opinion; Snøhetta request |
| 4 | **Reviewer overload**, increased by AI submissions | H | M | Checks before people, one open building per newcomer, recipe diffs | Pause intake; municipality maintainers | Measure minutes in POC 10, 12 |
| 5 | **Too few lawful reference images.** Street View, orthophotos and most archives are excluded | H | M | Contributors photograph; pilot within walking distance; Commons images after licence check | Photo walks; agreements with museums | POC 06 notes every missing view |
| 6 | **AI produces convincing but wrong buildings** | H | M | Dossier, evidence per part, counts checked, human approval | Manual and recipe only | POC 06, three methods |
| 7 | **One-person dependency**, legally and practically | M | H | Second administrator, mirror, written handover | Host organisation or association | Test: second person publishes alone |
| 8 | **Malicious file harms users or publishing** | L | H | Three zones, patched Blender, no scripts, clear warnings | Offer only GLB downloads | Attack files in POC 11 |
| 9 | **Repository outgrows Git** | M | M | Caps, recipes, no GLB, one repository per municipality | Split Oslo; object storage for models | Weekly size measurement |
| 10 | **Phones cannot handle it** | M | M | Low budgets, compressed textures, baseline first | Desktop focus, video and images on phones | POC 14 |

### Others to watch

| Risk | L | I | Response |
|---|---|---|---|
| Open data is restricted for security reasons | M | H | Keep dated copies with licence proof; follow Geovekst. Do not resist a legal restriction |
| An official open 3D dataset makes our baseline obsolete | M | L | Good news: replace the baseline, keep the models |
| Roof shapes poor from 1 m data | M | M | Community chooses roof type; test 0.25 m model |
| Blender changes break files or scripts | M | M | Pinned LTS, GLB archive of everything |
| Unity import changes | L | L | Plain GLB, one manual test per profile change |
| Protected object is modelled | L | H | Exclusion by category, quick removal, no public list |
| Residents object | M | M | Exterior only, simplification on request |
| Accounts or services end | L | H | Mirror, open formats |
| Tool building replaces content | H | M | Every tool must serve a building already waiting for it |
| Licence choice regretted | L | H | Decide carefully once; lawyer first |

## What would change the recommendation

- **Kartverket opens footprints or 3D buildings:** drop own footprint work.
- **POC 01 fails and Kartverket declines:** the owner must choose between ODbL buildings and lower quality. That is the largest open fork in the plan.
- **Lawyer confirms § 31 covers 3D:** Bjørvika and the Opera House become possible.
- **POC 06 shows AI saves no human time:** keep the design, change the message from "AI-native" to "AI-friendly".
- **worldhood wants Oslo:** consider delivering buildings and data to them instead of maintaining a viewer.
