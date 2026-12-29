# Literature and Evidence Map

This file helps NotebookLM separate established background mathematics from Structural Spectrography-specific proposals.

It is not a bibliography. Do not treat it as a citation list. Before publishing external-facing material, verify citations against primary sources, books, papers, standards, or authoritative documentation.

## 1. Established Background Areas

### Time-Series Analysis

Established concepts:

- sampled sequences;
- stationarity and nonstationarity;
- autocorrelation;
- forecasting horizons;
- temporal train/test leakage;
- filtering;
- spectral density.

How Structural Spectrography uses it:

- fixed-cadence structural feature sequences;
- temporal splits;
- future-risk targets;
- replayable artifacts.

What is not established by default:

- that any particular structural feature is predictive;
- that a spectral peak corresponds to a causal mechanism.

### Time-Frequency Analysis

Established concepts:

- Fourier transform;
- short-time Fourier transform;
- spectrograms;
- wavelets;
- window size and hop size;
- time-frequency resolution tradeoff;
- aliasing;
- phase and power.

How Structural Spectrography uses it:

- STFT artifacts over structural feature sequences;
- spectral feature extraction;
- phase-surrogate and transform controls.

What is not established by default:

- that visual time-frequency structure is meaningful without controls;
- that time-frequency concentration proves a domain event.

### Graph Theory and Graph Signal Processing

Established concepts:

- typed or attributed graphs;
- adjacency matrices;
- degree matrices;
- graph Laplacians;
- eigenmodes;
- graph Fourier transforms;
- graph smoothness;
- graph rewiring controls.

How Structural Spectrography uses it:

- graph states as structural fields;
- graph signals over entities or relations;
- proposed graph spectral extensions beyond scalar v0.1 STFT.

What is not established by default:

- that graph spectral modes are stable across changing node sets;
- that graph embeddings preserve operational meaning without validation.

### Dynamical Systems and Observability

Established concepts:

- state space;
- latent variables;
- observation functions;
- partial observability;
- identifiability;
- stability;
- regime changes;
- phase transitions in specific formal systems.

How Structural Spectrography uses it:

- latent stress, instability, coordination quality, or interruption risk as inferred states;
- observer frames as measurement maps;
- structural trajectories as evidence-bearing histories.

What is not established by default:

- that latent system state is identifiable from available observations;
- that an observed regime shift corresponds to a specific mechanism.

### Statistical Learning and Surrogate Modeling

Established concepts:

- supervised learning;
- self-supervised representation learning;
- calibration;
- uncertainty;
- baselines;
- ablations;
- out-of-distribution generalization;
- leakage control.

How Structural Spectrography uses it:

- DSSM models mapping structural trajectories to risk or latent estimates;
- flat telemetry, temporal, spectral, and graph controls;
- representation usefulness tested by prediction and calibration.

What is not established by default:

- that a learned embedding is mechanistically meaningful;
- that predictive performance proves causal understanding.

## 2. Structural Spectrography-Specific Proposals

The following are program-specific constructs and should be presented as proposed framework elements unless validated in a specific implementation:

- structural field artifact family;
- observer-frame-indexed spectrograms for typed system structure;
- source/domain/surface/observer-frame separation as a product contract;
- control reports as first-class spectrography artifacts;
- DSSM mapping from DKM structural state to surrogate latent state;
- product conformance gates for structural spectrography artifacts;
- cross-domain use across security, healthcare, markets, infrastructure, model observability, and physical instrumentation.

## 3. Current Evidence Boundary

Current strongest evidence:

- deterministic schema-compatible artifacts in this repository;
- positive and invalid fixtures for contract validation;
- SOC Mesh implementation reference for synthetic identity-compromise structural features.

Current open evidence requirements:

- larger benchmark corpora;
- domain-specific controls;
- empirical comparison against flat telemetry baselines;
- temporal and entity-disjoint evaluation;
- calibration analysis;
- uncertainty reporting;
- prospective or replay-based validation in implementation repos.

## 4. Citation Guidance for Generated Materials

When turning this source pack into external materials:

1. Cite established fields using verified primary or authoritative sources.
2. Cite Structural Spectrography repository docs for framework-specific terminology and artifact contracts.
3. Do not invent paper titles, author names, page numbers, or empirical results.
4. Mark unvalidated extensions as hypotheses or proposed research directions.
5. State evidence class next to strong technical claims.

## 5. Search Keywords for Future Literature Review

Use these search themes when building a formal bibliography:

- graph signal processing Laplacian Fourier transform;
- short-time Fourier transform spectrogram time-frequency analysis;
- partial observability dynamical systems identifiability;
- temporal graph representation learning;
- graph neural networks dynamic graphs survey;
- null models for network analysis degree-preserving rewiring;
- phase randomization surrogate time series;
- calibration metrics probabilistic classification;
- leakage in temporal machine learning evaluation;
- representation learning evaluation linear probes controls.

The resulting bibliography should be reviewed manually before being uploaded as authoritative NotebookLM source material.
