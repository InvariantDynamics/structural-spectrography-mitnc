# Artifact Contracts

This document defines the target artifact families for Structural Spectrography. Schemas should live under [`../schemas`](../schemas) as contracts harden.

## Artifact Set

The canonical artifact set for a single spectrography run is:

| File | Purpose | Status |
| --- | --- | --- |
| `spectrography-corpus.json` | Full bundle containing input sequence, spectrogram, features, controls, missingness, and output hash. | Implemented in `soc-mesh`. |
| `field-series.json` | Fixed-cadence structural feature sequence. | Implemented in `soc-mesh`. |
| `spectrogram-<feature>.json` | Time-frequency transform output for a named feature. | Implemented in `soc-mesh`. |
| `spectral-features.json` | Aggregated feature vector derived from the spectrogram. | Implemented in `soc-mesh`. |
| `control-report.json` | Distance and feature report against deterministic controls. | Implemented in `soc-mesh`. |
| `spectrography-output.hash` | Stable SHA-256 hash over the output contract. | Implemented in `soc-mesh`. |

## Required Metadata

Every artifact family must preserve:

- artifact version;
- scenario or corpus name;
- surface identifier;
- feature schema version;
- feature name and units;
- cadence;
- timestamp range;
- transform version;
- transform options;
- provenance or source lineage;
- missingness and blind-spot metadata;
- control family and seeds when deterministic;
- stable output hash when used as a replay or regression baseline.

## Versioning Rules

- Breaking schema changes require a new artifact schema version.
- Transform changes that alter output values require a new transform version.
- Fixture/corpus changes that alter hashes require a new corpus version.
- Product repos must pin the schema and transform versions they consume.

## Schema Targets

Current v0.1 schema files:

- [`../schemas/field-series.v0.1.schema.json`](../schemas/field-series.v0.1.schema.json)
- [`../schemas/spectrogram.v0.1.schema.json`](../schemas/spectrogram.v0.1.schema.json)
- [`../schemas/spectral-features.v0.1.schema.json`](../schemas/spectral-features.v0.1.schema.json)
- [`../schemas/control-report.v0.1.schema.json`](../schemas/control-report.v0.1.schema.json)
- [`../schemas/corpus-artifact.v0.1.schema.json`](../schemas/corpus-artifact.v0.1.schema.json)

The missing-band report is currently embedded under the corpus artifact schema as `missing_bands`.

## Current Implementation Reference

The first implementation is in [`soc-mesh/pkg/spectrography`](https://github.com/InvariantDynamics/soc-mesh/tree/main/pkg/spectrography), with CLI output wired through [`soc-mesh/cmd/soc-mesh`](https://github.com/InvariantDynamics/soc-mesh/tree/main/cmd/soc-mesh).

Command:

```bash
soc-mesh spectrography identity-compromise --output ./spectrography-output
```

Expected output files:

```text
spectrography-corpus.json
field-series.json
spectrogram-identity_pressure.json
spectral-features.json
control-report.json
spectrography-output.hash
```

See [`golden-fixtures.md`](golden-fixtures.md) for regeneration and review rules.

## Contract Non-Goals

- Do not encode product UI assumptions in research schemas.
- Do not embed raw telemetry or private payloads in contract examples.
- Do not allow schemas to imply calibrated truth when the source is synthetic or exploratory.
- Do not make a schema field optional if product code must fail closed without it.
