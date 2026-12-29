# Golden Fixtures

Golden fixtures are deterministic artifact sets used to verify that Structural Spectrography contracts remain stable across code changes, repo boundaries, and product integrations.

## Current Golden Fixture Candidate

| Field | Value |
| --- | --- |
| Scenario | `identity-compromise` |
| Owner repo | [`InvariantDynamics/soc-mesh`](https://github.com/InvariantDynamics/soc-mesh) |
| Owner package | `pkg/spectrography` |
| Owner CLI | `cmd/soc-mesh` |
| Command | `soc-mesh spectrography identity-compromise --output <output-dir>` |
| Evidence class | Implemented deterministic fixture; schema validation pending. |

## Expected Artifact Files

The current SOC Mesh command should emit:

```text
spectrography-corpus.json
field-series.json
spectrogram-identity_pressure.json
spectral-features.json
control-report.json
spectrography-output.hash
```

## Regeneration Procedure

From the `soc-mesh` repository:

```bash
go test ./pkg/spectrography ./cmd/soc-mesh
go build -o bin/soc-mesh ./cmd/soc-mesh
./bin/soc-mesh spectrography identity-compromise --output /tmp/spectrography-identity-compromise
```

Then inspect:

```bash
ls /tmp/spectrography-identity-compromise
cat /tmp/spectrography-identity-compromise/spectrography-output.hash
```

## Hash Semantics

The `spectrography-output.hash` file contains the raw lowercase hexadecimal SHA-256 hash followed by a newline.

The hash is computed over the corpus artifact with the `output_hash` field cleared before serialization. This prevents the hash from recursively depending on itself.

## Schema Validation Target

Once a JSON Schema validator is added to the implementation repo or this hub, validate the generated artifacts against:

- [`../schemas/corpus-artifact.v0.1.schema.json`](../schemas/corpus-artifact.v0.1.schema.json)
- [`../schemas/field-series.v0.1.schema.json`](../schemas/field-series.v0.1.schema.json)
- [`../schemas/spectrogram.v0.1.schema.json`](../schemas/spectrogram.v0.1.schema.json)
- [`../schemas/spectral-features.v0.1.schema.json`](../schemas/spectral-features.v0.1.schema.json)
- [`../schemas/control-report.v0.1.schema.json`](../schemas/control-report.v0.1.schema.json)

## Review Rules

- Golden fixture updates must name the owner repo, command, transform version, schema version, and expected hash.
- A changed hash is acceptable only when the transform, schema, fixture, or corpus version change is intentional.
- Missing-band behavior must be tested as missingness, not as zero values.
- Do not commit raw private telemetry, customer data, or large generated artifacts into this hub.
- Prefer storing golden artifacts in the implementation repo that owns the generator. This hub should store schemas, review rules, and small metadata-only examples.

## Next Golden Fixture Work

1. Add `pkg/spectrography/testdata/identity-compromise/` to `soc-mesh` or an equivalent owner-approved fixture path.
2. Add schema validation against the v0.1 schemas.
3. Record the expected `spectrography-output.hash` in the owner repo test.
4. Add at least one missing-band fixture to demonstrate fail-closed behavior.
