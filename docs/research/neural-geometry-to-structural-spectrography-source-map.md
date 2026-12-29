# Source Map: Neural Geometry to Structural Spectrography Manuscript

Draft controlled artifact: [`neural-geometry-to-structural-spectrography-manuscript.md`](neural-geometry-to-structural-spectrography-manuscript.md)

Status: internal source and claim map for the v0.1 manuscript draft.

## Input Essay

Attachment used:

```text
<local-attachment>/pasted-text.txt
```

Key source claims carried into the paper:

- A map is not yet a measurement.
- Every visible structure is produced by an observer frame.
- Neural Geometry names the object, Neural Tomography names the reconstruction problem, Structural Neural Observability names the measurement discipline, and Structural Spectrography extends the discipline into time.
- Missingness is not zero.
- Spectrograms, projections, and graph spectral summaries are not evidence by themselves.
- Contract-first, control-first, baseline-first, and claim-boundary-first scientific software is the core methodological contribution.

## Audio Deep Dive

Source audio:

```text
Structural_Spectrography_and_the_geometry_of_tension.m4a
```

Derived source note:

- [`audio-source-structural-spectrography-geometry-of-tension.md`](audio-source-structural-spectrography-geometry-of-tension.md)

Audio source claims carried into the paper:

- Scalar dashboards can remain green while structural pressure builds.
- The speedometer-versus-engine-listening analogy is a useful explanation of scalar telemetry versus structural time-frequency analysis.
- The weak claim is artifact reproducibility; the strong claim is improved prediction, which requires domain-specific empirical validation.
- Observation space, structural state space, latent system state, and surrogate state should remain separated.
- Observer frames determine which version of the system becomes measurable.
- Missingness behaves like a shadow over the measurement surface; source outage is not domain absence.
- Localized graph spectral energy can be framed as candidate structural tension, not proof of mechanism.
- The spectrogram can reveal the shape of observer blind spots as well as candidate system dynamics.

## Structural Spectrography Repo Sources

| Source | Used for |
| --- | --- |
| `README.md` | Repo boundary, current status, implemented/reference repos, reading order, core invariants. |
| `docs/research-charter.md` | Narrow research thesis, evidence classes, scope, non-goals, productization rule. |
| `docs/formal-framework.md` | System, field, observer frame, feature sequence, spectrogram, control report, STFT and graph spectral concepts. |
| `docs/artifact-contracts.md` | Artifact set, required metadata, versioning rules, current schema targets. |
| `docs/conformance.md` | v0.1 compatibility language and non-conformance conditions. |
| `docs/claim-discipline.md` | Safe claims, unsafe claims, external narrative rule. |
| `notebooklm/01-scientific-foundations.md` | Scientific positioning, weak/strong hypothesis distinction, observation/structural/latent/surrogate-state separation. |
| `notebooklm/02-mathematical-formalism.md` | Formal notation for system state, typed temporal graph, observer map, missingness, STFT, graph spectral extension, surrogate state model. |
| `notebooklm/04-experimental-design-and-validation.md` | Minimal falsifiable experiment, dataset requirements, baselines, targets, splits, metrics, positive and negative controls. |
| `notebooklm/07-literature-and-evidence-map.md` | Citation-audit posture and established-background versus framework-specific distinction. |

## Adjacent Neural Geometry Repo Sources

Read-only repo path:

```text
https://github.com/InvariantDynamics/neural-geometry-mitnc
```

