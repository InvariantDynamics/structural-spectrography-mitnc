# Structural Spectrography Visualization Grammar

This document defines the first visual grammar for Structural Spectrography. It is a design and scientific-communication contract, not a frontend implementation.

The purpose is to prevent visualizations from becoming decorative heatmaps. Every visualization must preserve observer frame, cadence, missingness, controls, and evidence boundaries.

## 1. Visualization Objectives

Structural Spectrography visualizations should help an analyst or researcher answer five questions:

1. What structural surface is being observed?
2. Under which observer frame was the artifact produced?
3. Where is energy, deformation, coupling, instability, or missingness concentrated?
4. Does the observed pattern survive controls and ablations?
5. What claim is supported, and what claim remains unsupported?

The visualization system should make unsupported claims harder to make.

## 2. Required Visual Invariants

Every structural spectrography view must expose or link to:

- `surface_id`;
- observer frame;
- source and domain as separate fields;
- feature schema version;
- transform version;
- cadence;
- window and hop size when a time-frequency transform is shown;
- missingness or blind-spot representation;
- control comparison when signal is interpreted;
- evidence class.

If a panel cannot show all metadata directly, it must provide a compact metadata rail or inspection drawer.

## 3. Core Visual Objects

### Field Sequence Strip

Shows fixed-cadence structural feature values over time.

Primary encodings:

- x-axis: time;
- y-axis: feature value;
- line or step mark: observed value;
- gap or hatch: missing region;
- point opacity: confidence;
- vertical bands: observer or source coverage changes.

Purpose:

- verify cadence;
- detect level shifts, bursts, gaps, aliasing risk, and missingness before transform interpretation.

### Spectrogram Plane

Shows time-frequency power for one feature under one transform.

Primary encodings:

- x-axis: frame time;
- y-axis: frequency;
- color intensity: normalized or raw power;
- contour: high-energy ridge or concentration band;
- overlay: missingness mask or coverage warning;
- annotation: transform parameters.

Purpose:

- inspect temporal localization of frequency energy;
- compare transient, oscillatory, and stable regimes;
- identify candidate spectral signatures.

Rules:

- never show a spectrogram without cadence, window, hop, and transform version;
- never use color alone to indicate missingness;
- avoid implying causality from color intensity.

### Control Distance Panel

Shows observed spectral features compared with control artifacts.

Primary encodings:

- x-axis: control family or control instance;
- y-axis: distance from observed signal;
- marker: control distance;
- interval: bootstrap or replay variation when available;
- threshold band: predeclared separation criterion if one exists.

Purpose:

- distinguish candidate signal from transform artifact;
- show whether observed features are separable from null, phase-surrogate, randomized-edge, or destructive controls.

Rules:

- controls must be labeled by generation mechanism;
- distance metric must be named;
- absence of controls must be visually obvious.

### Missingness and Coverage Map

Shows whether the observation frame had access to the system surface.

Primary encodings:

- x-axis: time;
- y-axis: feature, source, relation type, or observer edge;
- cell state: observed, missing, censored, imputed, delayed, or source unavailable;
- texture: missingness mechanism;
- color: confidence or coverage intensity.

Purpose:

- prevent missingness from being interpreted as zero or semantic absence;
- expose blind spots before downstream claims.

### Structural Surface Map

Shows the system structure underlying a field.

Possible forms:

- typed graph view;
- adjacency matrix;
- sankey or flow map;
- chord diagram;
- topology summary;
- graph spectral mode projection.

Purpose:

- connect scalar feature sequences to structural origins;
- show which entity, relation, or region contributes to a signal.

Rule:

- graph layouts are not evidence by themselves. Layout force, projection, filtering, and aggregation must be inspectable.

### Evidence and Claim Rail

A persistent side rail showing:

- artifact ID;
- schema version;
- transform version;
- observer frame;
- source/domain/surface;
- controls present or absent;
- missingness summary;
- evidence class;
- allowed claim language;
- forbidden claim language.

