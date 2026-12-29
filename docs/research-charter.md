# Research Charter

## Thesis

Structural Spectrography studies how dynamic systems express themselves as observable frequency, mode, phase, and distortion signatures across time. A system is treated as a field over typed entities, relationships, signals, controls, and observer frames. Spectrography converts that evolving field into reproducible artifacts that can support anomaly detection, explanation, forecasting, comparative diagnostics, and product-grade observability.

The research thesis is narrow:

> If a system exposes typed structural features with known cadence, provenance, confidence, and missingness, then time-frequency and modal representations can reveal changes in system organization that are not visible in isolated scalar events.

This is not a claim that every spectrogram is causally explanatory. It is a claim that structural transforms can create a disciplined observer frame for testing whether system deformation, coupling, oscillation, instability, or propagation is present.

## Research Questions

1. Which structural features produce stable spectrographic signatures under replay?
2. Which transform families preserve operational meaning across domains: STFT, wavelets, graph Laplacian modes, cross-spectral coherence, topology-aware embeddings, or learned surrogate observers?
3. How should missing data, blind spots, confidence, and calibration uncertainty be represented so that artifacts fail closed instead of fabricating signal?
4. Can structural spectrograms expose attack progression, infrastructure drift, model-behavior regime changes, market deformation, clinical trajectory shifts, or physical measurement instability earlier than scalar dashboards?
5. Which controls are necessary for each domain before a product can claim signal rather than visualization?
6. How can artifact schemas remain stable enough for product integration while the research math evolves?

## Evidence Classes

| Class | Meaning | Example |
| --- | --- | --- |
| Established | Supported by implemented code, tests, reproducible artifacts, and bounded claim language. | Deterministic SOC Mesh STFT artifact generation for synthetic identity-pressure sequences. |
| Implemented | Exists in code but still needs broader validation. | Security corpus controls and artifact CLI in `soc-mesh`. |
| Plausible | Supported by theory or adjacent implementations but not yet validated for this program. | Graph modal signatures for privilege-surface deformation. |
| Speculative | Research direction only. | Neural tomography, active observer-frame selection, product forecasting claims. |
| Rejected | Known unsafe or misleading framing. | Treating missing values as zeros. |

## Current Evidence Boundary

Current implemented evidence is strongest in `soc-mesh`, where deterministic structural feature sequences, STFT transforms, controls, and artifact output have been added for the identity-compromise scenario. The broader program still needs golden artifacts, schemas, domain-specific controls, empirical benchmarks, and formal product readiness gates.

## Scope

In scope:

- Security structural spectrography over SOC Mesh feature vectors.
- Edge observer station outputs from Horizon Sensor Package.
- Neural observer-frame fidelity and structural neural observability interfaces.
- DSSM surfaces for healthcare, crypto, Kubernetes, interferometric systems, and future domain-specific products.
- Artifact schemas, corpus design, controls, evaluation methodology, and product packaging.

Non-goals:

- Claiming causal mechanisms from spectra alone.
- Replacing graph analysis, search systems, SIEMs, clinical review, or scientific instrumentation.
- Publishing raw customer, patient, model, or operational data.
- Building production runtimes in this repository before a contract is stable.

## Research Outputs

- Formal framework notes.
- Artifact schemas and example manifests.
- Domain-specific experiment plans.
- Evaluation reports and evidence maps.
- Product briefs and integration handoffs.
- Publication-ready papers and technical memos.

## Productization Rule

A component can move from research into a product repo only when it has:

- a stable artifact contract;
- deterministic fixtures or benchmark datasets;
- positive controls and negative controls;
- known failure modes;
- defined owner repo;
- validation commands;
- rollback path for integrations.
