# Documentation Index

This directory turns Structural Spectrography into a durable research and product-design hub. The docs separate theory, artifact contracts, product architecture, integration planning, evidence discipline, and roadmap execution.

## Documents

| Document | Purpose |
| --- | --- |
| [`research-charter.md`](research-charter.md) | Program thesis, research questions, evidence posture, and boundaries. |
| [`formal-framework.md`](formal-framework.md) | Core definitions, invariants, transform families, and observer-frame model. |
| [`artifact-contracts.md`](artifact-contracts.md) | Artifact families, schema responsibilities, metadata requirements, and versioning rules. |
| [`golden-fixtures.md`](golden-fixtures.md) | Golden fixture generation, hash semantics, and review rules. |
| [`conformance.md`](conformance.md) | v0.1 compatibility requirements for implementation repos. |
| [`visualization-grammar.md`](visualization-grammar.md) | Scientific visualization grammar, encoding rules, and failure modes. |
| [`visualization-workbench.md`](visualization-workbench.md) | Spectrography Workbench panel model and prototype acceptance criteria. |
| [`visual-identity.md`](visual-identity.md) | Deck, figure, and workbench visual identity rules. |
| [`figure-patterns.md`](figure-patterns.md) | Reusable scientific figure patterns for papers, decks, and prototypes. |
| [`deck-review-structural-spectrography-methodology.md`](deck-review-structural-spectrography-methodology.md) | Review and corrected language for the first NotebookLM methodology deck. |
| [`product-suite.md`](product-suite.md) | Product modules, buyer-facing surfaces, integration lanes, and promotion gates. |
| [`integration-map.md`](integration-map.md) | Cross-repo map across InvariantDynamics and Resonance Systems workspaces. |
| [`roadmap.md`](roadmap.md) | Research-to-product execution sequence. |
| [`claim-discipline.md`](claim-discipline.md) | Evidence classes, allowed claims, unsafe claims, and review requirements. |
| [`glossary.md`](glossary.md) | Controlled vocabulary for spectrography, observer frames, fields, and products. |
| [`governance.md`](governance.md) | Repository hygiene, artifact policy, review rules, and contribution boundaries. |
| [`research/README.md`](research/README.md) | Index for research notes, papers, experiments, and literature reviews. |
| [`products/README.md`](products/README.md) | Index for product briefs, modules, and GTM-aligned surfaces. |
| [`systems/README.md`](systems/README.md) | Index for system architecture and domain adapters. |

## Generated-Material Source Packs

| Source pack | Purpose |
| --- | --- |
| [`../notebooklm/README.md`](../notebooklm/README.md) | NotebookLM-ready technical and scientific source pack for Structural Spectrography. |

## Repository Roles

| Layer | Owning repo |
| --- | --- |
| Theory and artifact contract hub | `structural-spectrography` |
| Security implementation | [`soc-mesh`](https://github.com/InvariantDynamics/soc-mesh) |
| Sensor and observer station substrate | [`horizon-sensor-package`](https://github.com/InvariantDynamics/horizon-sensor-package) |
| Neural observer-frame lab | [`neural-geometry`](https://github.com/InvariantDynamics/neural-geometry-mitnc) |
| Structural observability predecessor | [`structural-observability`](https://github.com/InvariantDynamics/structural-observability-mitnc) |
| Typed semantic product surface | [`typed-world-platfrom`](https://github.com/InvariantDynamics/typed-world-platfrom) |
| Portfolio planning | [`product-planning`](https://github.com/InvariantDynamics/product-planning) |

## Documentation Standard

- State scope and non-goals before roadmap claims.
- Use stable names for artifacts, schemas, and products.
- Link implementation repos only when the referenced capability exists or is explicitly marked planned.
- Mark every claim as established, implemented, plausible, speculative, or rejected.
- Keep raw datasets, telemetry, model payloads, and generated artifacts out of Git unless they are small, synthetic, and explicitly approved.
