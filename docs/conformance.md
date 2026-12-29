# Structural Spectrography v0.1 Conformance

This document defines the minimum requirements for an implementation repo to claim Structural Spectrography v0.1 compatibility.

Compatibility is an artifact claim, not a product claim. Passing this contract means the implementation emits parseable, reviewable artifacts with the required metadata. It does not prove detection quality, domain validity, production readiness, or scientific generality.

## Required Artifact Set

A conforming v0.1 implementation must emit at least one complete artifact set for a named structural surface:

| Artifact | Schema |
| --- | --- |
| Field series | [`../schemas/field-series.v0.1.schema.json`](../schemas/field-series.v0.1.schema.json) |
| Spectrogram | [`../schemas/spectrogram.v0.1.schema.json`](../schemas/spectrogram.v0.1.schema.json) |
| Spectral features | [`../schemas/spectral-features.v0.1.schema.json`](../schemas/spectral-features.v0.1.schema.json) |
| Control report | [`../schemas/control-report.v0.1.schema.json`](../schemas/control-report.v0.1.schema.json) |
| Corpus artifact | [`../schemas/corpus-artifact.v0.1.schema.json`](../schemas/corpus-artifact.v0.1.schema.json) |

The corpus artifact may embed the other artifacts or reference implementation-local files, but embedded artifacts are preferred for small deterministic fixtures.

## Required Metadata

Every conforming artifact set must preserve:

- `surface_id` for the structural surface under observation.
- Feature schema version and feature names.
- Transform version, cadence, window, hop size, and mean-removal behavior for spectrograms.
- Control names, distances, and features for control reports.
- Scenario, seed, version, feature name, and output hash for corpus artifacts.
- Missingness as explicit masks, missing-band reports, confidence fields, or documented blind spots.

## Invariants

Conforming implementations must preserve these invariants:

- Missing data is not zero.
- Source is not domain.
- Observer frame is part of the measurement context.
- Control artifacts are first-class artifacts, not optional commentary.
- Product claims remain weaker than the evidence class.

## Validation

At minimum, run this repo's validator before claiming compatibility:

```bash
make validate
```

Implementation repos should also validate their own generated artifacts against the same schema files. The current reference implementation lives in [`soc-mesh`](https://github.com/InvariantDynamics/soc-mesh).

## Non-Conformance

An implementation is not v0.1 conforming if it:

- emits spectrograms without cadence, window, transform, or feature-schema metadata;
- encodes missing observations as numeric zero without a mask or missingness report;
- collapses source system, domain, surface, and observer frame into one field;
- omits controls while making detection, separation, or anomaly claims;
- uses real customer, patient, private telemetry, secret, or model-weight material in public fixtures.

## Claim Language

Acceptable claim:

> This implementation emits Structural Spectrography v0.1-compatible artifacts for `<surface_id>` and validates them against the published schemas.

Unacceptable claim:

> This implementation proves structural compromise detection across security domains.

The second claim requires task-specific evaluation, controls, baselines, and domain validation beyond v0.1 artifact conformance.
