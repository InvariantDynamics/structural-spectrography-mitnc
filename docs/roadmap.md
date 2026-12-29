# Roadmap

## Phase 0: Hub Scaffold

Goal: Establish the repo as the research and product-design control surface.

Outputs:

- README and documentation index.
- Research charter.
- Formal framework skeleton.
- Artifact contract skeleton.
- Cross-repo integration map.
- Product-suite map.
- Claim discipline and governance docs.

Exit criteria:

- Repo can explain what Structural Spectrography is, what it is not, and where implementation lives.
- Links to active implementation and adjacent research repos are explicit.

## Phase 1: Artifact Contract Freeze

Goal: Turn current `soc-mesh` artifacts into versioned schemas and golden fixtures.

Outputs:

- `schemas/field-series.v0.1.schema.json`
- `schemas/spectrogram.v0.1.schema.json`
- `schemas/spectral-features.v0.1.schema.json`
- `schemas/control-report.v0.1.schema.json`
- `schemas/corpus-artifact.v0.1.schema.json`
- Golden fixture index for `identity-compromise`.
- Contract test plan for `soc-mesh`.

Exit criteria:

- `soc-mesh` can regenerate the same fixture hash.
- Schema fields distinguish source, domain, surface, observer frame, missingness, and transform metadata.

## Phase 2: Security Spectrography Hardening

Goal: Mature the SOC Mesh implementation from deterministic demo to research-grade security corpus.

Outputs:

- Additional scenarios: benign baseline, identity compromise, cloud privilege drift, GitHub/CI anomaly, endpoint propagation.
- Controls: null, permutation, phase surrogate, missing-band, shuffled-domain, destructive-projection.
- Evidence map for security claims.

Exit criteria:

- Security spectrography claims remain replay-backed and control-backed.

## Phase 3: Cross-Domain Corpus Registry

Goal: Establish a shared corpus and artifact registry across security, edge, neural, DSSM, and physical systems.

Outputs:

- Corpus registry schema.
- Domain adapter requirements.
- Synthetic fixture policy.
- Domain-specific validation matrices.

Exit criteria:

- At least two non-security domains can emit or specify compatible field-series artifacts.

## Phase 4: Advanced Transform Families

Goal: Add research plans and eventual reference implementations for transform families beyond STFT.

Outputs:

- Wavelet contract.
- Graph modal contract.
- Cross-spectral coherence contract.
- Topological signature contract.
- Numerical validation plan.

Exit criteria:

- Each transform family has positive/negative controls and failure modes.

## Phase 5: Product Workbench and Product Surfaces

Goal: Promote validated artifact families into product-visible surfaces.

Outputs:

- Spectrography Workbench product brief.
- Horizon Security integration brief.
- Edge Observer Spectrography integration brief.
- Neural Atlas spectrography bridge.

Exit criteria:

- Product modules have owner repos, input contracts, output contracts, validation commands, and rollback plans.

## Phase 6: Publication and External Narrative

Goal: Turn the research program into academic and professional artifacts.

Outputs:

- Technical whitepaper.
- Method paper.
- Product architecture memo.
- Evidence map.
- Public-safe diagrams and examples.

Exit criteria:

- Claims are evidence-classed and safe for external review.
