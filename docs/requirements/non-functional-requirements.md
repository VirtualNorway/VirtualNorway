# Non-functional requirements

Numeric targets marked **[H]** are hypotheses. They become binding only after the benchmark in [POC 14](../roadmap/proof-of-concepts.md).

| ID | Area | Requirement | Verification |
|---|---|---|---|
| NFR-PERF-01 | Performance | 60 fps median on a mid-range laptop, 30 fps on a mid-range phone in the pilot **[H]** | Scripted camera path |
| NFR-PERF-02 | Performance | First useful view within 5 s on 20 Mbit/s and 10 MB transferred **[H]** | Throttled browser test |
| NFR-PERF-03 | Performance | Peak browser memory under 500 MB on phones **[H]** | Diagnostics overlay |
| NFR-COST-01 | Cost | No recurring cost beyond the domain through R1 | Monthly review |
| NFR-COST-02 | Cost | No paid service that can bill without a hard limit | Configuration review |
| NFR-PORT-01 | Portability | Published site works from any static file server | Test under plain HTTP server |
| NFR-PORT-02 | Portability | Tooling works on Windows, macOS and Linux | CI matrix |
| NFR-PORT-03 | Portability | Web work needs only Node.js; model work needs only Blender and the kit | Clean-machine test |
| NFR-ACC-01 | Accuracy | Placement error against source footprint under 0.25 m and 0.2° **[H]** | Automated comparison |
| NFR-ACC-02 | Accuracy | Coordinate conversion agrees with Kartverket within 1 mm | Fixed test vectors |
| NFR-REPRO-01 | Reproducibility | Same inputs and pinned tools give the same published hashes, or differences are explained | Double build in CI |
| NFR-SEC-01 | Security | Contributed content never runs with secrets or write permission | Workflow audit |
| NFR-SEC-02 | Security | Pinned dependencies and actions | Automated check |
| NFR-LEGAL-01 | Legal | Nothing is published without recorded source and licence | Automated check |
| NFR-LEGAL-02 | Legal | Takedown request hides an item within 72 hours | Annual drill |
| NFR-PRIV-01 | Privacy | No analytics cookies, no personal data beyond contributor credit | Review |
| NFR-LONG-01 | Longevity | Every model also exists in an open interchange format (GLB) | Automated check |
| NFR-LONG-02 | Longevity | At least two people can publish and administer before R1 is promoted widely | Governance review |
| NFR-A11Y-01 | Accessibility | Non-3D interface meets WCAG 2.2 AA | Audit |
| NFR-CONTR-01 | Contribution | First-time contributor goes from clone to local preview in under 30 minutes **[H]** | POC 15 |
| NFR-CONTR-02 | Contribution | Work on one building downloads under 200 MB including tooling, excluding Blender **[H]** | Measured in CI |
