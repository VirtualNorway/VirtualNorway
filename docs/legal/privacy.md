# Privacy and security-sensitive objects

Research date: 2026-12-30. Legal research, **not legal advice**. Policies here are **Proposed, needs owner approval**.

## 1. Summary

| Topic | Position |
|---|---|
| Exterior model of an ordinary home | Usually low risk, but can be personal data when linked to an address or resident. Allowed without personal details. |
| Private interiors | Not accepted. |
| Reference photos with faces or plates | Clean before upload, to GitHub *and* to AI services. |
| Contributor data | Minimal, but Git history is permanent. Say so before the first contribution. |
| Military and protected objects | Not modelled. Specific Norwegian prohibitions apply. |

## 2. Legal basis

| Rule | Content (paraphrased) | Source |
|---|---|---|
| Personal data | Anything that can be linked directly or indirectly to a person. The Data Protection Authority's examples include recognisable images, a postal address without a name and a car registration number. | [Datatilsynet](https://www.datatilsynet.no/rettigheter-og-plikter/personopplysninger/) |
| Household exemption | Does not apply to a public project: it covers only purely personal or family activity. | [personopplysningsloven § 2](https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_2) |
| Expression exemption | Partial exemption for journalistic, academic, artistic and literary purposes. Do not rely on it as a default. | [§ 3](https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_2) |
| Legitimate interests | Processing is allowed when necessary for a legitimate interest that is not overridden by the individual's interests. | [GDPR Art. 6(1)(f)](https://gdpr-info.eu/art-6-gdpr/) |
| Right to one's own image | Publishing a photo of a person needs consent, with exceptions, for example where the person is less important than the main content. | [åndsverkloven § 104](https://lovdata.no/dokument/NL/lov/2018-06-15-40) |
| Images online | Even where consent is not required, recognisable people still mean personal data and an assessment is needed. | [Datatilsynet](https://www.datatilsynet.no/personvern-pa-ulike-omrader/internett-og-apper/bilder-pa-nett/) |

**Interpretation:** a building model is data about a *thing*. It becomes data about a *person* when it reveals something about identifiable residents, which is most likely for detached houses with an address and distinctive private details. We found no Datatilsynet guidance on 3D building models.

## 3. Residential buildings

| Allowed | Not allowed |
|---|---|
| Exterior visible from public ground | Interiors, and views through windows |
| Massing from open data | Names on doors, letterboxes or bells |
| Generic window and curtain materials | Vehicles, belongings, toys, laundry, pets |
| Municipal building ID | Owner, resident, purchase price or occupancy |
| | Alarm boxes, cameras, locks, routines or access details |
| | Back gardens or facades visible only from private ground or by drone |

- Detached homes: simplified model by default; detailed only when architecturally or historically relevant, or with the owner's consent.
- An owner or resident may ask for simplification without giving detailed reasons. Default response: replace with massing.
- For people with a protected address or a threat situation, act the same day and keep the case out of the public log.

**Interiors:** public interiors only with the operator's permission, after copyright review ([copyright.md](copyright.md)) and a security check. No private homes at launch, even with consent, because consent can be withdrawn and copies cannot be recalled.

## 4. Reference photographs

| Step | Requirement |
|---|---|
| Capture | From public ground. Avoid people; choose quiet hours. |
| Before upload | Blur or remove faces, plates, names and views into homes. Strip EXIF, GPS and device serials. |
| AI processing | Use cleaned images only. The contributor's AI provider receives the data; check training opt-out. |
| Storage | Prefer not storing references in Git. Store a link, date, photographer and licence. |
| Textures | Check again for reflections of people and readable notices. |
| Retention | Delete raw images when the model is accepted, unless they are published deliberately. |

Blurring must happen **before** the first commit. Removing a file later does not remove it from Git history, forks or clones.

## 5. Security-sensitive objects

### Verified rules

| Rule | Content (paraphrased) |
|---|---|
| [Act 21 June 2017 no. 88, § 3](https://lovdata.no/dokument/NL/lov/2017-06-21-88) | Prohibits recording **or otherwise using** information about specified protected objects, and about specified areas where disclosure could harm national security. Whoever controls the object may permit it. |
| Same Act, § 6 | Intentional or negligent breach: fine or up to one year's imprisonment. |
| [Regulation 22 June 2018 no. 951](https://lovdata.no/dokument/SF/forskrift/2018-06-22-951) | Governs airborne sensors. Ordinary cameras may be used over restricted areas unless a special camera ban applies; other sensors, such as laser scanning, need a permit there. NSM publishes a map, but may leave some areas out. |
| [Security Act § 7-1](https://lovdata.no/dokument/NL/lov/2018-06-01-24) | Ministries designate protected objects and infrastructure. The Act applies mainly to public bodies and to businesses made subject to it (§§ 1-2, 1-3). |

NSM explains the drone rules and links to the restricted-area map on [its sensor page](https://nsm.no/fysisk/luftbarne-sensorsystemer/).

**Interpretation:** § 3 of the 2017 Act is not limited to aerial photos, so a published model could be "use" of information. We cannot see a complete list of protected objects. Policy must therefore be cautious by category, not only by list.

### Proposed category policy

| Category | Policy |
|---|---|
| Military sites, intelligence and police security facilities | Exclude completely, including massing beyond what the open source dataset shows |
| Prisons, courts' secure areas, emergency control rooms | Massing only |
| Power, water, telecoms, data centres, fuel, transport control | Massing only; no equipment, access or function labels |
| Government offices, Parliament, embassies, royal residences | Exterior visible from public ground at moderate detail after maintainer review; no roof plant, barriers, cameras or guard positions |
| Hospitals, schools, stations, airports | Exterior only; no internal layouts |
| Anything an authority asks us to remove | Unpublish first, assess afterwards |

Do **not** publish a list of what was withheld for security reasons, or label an object as "sensitive" in public metadata. Use the neutral status `massing_only`.

## 6. Contributor data

| Data | Purpose | Proposal |
|---|---|---|
| Git name and e-mail | Authorship, DCO | Recommend a pseudonym and GitHub no-reply address |
| DCO sign-off | Evidence of rights | The [DCO](https://developercertificate.org/) itself states that the record is public and kept indefinitely. Say this in the contribution guide. |
| Credit name | CC BY attribution | Contributor chooses name, pseudonym or no credit |
| AI tool used | Provenance | Tool and version only; no prompts or chat logs |
| Building permissions | Evidence | Store privately; publish only a reference number |

- Deletion requests: we can change credits and future releases, but not other people's copies. Whether refusal to rewrite Git history is defensible needs legal review.
- The website should use no analytics cookies at launch. Map tiles, fonts and scripts from third parties expose visitors' IP addresses; self-host where possible.
- A controller must be named before launch. While there is no legal entity, that is probably the owner personally (**interpretation**).

## 7. Before launch

1. Short privacy notice covering contributors, visitors and people linked to buildings.
2. Written legitimate-interest assessment for building models and reference photos.
3. Simple record of processing; decide whether a DPIA is needed.
4. Contact address and the takedown procedure in [copyright.md](copyright.md#7-takedown-procedure-proposed).
5. CI checks for EXIF and GPS, and a reviewer checklist for faces, plates and names.

## 8. Questions for a lawyer or authority

1. Datatilsynet: when does a detailed 3D model of a detached home become personal data, and is legitimate interest sufficient?
2. NSM: does § 3 of the 2017 Act apply to models made from open public data, and how can a volunteer project check an object without a published list?
3. Can the § 3 expression exemption in the Personal Data Act cover a cultural reconstruction project?
4. How should erasure requests be handled for Git history and DCO records?
5. Do criminal or tort rules on privacy add limits for private homes? Not researched: **Unverified**.