Purpose:

- keep scientific and product claims bounded while exploring visuals.

## 4. Color and Texture Semantics

Use color for quantitative intensity only when the scale is explicit.

Recommended semantic channels:

| Concept | Encoding |
| --- | --- |
| Signal power | perceptually ordered intensity scale |
| Positive deviation | warm ordered ramp |
| Negative deviation | cool ordered ramp |
| Missing data | hatch or void, not zero-intensity color |
| Imputed data | dotted texture plus lower opacity |
| Source unavailable | diagonal strike texture |
| Control artifact | desaturated neutral palette |
| Observed signal | high-contrast accent |
| Speculative annotation | dashed line or ghost layer |

Avoid rainbow color maps for scientific interpretation. They create false boundaries and poor perceptual ordering.

## 5. Layout Model

The preferred workbench layout has five zones:

```text
metadata / evidence rail
  |
  +-- field sequence strip
  +-- spectrogram plane
  +-- control distance panel
  +-- missingness and coverage map
  +-- structural surface map or provenance graph
```

The first screen should answer:

- what am I looking at;
- how it was produced;
- whether it is complete enough to interpret;
- whether controls exist.

## 6. Interaction Rules

Interactions should preserve analytical traceability:

- brushing time in the field sequence must highlight corresponding spectrogram frames;
- selecting a spectrogram ridge must reveal source samples and missingness;
- selecting a control must show its generation rule;
- selecting a graph region must show its contribution to structural features;
- exporting a figure must include metadata and evidence class;
- screenshots without metadata are not valid scientific artifacts.

## 7. First Prototype Targets

### Prototype A: Artifact Inspector

Input:

- `field-series.v0.1.example.json`;
- `spectrogram.v0.1.example.json`;
- `spectral-features.v0.1.example.json`;
- `control-report.v0.1.example.json`.

Views:

- metadata rail;
- field sequence strip;
- spectrogram plane;
- spectral feature summary;
- control distance panel.

Purpose:

- make the current v0.1 artifact set inspectable.

### Prototype B: Missingness-First Spectrogram

Input:

- field series with masks;
- spectrogram;
- missing-band report.

Views:

- missingness map above the spectrogram;
- masked regions overlayed on power plane;
- warning rail when missingness exceeds threshold.

Purpose:

- enforce `missing != zero` visually.

### Prototype C: Control Comparator

Input:

- signal spectral features;
- one or more control feature sets;
- control distances.

Views:

- distance bars;
- feature delta table;
- control generation notes.

Purpose:

- distinguish signal from transform or visualization artifact.

## 8. Accessibility Requirements

- Do not rely on color alone.
- Provide text labels for evidence class, missingness, and controls.
- Use perceptually ordered color scales.
- Preserve high contrast for metadata and warnings.
- Export alt text with scientific figures.
- Provide table views for all plotted values.

## 9. Scientific Failure Modes in Visualization

| Failure mode | Visual symptom | Mitigation |
| --- | --- | --- |
| Transform artifact | visually strong spectrogram with no controls | require control panel before claim export |
| Missingness collapse | blank or dark region interpreted as low signal | hatch and label missing regions |
| Cadence ambiguity | frequency scale shown without sample cadence | show cadence in axis label and metadata rail |
| Observer-frame erasure | figure lacks source/domain/surface context | require observer-frame banner |
| Overclaiming | figure title asserts detection or causality | require evidence-class subtitle |
| Graph layout hallucination | force layout interpreted as physical geometry | show layout method and alternate matrix view |

## 10. Design Direction

The visual language should feel like scientific instrumentation rather than dashboard decoration.

Recommended tone:

- dark or low-glare analytical canvas;
- precise typography;
- instrument-like grid and axes;
- restrained accent colors;
- explicit uncertainty and missingness texture;
- exportable figures with embedded metadata.

The aesthetic target is not generic cyber UI. It is a mission-control instrument for structural fields.
