# Schema Examples

This directory contains small, synthetic, metadata-safe examples of Structural Spectrography artifacts.

## Source Of Truth

The current example generator is SOC Mesh:

- repo: [`InvariantDynamics/soc-mesh`](https://github.com/InvariantDynamics/soc-mesh)
- package: `pkg/spectrography`
- command: `soc-mesh spectrography identity-compromise --output <output-dir>`

## Current Expected Files

Generated examples in implementation repos should contain:

```text
spectrography-corpus.json
field-series.json
spectrogram-identity_pressure.json
spectral-features.json
control-report.json
spectrography-output.hash
```

## Example Admission Rules

Examples may be committed here only when they are:

- synthetic;
- small enough for review;
- free of customer, patient, model, private telemetry, and secret material;
- generated from a documented command;
- associated with schema versions and an expected hash.

Until those rules are met, keep generated examples in `/tmp` or in implementation-repo testdata.

## Published v0.1 Examples

The committed examples are hand-sized contract fixtures:

- [`field-series.v0.1.example.json`](field-series.v0.1.example.json)
- [`spectrogram.v0.1.example.json`](spectrogram.v0.1.example.json)
- [`spectral-features.v0.1.example.json`](spectral-features.v0.1.example.json)
- [`control-report.v0.1.example.json`](control-report.v0.1.example.json)
- [`corpus-artifact.v0.1.example.json`](corpus-artifact.v0.1.example.json)

Validate them from the repository root:

```bash
make validate-schemas
```

## Invalid Fixtures

The [`invalid/`](invalid/) directory contains deliberate contract violations. These files must fail validation for the expected reason. They guard against accidental validator weakening and schema drift.

Current invalid fixture classes:

- missing required artifact fields (`samples`, `mask`);
- undeclared extra properties (`additionalProperties: false`);
- array-length consistency mismatches (`values`/`mask`/`names` and `power`/`frequencies`);
- malformed RFC 3339 timestamps (`format: date-time`);
- negative spectral frequency;
- zero frame count;
- empty control set;
- malformed corpus output hash.
