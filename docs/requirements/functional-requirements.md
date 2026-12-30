# Functional requirements

Identifiers are permanent: a dropped requirement is marked withdrawn, never renumbered.

**Stage** is the first stage where the requirement applies: `POC` proof of concept, `MVP` smallest complete contribution cycle, `R1` first public release, `MT` medium term, `LT` long term. **Priority** within that stage: Must, Should, Could.

## Viewer

| ID | Requirement | Stage | Priority | Rationale | Acceptance criterion |
|---|---|---|---|---|---|
| FR-VIEW-01 | Show an interactive 3D area with terrain and buildings | POC | Must | Core promise | Pilot area renders from published files in current Chrome, Edge, Firefox and Safari |
| FR-VIEW-02 | Orbit and fly by mouse, keyboard and touch | POC | Must | Exploration | Each input type alone can reach any point in the area |
| FR-VIEW-03 | Load the world only through a manifest | POC | Must | Hosting can move without viewer changes | Changing one base URL serves all assets from another origin |
| FR-VIEW-04 | Select and highlight a building | MVP | Must | Entry to everything else | Click or tap selects the visible building, including when geometry is merged |
| FR-VIEW-05 | Building panel: name, quality, accuracy, contributors, sources, licence, downloads, "improve this" | MVP | Must | Definition of success | Every field is shown or explicitly "unknown" |
| FR-VIEW-06 | Permanent attribution for data sources | MVP | Must | Licence condition | Visible without interaction on every screen size |
| FR-VIEW-07 | Shareable link to camera and selection | MVP | Must | Sharing drives contribution | Reload restores position within 0.1 m and heading within 0.1° |
| FR-VIEW-08 | Loading progress and failure handling | MVP | Must | Static hosting on mobile networks | A blocked model leaves its baseline visible and the scene usable |
| FR-VIEW-09 | Load near, unload far | R1 | Must | Bounded memory | A 10-minute flight ends within 10% of steady-state memory |
| FR-VIEW-10 | Search places and addresses | R1 | Should | People look for their own house | Exact address in the covered area found in under 1 s |
| FR-VIEW-11 | Walking mode with ground collision | R1 | Should | Street-level value of detail | Eye height kept at 1.7 m above terrain and bridges |
| FR-VIEW-12 | Camera bookmarks and north reset | R1 | Should | Orientation for new visitors | At least five bookmarks in the pilot |
| FR-VIEW-13 | Graphics presets and full screen | R1 | Should | Wide device range | Preset change without reload |
| FR-VIEW-14 | Quality colour overlay | R1 | Should | Shows where help is needed | All levels distinguishable without relying on colour alone |
| FR-VIEW-15 | Keyboard operation, reduced motion, text alternative | R1 | Must | Accessibility | Panel, search and building list work by keyboard and screen reader |
| FR-VIEW-16 | Diagnostics overlay (frame time, draw calls, memory) | POC | Should | Budgets need measurements | Values exportable as JSON |
| FR-VIEW-17 | Sun position by date and time | MT | Could | Useful and cheap | Matches a published ephemeris within 1° |
| FR-VIEW-18 | Weather, seasons, snow | LT | Could | Atmosphere | Defined when scheduled |
| FR-VIEW-19 | VR and AR | LT | Could | Reach | Defined when scheduled |
| FR-VIEW-20 | Guided tours and educational content | LT | Could | Schools and museums | Defined when scheduled |
| FR-VIEW-21 | Traffic, public transport, pedestrians, multiplayer, AI guides | LT | Could | Long-term ambition; needs a backend or live data | Defined when scheduled |

## Building pages

| ID | Requirement | Stage | Priority | Rationale | Acceptance criterion |
|---|---|---|---|---|---|
| FR-PAGE-01 | Permanent URL per building: `/b/{id}/` | MVP | Must | Contributors share their work | URL survives renames, address changes and model replacement |
| FR-PAGE-02 | Static page for every building with its own model or verified facts | R1 | Must | Search discovery without a server | Page readable with JavaScript disabled |
| FR-PAGE-03 | No separate page for untouched baseline buildings | R1 | Must | Hundreds of thousands of near-empty pages would exhaust static hosting and look like spam to search engines | Their link opens the viewer with the panel |
| FR-PAGE-04 | Show evidence class and source per fact | R1 | Must | P5 | No fact is displayed without its class |
| FR-PAGE-05 | Download `.blend` and GLB of the exact displayed version | MVP | Must | Openness | Downloaded hash matches the manifest |
| FR-PAGE-06 | Contribution history | R1 | Should | Recognition | Lists contributors and links to pull requests |
| FR-PAGE-07 | Readable aliases, for example `/oslo/bjorvika/` | R1 | Could | Friendlier links | Redirect to the permanent URL or area view |
| FR-PAGE-08 | Norwegian and English interface | R1 | Should | Local residents are contributors | Interface text is externalised from the first commit |
| FR-PAGE-09 | Before/after and version comparison | MT | Could | Recognition, review | Two versions viewable side by side |

