# Formal Framework

## Objects

### System

A system is a bounded collection of typed entities, relationships, signals, controls, and time-indexed states. Examples include a SOC, a Kubernetes cluster, a patient cohort, a market, a model activation manifold, or an interferometric instrument.

### Field

A field is a time-indexed structural representation of a system. A field may contain scalar features, vector features, graph features, tensors, topology descriptors, and provenance metadata.

### Observer Frame

An observer frame is the measurement, projection, aggregation, or transform surface through which the system is viewed. No artifact is frame-neutral. Every spectrogram must identify the observer frame or enough metadata to reconstruct it.

### Feature Sequence

A feature sequence is a fixed-cadence series of typed structural observations. It is the minimum input for v0.1 temporal spectrography.

Required properties:

- `surface_id`
- feature schema version
- ordered feature names and units
- cadence
- timestamps
- values
- optional observed/missing mask

### Spectrogram

A spectrogram is a time-frequency transform of one or more structural features. In v0.1 it is usually an STFT over one feature. Future forms may include wavelets, graph spectral modes, cross-spectral coherence, and tensor factorization.

### Control Report

A control report compares signal features against null, permutation, phase-surrogate, destructive-projection, or domain-specific controls. Control reports are not optional for product claims.

## Invariants

1. Missing data is not zero.
2. Cadence is part of the signal contract.
3. Source, domain, surface, and observer frame are separate identifiers.
4. Transform metadata is part of the artifact, not external commentary.
5. Controls must be generated deterministically when used for regression or replay.
6. Claims cannot exceed the evidence class.
7. Spectrographic signatures do not prove causality without additional evidence.

## Transform Families

| Family | Use | Evidence status |
| --- | --- | --- |
| DFT/STFT | Fixed-cadence temporal frequency analysis. | Implemented in `soc-mesh`. |
| Wavelets | Multi-scale transients and localized bursts. | Planned. |
| Graph Laplacian modes | Structural modes over entity-relation graphs. | Planned. |
| Cross-spectral coherence | Coupling between domains, surfaces, or features. | Planned. |
| Topological signatures | Persistence, holes, connectivity shifts, phase-space shape. | Adjacent work exists in structural observability and interferometric systems. |
| Surrogate observers | Learned approximations of structural state and fidelity labels. | Adjacent work exists in neural geometry and DSSM repos. |

## Minimal v0.1 Pipeline

```text
typed events or observations
  -> structural feature extraction
  -> fixed-cadence feature sequence
  -> transform selection
  -> spectrogram
  -> spectral feature extraction
  -> controls
  -> control report
  -> stable artifact hash
```

The current `soc-mesh` implementation follows this shape for security structural features.

## Missingness Model

Missing values must be represented explicitly. Acceptable mechanisms include:

- observed masks;
- blind-spot reports;
- confidence intervals;
- calibration uncertainty;
- censoring metadata;
- source-coverage reports.

Forbidden mechanisms:

- replacing missing values with zero;
- dropping samples without reporting cadence changes;
- interpolating without marking imputation method and confidence;
- mixing source absence with domain absence.

## Product Readiness Gates

A transform or artifact family is product-ready only after it has:

- schema version;
- deterministic fixture;
- implementation owner;
- positive and negative controls;
- failure-mode table;
- reproducible artifact hash;
- docs linking the research claim to the implementation repo;
- validation commands.
