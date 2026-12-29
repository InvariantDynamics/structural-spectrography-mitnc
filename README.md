# Structural Spectrography

Structural Spectrography is the research and product-design hub for converting structural system dynamics into time-frequency, modal, and observer-frame artifacts. The program treats systems as evolving fields of identities, agents, sensors, privileges, interactions, measurements, and controls. Spectrography turns those evolving fields into analyzable signals while preserving provenance, cadence, missingness, confidence, calibration, and observer-frame bias.

This repository is not the primary runtime implementation repo. It is the coordination layer for theory, artifact contracts, product architecture, evaluation design, cross-repo integration, and publication-quality documentation.

## Current Status

Status: early research and product architecture hub.

Implemented elsewhere:

- [`soc-mesh`](https://github.com/InvariantDynamics/soc-mesh) contains the first deterministic Structural Spectrography implementation for security structural features, including DFT/STFT, controls, deterministic corpus generation, and the `soc-mesh spectrography identity-compromise` artifact CLI.
- [`horizon-sensor-package`](https://github.com/InvariantDynamics/horizon-sensor-package) contains edge sensors and observer-station concepts that can feed structural observations into future spectrography surfaces.
- [`neural-geometry`](https://github.com/InvariantDynamics/neural-geometry-mitnc) contains adjacent observer-frame fidelity, structural neural observability, and Horizon Geometry Lab research architecture.

This repo currently contains the foundational paper:

- [`observer_frame_substrates_typedworld_foundational_paper.docx`](observer_frame_substrates_typedworld_foundational_paper.docx)

## Boundary

In scope:

- Formal language for structural spectrography, observer frames, field sequences, transforms, controls, and artifact contracts.
- Research plans, claim discipline, experimental designs, validation criteria, and publication-ready notes.
- Product-suite planning for spectrography modules that can become standalone products or integrated into SOC Mesh, Horizon, TypedWorld, DSSM systems, and domain-specific observer stations.
- Cross-repository architecture and integration maps.
- Schemas and golden artifact contracts for implementations to consume.

Out of scope for this repository:

- Production runtime services.
- Customer deployments.
- Raw telemetry, model weights, private datasets, secrets, or large generated artifacts.
- Domain-specific implementation code unless deliberately promoted from a product repo into a shared reference package.

## Reading Order

1. [`docs/README.md`](docs/README.md) - documentation index and repo map.
2. [`docs/research-charter.md`](docs/research-charter.md) - thesis, scope, evidence posture, and research questions.
3. [`docs/formal-framework.md`](docs/formal-framework.md) - core concepts, data model, transform families, and invariants.
4. [`docs/artifact-contracts.md`](docs/artifact-contracts.md) - expected artifact families and schema responsibilities.
5. [`docs/golden-fixtures.md`](docs/golden-fixtures.md) - deterministic fixture generation and hash review rules.
6. [`docs/conformance.md`](docs/conformance.md) - v0.1 compatibility requirements for implementation repos.
7. [`docs/visualization-grammar.md`](docs/visualization-grammar.md) - scientific visualization grammar and encoding rules.
8. [`docs/visualization-workbench.md`](docs/visualization-workbench.md) - first Spectrography Workbench product-view specification.
9. [`docs/visual-identity.md`](docs/visual-identity.md) - deck, figure, and workbench visual identity rules.
10. [`docs/figure-patterns.md`](docs/figure-patterns.md) - reusable scientific figure patterns.
11. [`docs/deck-review-structural-spectrography-methodology.md`](docs/deck-review-structural-spectrography-methodology.md) - review and corrected language for the first NotebookLM methodology deck.
12. [`docs/product-suite.md`](docs/product-suite.md) - product modules and integration surfaces.
13. [`docs/integration-map.md`](docs/integration-map.md) - cross-repo dependency and handoff map.
14. [`docs/roadmap.md`](docs/roadmap.md) - staged research-to-product execution path.
15. [`docs/claim-discipline.md`](docs/claim-discipline.md) - evidence classes and forbidden overclaims.
16. [`docs/glossary.md`](docs/glossary.md) - controlled vocabulary.
17. [`docs/governance.md`](docs/governance.md) - contribution, review, and artifact hygiene rules.

NotebookLM source pack:

- [`notebooklm/README.md`](notebooklm/README.md) - upload order and source-pack rules for generating scientific and technical materials.

## Core Invariants

- Missing data is not zero. Missingness must be explicit in masks, confidence intervals, or blind-spot reports.
- A source is not a domain. Source systems, domains, surfaces, and observer frames must remain separate in artifacts.
- Every transform must preserve enough metadata to reproduce or falsify the result: cadence, window, normalization, feature schema, provenance, and transform version.
- Control artifacts are first-class. Null, permutation, phase-surrogate, destructive-projection, and domain-specific controls are required before product claims harden.
- Spectrography is observer-frame indexed. No spectrogram is frame-neutral.
- Product claims must remain weaker than the evidence class.

## Cross-Repo Anchors

| Repo | Role |
| --- | --- |
| [`soc-mesh`](https://github.com/InvariantDynamics/soc-mesh) | First security spectrography implementation and artifact CLI. |
| [`horizon-sensor-package`](https://github.com/InvariantDynamics/horizon-sensor-package) | Sensor plane, observer stations, structural observations, edge topology signals. |
| [`neural-geometry`](https://github.com/InvariantDynamics/neural-geometry-mitnc) | Observer-frame fidelity and structural neural observability research. |
| [`structural-observability`](https://github.com/InvariantDynamics/structural-observability-mitnc) | Earlier structural observability theory, decision geometry, experiments, and historiography. |
| [`distributed-knowledge-mesh`](https://github.com/InvariantDynamics/distributed-knowledge-mesh) | Mesh intelligence, topology, surrogate-state, and knowledge substrate patterns. |
| [`typed-world-platfrom`](https://github.com/InvariantDynamics/typed-world-platfrom) | TypedWorld platform concepts and product workflow surfaces. |
| [`typedworld.ai`](https://github.com/InvariantDynamics/typedworld.ai) | External TypedWorld narrative and site language. |
| [`interferometric-systems-intelligence`](https://github.com/InvariantDynamics/interferometric-systems-intelligence) | Interferometric structural observability and calibration-first product lineage. |
| [`crypto-dssm`](https://github.com/InvariantDynamics/crypto-dssm) | Domain-specific DSSM patterns and cryptographic/market structural surfaces. |
| [`health-dssm`](https://github.com/InvariantDynamics/health-dssm) | Domain-specific DSSM patterns and healthcare structural surfaces. |
| [`quantum-horizon`](https://github.com/InvariantDynamics/quantum-horizon) | Quantum observability product surface. |
| [`quantum-orchestrator`](https://github.com/InvariantDynamics/quantum-orchestrator) | Quantum workflow orchestration patterns. |
| [`product-planning`](https://github.com/InvariantDynamics/product-planning) | Portfolio planning and roadmap coordination. |

See [`docs/integration-map.md`](docs/integration-map.md) for the full integration map.

## Validation Baseline

This repository is currently documentation-first. For docs-only changes:

- Check links and repo names.
- Confirm claims are marked as established, implemented, plausible, or speculative.
- Confirm no secrets, raw telemetry, private payloads, generated model artifacts, or large datasets are committed.
- Confirm schemas and artifact examples are versioned before implementation repos depend on them.

For contract changes in this repo:

```bash
make validate
```

The same validation runs in GitHub Actions on pushes to `main` and pull requests.

Implementation validation lives in the relevant product repo. For the current SOC Mesh implementation, run in `soc-mesh`:

```bash
go test ./pkg/spectrography ./cmd/soc-mesh
go test ./...
go vet ./...
make test
make lint
```

## License

This repository (code, research, prose, documentation, schemas, and benchmarks) is licensed under the **MIT + No Capture License (`MITNC-1.1`)** (`SPDX-License-Identifier: LicenseRef-MITNC-1.1`). See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

- `MITNC-1.1` is a **source-available** license, not an OSI-approved Open Source license.
- Open-source developers, citizen scientists, researchers, and non-excluded organizations may use, modify, distribute, and build commercially without restriction.
- Any Controlled Group that trains or commissions a general-purpose AI model on public works and imposes asymmetric research restrictions or asymmetric VIP gating is excluded under Section 2 of `LICENSE`. All text and data mining rights are expressly reserved under EU Directive 2019/790 Art. 4(3) and equivalent laws worldwide.