## Contribution

| ID | Requirement | Stage | Priority | Rationale | Acceptance criterion |
|---|---|---|---|---|---|
| FR-CON-01 | Create a starter `.blend` for any baseline building | MVP | Must | Removes the GIS barrier | File opens with footprint, terrain patch and height guide correctly placed |
| FR-CON-02 | One command checks a contribution locally with the same rules as CI | MVP | Must | No surprises in review | Same input gives the same verdict locally and in CI |
| FR-CON-03 | Preview a local model in the world | MVP | Must | Immediate reward | Visible in the local viewer within 30 s of saving |
| FR-CON-04 | Claim by issue, released after 21 days without activity | R1 | Should | Avoid duplicate work | Second claim is rejected with a link to the first |
| FR-CON-05 | Pull request report with renders, sizes, checks and licences | MVP | Must | Review in minutes | Posted without the contributor's code having write access |
| FR-CON-06 | Map or list of buildings needing work | R1 | Should | Discovery | Filter by quality, area and difficulty |
| FR-CON-07 | Report an error from the viewer | MVP | Should | Residents | Opens an issue prefilled with building, version and camera |
| FR-CON-08 | Edit facts without 3D tools | R1 | Must | Historians | Facts file editable in GitHub's web interface |
| FR-CON-09 | Agent-readable instructions and skills | MVP | Must | P4 | Same task documented independently of the AI tool |
| FR-CON-10 | Credit per building and per component | MVP | Must | Recognition and CC BY | Credit appears in panel, page and GLB metadata |
| FR-CON-11 | Revert a building to an earlier version | R1 | Must | Moderation | One reviewed commit restores it |
| FR-CON-12 | Statistics and community challenges | MT | Could | Motivation | Generated from Git history |
| FR-CON-13 | Contribution without a GitHub account | MT | Could | Reach | Only after demonstrated demand |

## World data

| ID | Requirement | Stage | Priority | Rationale | Acceptance criterion |
|---|---|---|---|---|---|
| FR-DATA-01 | Generate terrain from open elevation data | POC | Must | Foundation | Height error against source under 0.25 m (95th percentile) |
| FR-DATA-02 | Generate a volume for every building in the area | POC | Must | P6 | No missing building against the chosen footprint source |
| FR-DATA-03 | Permanent building identifiers independent of external registers | MVP | Must | Registers and maps change | Reimport of updated source data keeps identifiers |
| FR-DATA-04 | A detailed model replaces its baseline without overlap | MVP | Must | Progressive improvement | No duplicate geometry in the footprint |
| FR-DATA-05 | Record source, licence and evidence class for all inputs | MVP | Must | P5, legal | Check fails when missing |
| FR-DATA-06 | Water, roads, and trees from open data | R1 | Should | Minimum convincing scene | Present throughout the pilot |
| FR-DATA-07 | Rebuild only what changed | R1 | Should | Scaling, cost | One building change rebuilds that building and its tile only |
| FR-DATA-08 | Buildings may have a start and end date | MVP | Should | Avoid later redesign | Optional fields exist and validate; no user interface |
| FR-DATA-09 | Historical world states | LT | Could | Vision | Defined when scheduled |

## Reuse

| ID | Requirement | Stage | Priority | Rationale | Acceptance criterion |
|---|---|---|---|---|---|
| FR-REUSE-01 | One model source produces web and Unity output | MVP | Must | Single source of truth | Same source commit recorded in both |
| FR-REUSE-02 | Published GLB imports into Unity at correct scale and orientation | POC | Must | Unity target | Reference model within 1 mm and 0.1° |
| FR-REUSE-03 | Unity helper package with placement and credits | MT | Could | Convenience | Installable without project account |
| FR-REUSE-04 | Run an independent instance | R1 | Should | Openness | Fork publishes with documented settings only |
