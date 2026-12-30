# Personas and use cases

Personas are assumptions until real contributors have been interviewed or observed (see POC 15 in the [experiments](../roadmap/proof-of-concepts.md)).

| Persona | Wants | Has | Must not need |
|---|---|---|---|
| **Visitor** | Look around Oslo, find their own street | Phone or laptop | An account |
| **Resident** | Correct a wrong height, roof or colour | Local knowledge | Git, Blender |
| **Blender artist** | Model one building well and be credited | Blender | Node.js, GIS knowledge |
| **AI-assisted contributor** | Have an agent do most of a building | Own AI subscription, computer | A specific AI provider |
| **Web developer** | Improve the viewer | Node.js | Blender, Unity |
| **Unity developer** | Drop a correct building into a scene | Unity | Knowledge of the web viewer |
| **Historian** | Add dates, names and sources | Archives, citations | 3D skills |
| **Photographer** | Give usable reference images | Camera | 3D skills |
| **Reviewer** | Judge a contribution in minutes | Domain knowledge | Opening Blender for every pull request |
| **Maintainer** | Keep it running in spare time | Limited hours | Manual publishing steps |

## Core use cases

| ID | Use case | Main path | Critical failure to handle |
|---|---|---|---|
| UC-1 | Explore | Open site → area loads → move → click building → read panel | Slow network or weak GPU: show the baseline, never a blank page |
| UC-2 | Share | Copy link → recipient sees same view and selection | Building replaced since: link still resolves |
| UC-3 | Improve a building in Blender | Pick → claim → open starter file → edit → check → pull request | Two people claim the same building |
| UC-4 | Improve a building with an agent | Same as UC-3, driven by a skill with human checkpoints | Agent invents a facade: evidence class exposes it |
| UC-5 | Report an error | "Report" in panel → prefilled issue | No GitHub account: documented limitation in first version |
| UC-6 | Add verified facts | Edit `building.json` in GitHub's web editor → automatic check | Fact without source: rejected with explanation |
| UC-7 | Review | Read generated report and renders → approve | Untrusted code never runs with secrets |
| UC-8 | Publish | Merge → affected files rebuilt → live | Bad release: restore the previous manifest |
| UC-9 | Reuse in Unity | Download GLB → import → correct size and orientation | Compression the importer lacks |
| UC-10 | Take down | Rights holder or resident complains → hidden fast → assessed | Copies already in Git history |
