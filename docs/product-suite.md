# Product Suite Map

Structural Spectrography can become a shared capability across multiple products. The repo should track each candidate module until it is mature enough to move into an implementation repo.

## Product Families

| Product family | Description | Likely owner repo |
| --- | --- | --- |
| Horizon Spectrography Core | Shared artifact contracts, transforms, controls, and report semantics. | `structural-spectrography` for contracts; implementation TBD. |
| Horizon Security Spectrography | Security field spectrograms over identity pressure, privilege surface, entropy, propagation, and temporal instability. | [`soc-mesh`](https://github.com/InvariantDynamics/soc-mesh) |
| Edge Observer Spectrography | Spectrography over sensor envelopes and structural observations from edge stations. | [`horizon-sensor-package`](https://github.com/InvariantDynamics/horizon-sensor-package) |
| Neural Atlas Spectrography | Observer-frame and activation/behavior geometry diagnostics for learned systems. | [`neural-geometry`](https://github.com/InvariantDynamics/neural-geometry-mitnc) |
| DSSM Domain Spectrography | Domain-specific surfaces for health, crypto, Kubernetes, and other DSSM systems. | [`health-dssm`](https://github.com/InvariantDynamics/health-dssm), [`crypto-dssm`](https://github.com/InvariantDynamics/crypto-dssm), local `k8s-corpus-dssm` |
| Interferometric Spectrography | Calibration-aware structural signatures for interferometric systems and physical measurement streams. | [`interferometric-systems-intelligence`](https://github.com/InvariantDynamics/interferometric-systems-intelligence) and local `interferometric-systems` |
| TypedWorld Structural Spectrography | Spectrography over typed worlds, activity meshes, and semantic state transitions. | [`typed-world-platfrom`](https://github.com/InvariantDynamics/typed-world-platfrom) |

## Candidate Modules

### Spectrography Workbench

A research and operator UI for loading artifact sets, comparing controls, inspecting missingness, and exporting evidence reports.

Promotion gate:

- artifact schema stable;
- at least two domain corpora;
- deterministic hash comparison;
- read-only mode;
- no raw customer payloads.

### Spectrography Corpus Registry

A catalog of synthetic, replay, and benchmark corpora with hashes, schema versions, and claim boundaries.

Promotion gate:

- JSON schema for corpus metadata;
- golden fixtures;
- fixture generation command;
- lineage and license fields.

### Structural Signal Engine

A shared transform package that implements STFT, wavelets, graph modes, coherence, controls, and feature extraction.

Promotion gate:

- numerical tests;
- deterministic controls;
- benchmarked performance;
- domain-independent interfaces;
- versioned transform outputs.

### Horizon Spectral Field Map

Product visualization for field deformation, feature bands, resonance, propagation, and blind spots.

Promotion gate:

- UX prototypes;
- analyst/research workflow definitions;
- artifact-backed demo;
- explicit evidence boundaries.

## Product Packaging Rules

- Research names can be expressive; product names must describe the operational job.
- Product modules must not expose speculative claims by default.
- UI surfaces must display missingness and control comparison, not just signal power.
- Every product brief must identify owner repo, input contract, output contract, validation command, and rollback path.
