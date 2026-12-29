# Schemas

This directory will contain JSON Schema contracts for Structural Spectrography artifacts.

Current v0.1 schemas:

- [`field-series.v0.1.schema.json`](field-series.v0.1.schema.json)
- [`spectrogram.v0.1.schema.json`](spectrogram.v0.1.schema.json)
- [`spectral-features.v0.1.schema.json`](spectral-features.v0.1.schema.json)
- [`control-report.v0.1.schema.json`](control-report.v0.1.schema.json)
- [`corpus-artifact.v0.1.schema.json`](corpus-artifact.v0.1.schema.json)

Planned schemas:

- `missing-band-report.v0.1.schema.json` if missing-band reports become reusable outside corpus artifacts.
- `corpus-registry.v0.1.schema.json`

Example policy:

- [`examples/README.md`](examples/README.md)

Validate schema examples:

```bash
make validate-schemas
```

The validator checks both accepted examples and deliberate invalid fixtures. Invalid fixtures protect fail-closed behavior for required fields, minimum values, non-empty arrays, and hash patterns.

Schema rules:

- Required fields must reflect fail-closed runtime behavior.
- Missingness must be explicit.
- Source, domain, surface, and observer frame must not collapse into one field.
- Transform and corpus versions must be explicit.
- Examples must be synthetic or metadata-only unless explicitly approved.
