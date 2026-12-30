# Contribution workflow and onboarding

Status: **Proposed** ([ADR-0020](../decisions/ADR-0020-contribution-workflow.md)). The `vn` command and Blender kit described here **do not exist yet**. This is the design and the draft text for the guides.

## The path

Buildings are contributed to the repository of their municipality, at first `Oslo`. Tools, viewer and components are contributed to `VirtualNorway` ([which repository?](../architecture/repository.md#which-repository)).

```mermaid
sequenceDiagram
  participant C as Contributor
  participant T as vn or Blender kit
  participant G as GitHub
  participant R as Reviewer
  C->>T: find a building
  C->>G: claim (issue)
  T->>C: starter file: ground, outline, heights
  C->>C: model by hand or with agent
  C->>T: check and preview
  C->>G: pull request
  G->>G: isolated export, checks, renders
  G-->>C: report
  R->>G: look at images and report
  R->>G: approve and merge
  G->>G: publish
  G-->>C: permanent page with name
```

| Step | Rule |
|---|---|
| Claim | Issue form with building ID. Label `claimed`; reminder after 14 days, released after 21 without activity. Saying "still on it" renews |
| Two people want the same | First claim wins; second is offered a neighbour or a review role |
| Start | Guide data only from licensed open sources; never OpenStreetMap shapes |
| Submit | One building. Template asks: sources, own photos, AI use, what is assumed, rights to everything |
| Sign-off | [Developer Certificate of Origin](https://developercertificate.org/) line; the kit adds it |
| Review | Within seven days. Reviewer sees images, numbers and evidence |
| After merge | Live in about 15 minutes; comment with the permanent link |
| Problem later | Error report or revert; earlier versions stay in history |

Discussions are for questions and ideas, and are open only in `VirtualNorway` so that they stay in one place. Issues in each municipality are for tasks and claims, Projects for the maintainer's overview. No external chat at first: a silent chat looks worse than none.

## Commands

`vn` is one Python program using only the standard library. It runs with an installed Python 3.11+ or with the Python inside Blender. The Blender kit calls the same code from buttons.

| Command | Purpose | Version |
|---|---|---|
| `vn doctor` | Finds Blender, checks versions, explains problems | First |
| `vn find <text or place>` | Building by address, name or position | First |
| `vn start <id>` | Fetches the area, creates folder and `guide.blend` | First |
| `vn open <id>` | Opens Blender without automatic scripts | First |
| `vn check <id>` | All checks, same as CI | First |
| `vn render <id>` | Contact sheet | First |
| `vn preview [id]` | Local viewer with your model; `--pr` for a pull request | First |
| `vn submit <id>` | Branch, commit, pull request text | Second |
| `vn detach <id>` | Recipe to `.blend`, once | With recipes |
| `vn library search <text>` | Components and materials | With recipes |
| `vn world build` | Terrain, baseline, manifest; needs extra tools | Maintainers |

**Why Python and not TypeScript or .NET?** Blender brings Python along. Any other choice would give artists an extra installation. Web developers use `npm` scripts and never need `vn`.

## Guides

### Blender artist
1. Install Blender 5.2 LTS and the Virtual Norway kit.
2. Choose "Find building", type an address, press "Start".
3. Model between the guides. Keep the facade towards the front view.
4. Press "Check", then "Preview in world".
5. Submit with "Submit" or upload the folder on GitHub's website.

No Node.js, no terminal, no knowledge of coordinates.

### AI-assisted contributor
1. Install Blender, Git and your agent. Run `vn start` with a building; it fetches the right part of the municipality's repository.
2. Ask for a building with the [example prompt](../architecture/ai-agents.md#example-prompts).
3. Read the dossier critically. **You** know whether the facade has seven or eight bays.
4. Let the agent model and check. Look at the renders beside your photos.
5. Submit under your own name and state the tool used.

Run the agent with limited rights. Do not let it open other people's `.blend` files unattended.

### Web developer
Clone `VirtualNorway`. Node.js, `npm install`, `npm run dev`. A tiny test world is included. No Blender, Python or Oslo data.

### Unity developer
Download the canonical GLB from a building page, install Unity glTFast, drag the file in. For several buildings, put them under one root turned 180° around Y. Show the credit line.

### Historian or local expert
Open the building page, choose "Improve facts", edit the form or JSON on GitHub, add your source. The check tells you if something is missing. No installation.

### Photographer
Take facades straight on, in even light, without people or number plates, with something of known size in view. Offer them under CC BY 4.0 or CC0. Link them in an issue; they are not stored in the repository.

### Without GitHub
Not supported at first. An e-mail address for corrections is listed; a maintainer enters them. If more than about 20 a month arrive, that justifies a form.

### Reviewer
Read the report, compare images with sources, check rights status, ask for the smallest necessary change. Do not download the `.blend`. Target: 20 minutes.
