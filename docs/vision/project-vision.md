# Vision, principles and scope

**Building Norway together.** Virtual Norway is an open-source, community-driven 3D reconstruction of Norway, powered by open geospatial data, Blender and artificial intelligence. It starts with Oslo.

## What it is

A shared digital representation of Norway that anyone can explore in a browser, download, correct, extend and reuse. Baseline geometry comes from open data. People, with or without AI agents, replace it building by building with better models.

The product is the **contribution cycle**, not the renderer: someone improves one building, it is checked and reviewed, and everyone sees it under the contributor's name.

## Principles

| # | Principle | What it rules out |
|---|---|---|
| P1 | As open as law and practicality allow | Assets that only work inside this project |
| P2 | Contribution comes first | Requiring a cloud subscription, AI subscription or Unity licence |
| P3 | One building is a complete unit of work | Needing to understand the whole system to fix a roof |
| P4 | AI is first-class and optional | Dependence on one provider; AI-only workflows |
| P5 | Accuracy is stated, never implied | AI guesses presented as facts |
| P6 | Useful before it is detailed | Waiting for hand-made models before publishing |
| P7 | Costs stay near zero until usage proves otherwise | Infrastructure built for hypothetical scale |
| P8 | Built to last decades | Formats or services that cannot be left |

### Evidence classes (P5)

Every stated property and modelled feature carries one of these:

| Class | Meaning |
|---|---|
| `measured` | Survey or LiDAR measurement, by the project or a named dataset |
| `authoritative` | From an official register |
| `verified` | Documented by a citable architectural or historical source |
| `photo-inferred` | Read from an identified, permitted image |
| `ai-assumed` | Proposed by an AI model without direct evidence |
| `manual-approximation` | Estimated by a person |
| `artistic` | Deliberate interpretation |
| `historical-reconstruction` | Reasoned reconstruction of a past state |

A class can only be raised by adding a source, never by editing the label alone.

## Scope

| In scope now | Designed for, not built | Out of scope |
|---|---|---|
| Present-day exterior of a small Oslo area | Whole Oslo, other cities, nationwide | Real-time operational digital twin |
| Terrain, water, simple roads, buildings, trees | Past and planned states of buildings | Survey-grade or engineering use |
| Static web viewer | Multiplayer, VR, guided tours, traffic | Interiors of private homes |
| Reuse of models in Unity | Other engines through glTF | A game |
| GitHub-based contributions | Contribution without a GitHub account | Central AI generation paid by the project |

## What makes it different

The reasoning and evidence are in [existing solutions](../research/existing-solutions.md). In short: Google and Microsoft have better coverage but closed content; OpenStreetMap has open data but only simple 3D; national city models are open but have no community path to detailed, editable, attributed buildings. Virtual Norway fills that last gap.
