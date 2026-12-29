# Experimental Design and Validation for Structural Spectrography

## 1. Minimal Falsifiable Experiment

Default hypothesis:

> Relational geometry over system events contains predictive signal about latent instability, stress, or future interruption risk that is not captured by flat telemetry features alone.

This hypothesis is falsifiable. It fails if graph or structural transforms do not outperform appropriate flat, temporal, and randomized controls under leakage-safe splits.

## 2. Dataset Requirements

A valid dataset should specify:

- entity types;
- relation types;
- event types;
- timestamps;
- observation sources;
- domain labels;
- structural surfaces;
- feature definitions;
- missingness mechanisms;
- labels or proxy targets;
- provenance;
- train/validation/test split strategy.

For early validation, synthetic positive controls are valuable because latent state is known by construction.

## 3. Representation Plan

Convert raw events into temporal graph snapshots or fixed-cadence field sequences:

\[
\text{events}_{0:t} \to G_t \to R_t \to \text{artifacts}
\]

where \(G_t\) is a typed graph and \(R_t\) is a structural representation such as features, spectra, embeddings, graph modes, or topological summaries.

## 4. Baselines

Baselines are mandatory.

Minimum baseline set:

- majority-class or persistence baseline;
- logistic or linear regression on flat aggregate features;
- random forest or gradient boosting on engineered telemetry features;
- temporal count model;
- spectral baseline on scalar feature sequences;
- randomized-edge graph control;
- no-temporal ablation;
- no-relational ablation.

Do not introduce a graph neural network or transformer until simple baselines are measured.

## 5. Targets

Possible supervised targets:

- future interruption within horizon \(h\);
- instability proxy;
- known synthetic latent regime;
- bottleneck emergence;
- degraded coordination;
- attack-stage transition;
- anomalous structural transition;
- future resource exhaustion;
- operator intervention.

Possible self-supervised targets:

- masked feature reconstruction;
- next-graph prediction;
- contrastive regime discrimination;
- temporal order prediction;
- graph-context prediction;
- control-vs-signal discrimination.

## 6. Splits

Use temporal splits when predicting future outcomes:

\[
T_{train} < T_{val} < T_{test}
\]

Use entity-disjoint or system-disjoint splits when testing generalization across users, agents, services, repositories, clusters, patients, markets, or instruments.

Avoid random splits if temporal or graph leakage is possible.

## 7. Metrics

Classification:

- AUROC;
- AUPRC;
- precision at alert budget;
- recall at fixed false-positive rate;
- Brier score;
- calibration error.

Regression:

- MAE;
- RMSE;
- pinball loss for quantile forecasts;
- calibration of prediction intervals.

Representation:

- linear-probe performance;
- nearest-neighbor regime consistency;
- robustness under controls;
- stability under replay;
- separability on held-out systems.

Operational:

- latency;
- artifact size;
- determinism;
- replay hash stability;
- missingness reporting rate.

## 8. Negative Controls

Negative controls test whether the method detects false structure.

Use:

- shuffled labels;
- randomized timestamps;
- degree-preserving graph rewiring;
- random edge replacement;
- phase-randomized sequences;
- feature-name permutation;
- observer-frame scrambling;
- missingness injection.

If performance remains high under controls that should destroy signal, suspect leakage or confounding.

## 9. Positive Controls

Positive controls test whether the pipeline can detect known structure.

Use synthetic generators with known latent regimes:

- stable regime;
- oscillatory regime;
- burst regime;
- propagation regime;
- fragmentation regime;
- phase-transition regime;
- hidden bottleneck regime.

A pipeline that cannot recover known synthetic regimes is not ready for ambiguous real-world claims.

## 10. Interpretation Rules

Evidence supports a structural spectrography claim only when:

- artifacts are reproducible;
- missingness is explicit;
- controls are passed;
- baselines are beaten under safe splits;
- calibration is measured for risk outputs;
- ablations show which component adds signal;
- domain interpretation is reviewed by someone who understands the source system.

Evidence does not support a structural spectrography claim when:

- only a visualization is shown;
- only training performance is reported;
- random splits leak future information;
- labels are proxy artifacts of the feature pipeline;
- controls are absent;
- missingness is silently imputed;
- the model is too complex to isolate the geometric contribution.