| Source | Used for |
| --- | --- |
| `README.md` | SNO thesis, current evidence boundary, executable surfaces, local artifact policy. |
| `docs/research-charter.md` | Neural Geometry versus SNO framing, Goodfire differentiation, research questions, claim discipline. |
| `docs/formal-framework.md` | Frame-indexed manifold notation, observer frame tuple, Projection Shadow Error, Structural Observability, LGD, LGDisc. |
| `docs/evidence-map.md` | External citation targets, Goodfire-specific safe claims, unsafe overclaims. |
| `docs/experiment-plan.md` | Validation trajectory map, known-geometry benchmark domains, behavior geometry, simulation-only navigation posture. |
| `docs/product-architecture.md` | Horizon Geometry Lab / Neural Atlas product-research split and simulation-only safety gate. |
| `writing/neural_geometry_second_drafts/010_essay_notes_neural_geometry_tomography_scientific_harness.md` | Prior essay-prep synthesis, naming hierarchy, harness pattern, claim ladder, language bank. |

## Section Mapping

| Manuscript section | Primary anchors |
| --- | --- |
| Abstract and introduction | Attachment essay; Structural Spectrography `README.md`; Neural Geometry `README.md`. |
| Background and positioning | Neural Geometry `docs/research-charter.md`; Neural Geometry `docs/evidence-map.md`; web-verified citation targets. |
| Conceptual bridge | Attachment essay; audio source note; neural-geometry essay notes; Structural Spectrography `docs/research-charter.md`. |
| Formal framework | Structural Spectrography `docs/formal-framework.md`; audio source note; `notebooklm/02-mathematical-formalism.md`; Neural Geometry `docs/formal-framework.md`. |
| Methodological program | `docs/artifact-contracts.md`; `docs/conformance.md`; `notebooklm/04-experimental-design-and-validation.md`; audio source note; neural-geometry essay notes. |
| Research hypotheses | Attachment essay; Structural Spectrography `docs/research-charter.md`; Neural Geometry `docs/experiment-plan.md`. |
| Product implications | Neural Geometry `docs/product-architecture.md`; Structural Spectrography `docs/product-suite.md` not reread in this pass. |
| Claim discipline, limitations, and discussion | Structural Spectrography `docs/claim-discipline.md`; audio source note; Neural Geometry `README.md`; Neural Geometry `docs/evidence-map.md`. |

## Citation Audit Status

Primary-source web checks were performed on July 9, 2026 for these sources:

- Goodfire, "The World Inside Neural Networks."
- Wurgaft et al., "Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior," arXiv:2605.05115.
- Kim et al., "Interpretability Beyond Feature Attribution: Quantitative Testing with Concept Activation Vectors," PMLR ICML 2018.
- McInnes, Healy, and Melville, "UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction," arXiv:1802.03426.
- Shuman et al., "The Emerging Field of Signal Processing on Graphs," arXiv:1211.0053 / IEEE Signal Processing Magazine.
- Sandryhaila and Moura, "Discrete Signal Processing on Graphs," arXiv:1210.4752 / IEEE.
- Guo et al., "On Calibration of Modern Neural Networks," arXiv:1706.04599 / ICML.

Citation work still needed before external submission:

- Verify full bibliographic details and publication status for all preprints.
- Add primary sources for sparse autoencoders, representation engineering, activation addition, manifold learning, diffusion maps, persistent homology, Hellinger/Fisher geometry, selective prediction, and temporal leakage.
- Decide whether Goodfire posts should be cited as research posts, technical reports, or background agenda material.
- Add a BibTeX file if the manuscript moves to LaTeX or Quarto.

## Unsafe Claim Watchlist

Search for and remove or qualify these before publication:

- proves neural geometry;
- validates steering;
- certifies safety;
- discovers true latent state;
- production-ready;
- causal mechanism from spectrogram;
- clinical diagnosis;
- attack attribution;
- financial prediction validity;
- universal domain transfer;
- missing equals zero;
- product dashboard as proof.

## Next Manuscript Slice

Recommended next work item:

1. Convert Appendix C into a real BibTeX-backed reference list.
2. Add a related-work section with exact citations and evidence classes.
3. Add one concrete v0.1 artifact example from `soc-mesh` or this repo's schema examples.
4. Add one figure plan: observer-frame stack plus artifact pipeline.
5. Run link and claim hygiene over the new research files.
