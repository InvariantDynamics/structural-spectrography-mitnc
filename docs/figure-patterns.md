# Structural Spectrography Figure Patterns

This document defines reusable figure patterns for papers, decks, docs, and future UI prototypes.

## 1. Field-to-Spectrum Pipeline

Purpose:

- Explain how structural observations become spectrography artifacts.

Layout:

```text
typed observations -> structural field -> observer projection -> transform -> spectrogram -> controls -> claim boundary
```

Required labels:

- source;
- domain;
- surface;
- observer frame;
- cadence;
- transform version;
- controls.

## 2. Four State Spaces

Purpose:

- Distinguish observed data, derived structure, surrogate estimates, and latent system state.

Layout:

```text
Observation Space -> Structural State Space -> Surrogate State -> Latent System State
```

Rules:

- The final arrow to latent state should be dashed or probabilistic.
- The latent state panel should be labeled unobserved.
- Surrogate state should be labeled approximated.

## 3. Missingness Taxonomy

Purpose:

- Prevent source failures from being interpreted as domain absence.

Layout:

```text
Unobserved Data
  -> Systemic Artifacts
       -> sensor dropout
       -> access denial
       -> delayed ingestion
       -> source outage
  -> Semantic Absences
       -> event not generated
       -> true domain absence
```

Required invariant:

> Source outage is not domain absence.

## 4. Observer-Frame Split

Purpose:

- Show that different observer frames produce different valid artifacts.

Layout:

```text
source system -> observer frame A -> artifact A
              -> observer frame B -> artifact B
```

Rules:

- Do not imply one frame is globally true by default.
- Specify what each frame can and cannot observe.

## 5. Control Comparator

Purpose:

- Compare observed spectral features against controls.

Layout:

```text
observed signal feature vector
  vs null control
  vs phase surrogate
  vs randomized graph
  vs time permutation
```

Required labels:

- distance metric;
- control generation method;
- number of control samples;
- separation criterion if predeclared.

## 6. Claim Hierarchy

Purpose:

- Keep generated materials from overstating evidence.

Recommended tiers:

1. Rejected.
2. Speculative.
3. Plausible.
4. Implemented.
5. Established artifact behavior.
6. Empirically supported predictive claim.

Use `empirically supported` only after baseline-beating, leakage-safe validation exists.

## 7. Falsifiable Pipeline

Purpose:

- Show how to test the core hypothesis.

Layout:

```text
events -> graph state -> structural representation -> artifacts -> baselines -> controls -> metrics -> interpretation
```

Required checks:

- temporal split;
- entity/system-disjoint split where relevant;
- flat telemetry baseline;
- no-relational ablation;
- no-temporal ablation;
- randomized control.

## 8. Workbench Overview

Purpose:

- Show the product visualization surface.

Layout:

```text
artifact header
observer-frame rail | field sequence
observer-frame rail | spectrogram
observer-frame rail | controls
observer-frame rail | missingness map
observer-frame rail | claim boundary
```

Rule:

- The rail should remain visible while interpreting any panel.
