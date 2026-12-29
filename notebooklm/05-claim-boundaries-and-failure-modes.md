# Claim Boundaries and Failure Modes

## 1. Claim Hierarchy

Structural Spectrography claims must be classified by evidence level.

### Established

Supported by implemented code, tests, reproducible artifacts, controls, and bounded language.

Example:

> The SOC Mesh implementation emits deterministic v0.1-compatible spectrography artifacts for a synthetic identity-compromise scenario.

### Implemented

Exists in code but needs broader validation.

Example:

> The implementation computes STFT-derived spectral features and control distances.

### Plausible

Supported by theory or adjacent methods but not validated in this program.

Example:

> Graph Laplacian modes may expose privilege-surface deformation.

### Speculative

Research direction only.

Example:

> Active observer-frame selection may improve latent stress inference.

### Rejected

Known unsafe or misleading.

Example:

> Missing values can be encoded as zeros without metadata.

## 2. Main Failure Modes

### Transform Artifact

A transform produces apparent structure from noise, windowing, aliasing, normalization, or sampling effects.

Mitigation:

- phase controls;
- window sensitivity analysis;
- cadence checks;
- null signals;
- synthetic controls.

### Label Leakage

Future information appears in training features.

Mitigation:

- temporal splits;
- feature timestamp audits;
- strict horizon definitions;
- replay-only pipelines.

### Graph Leakage

Train and test share graph structure in a way that leaks identity, cluster, or relation information.

Mitigation:

- entity-disjoint splits;
- system-disjoint splits;
- edge-time cutoffs;
- inductive evaluation.

### Missingness Confounding

The model detects observation coverage rather than latent state.

Mitigation:

- explicit masks;
- missingness baselines;
- source availability features;
- coverage controls.

### Source-Domain Collapse

The pipeline treats absence from a source as absence from a domain.

Mitigation:

- separate `source`, `domain`, `surface_id`, and `observer_frame`;
- source coverage reports;
- domain-specific validation.

### Visualization Overclaim

A visually interesting spectrogram is treated as proof.

Mitigation:

- quantified metrics;
- baselines;
- controls;
- uncertainty;
- claim discipline.

### Synthetic Simplicity

A method succeeds on synthetic data because the generator is too easy.

Mitigation:

- multiple generators;
- noise injection;
- nuisance variation;
- hidden confounders;
- real-world replay after synthetic validation.

## 3. Safe Language

Use:

- "candidate structural signature";
- "under this observer frame";
- "consistent with";
- "separates this benchmark regime";
- "predictive under this split";
- "requires domain validation";
- "artifact-compatible";
- "not causal by itself".

Avoid:

- "proves";
- "detects all";
- "replaces";
- "guarantees";
- "frame-neutral";
- "causal signature" without causal design;
- "validated" without specifying dataset, controls, and metrics.

## 4. Product Boundary

Artifact conformance means the implementation emits parseable artifacts with required metadata. It does not imply:

- production readiness;
- security detection superiority;
- clinical validity;
- financial forecasting validity;
- model safety certification;
- causal mechanism discovery.

Product claims require domain-specific evaluation packages.

## 5. Scientific Standard

The scientific standard is:

1. Define the observed variables.
2. Define the latent target or future outcome.
3. Define the structural representation.
4. Define the observer frame.
5. Define controls.
6. Define baselines.
7. Define leakage-safe splits.
8. Quantify performance and calibration.
9. Report ablations.
10. State what the result supports and what it does not support.
