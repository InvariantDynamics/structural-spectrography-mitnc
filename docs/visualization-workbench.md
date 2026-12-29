# Spectrography Workbench Specification

This document defines the first product-facing visualization surface for Structural Spectrography.

## 1. Objective

The Spectrography Workbench is a read-only analysis interface for inspecting structural spectrography artifacts. Its job is to support scientific and operator review, not to make autonomous decisions.

The workbench should answer:

- What artifact set is loaded?
- What system surface does it represent?
- What transform produced it?
- Where are structural energy, deformation, missingness, or control separation visible?
- What claims are allowed from this evidence?

## 2. Non-Goals

- Do not build alerting or autonomous response in the first version.
- Do not hide missingness behind smooth interpolation.
- Do not present controls as optional details.
- Do not allow screenshots or exports without metadata.
- Do not imply production validation from artifact conformance alone.

## 3. Input Artifacts

Minimum v0.1 input set:

- field series;
- spectrogram;
- spectral features;
- control report;
- corpus artifact when available.

The workbench must validate loaded artifacts against schemas before rendering claim-bearing views.

## 4. Core Panels

### Artifact Header

Displays:

- scenario;
- artifact version;
- schema version;
- output hash;
- generation command when available;
- source repo or source system;
- evidence class.

### Observer Frame Rail

Displays:

- source;
- domain;
- surface;
- observer frame;
- feature schema;
- cadence;
- transform version;
- window and hop;
- missingness summary;
- control count.

### Field Sequence Panel

Displays the raw structural feature sequence before transformation.

Required interactions:

- hover sample to inspect timestamp, value, mask, confidence;
- brush time region to focus spectrogram frames;
- toggle feature channels.

### Spectrogram Panel

Displays time-frequency power for selected feature.

Required interactions:

- hover cell to inspect frame, frequency, power;
- select time-frequency region;
- toggle raw power vs normalized power when both are available;
- overlay missingness and control thresholds.

### Spectral Features Panel

Displays descriptive summaries:

- total energy;
- spectral centroid;
- spectral spread;
- spectral entropy;
- peak frequency;
- peak power.

This panel should not imply that these features are sufficient for classification.

### Control Report Panel

Displays:

- control names;
- generation mechanism;
- distance metric;
- distance values;
- feature deltas;
- minimum distance.

Controls must be visually adjacent to signal claims.

### Claim Boundary Panel

Displays:

- allowed claims;
- forbidden claims;
- validation status;
- missing evidence;
- recommended next experiment.

## 5. Figure Export Contract

Every exported figure must include:

- artifact hash or artifact ID;
- schema version;
- transform version;
- observer frame;
- cadence;
- source/domain/surface;
- missingness summary;
- controls included;
- evidence class;
- generation timestamp.

If this metadata cannot be included visually, it must be embedded in a sidecar JSON file.

## 6. First Implementation Recommendation

Strong recommendation:

- Build the first prototype as a static, local-first artifact viewer using the committed JSON examples.
- Do not connect to live systems yet.
- Do not introduce authentication, databases, or backend services.
- Keep rendering deterministic and exportable.

Plausible stack options:

- Python notebook or script for early scientific plots;
- static HTML/TypeScript viewer for product feel;
- Observable notebook for interactive exploration;
- React/Vite only when the interaction model is stable.

For this repo, the first implementation should likely be documentation plus static examples. Product code can later move to an implementation repo.

## 7. Prototype Acceptance Criteria

The first prototype is acceptable when it:

- loads the v0.1 example artifacts;
- renders field sequence, spectrogram, features, controls, and metadata;
- shows missingness distinctly from zero power;
- blocks or labels unsupported claim exports;
- runs locally with one command;
- has no external data dependency;
- can be regenerated deterministically.
