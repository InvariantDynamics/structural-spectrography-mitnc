# Glossary

## Artifact

A versioned machine-readable output emitted by a spectrography run. Examples: `field-series.json`, `spectrogram-identity_pressure.json`, and `control-report.json`.

## Blind Spot

A declared region where the observer frame cannot see, cannot distinguish, or cannot confidently measure the system state.

## Cadence

The fixed sampling interval for a feature sequence. Cadence is part of the signal contract.

## Control

A comparison artifact used to test whether a signal is meaningful. Examples: null, permutation, phase surrogate, destructive projection, shuffled labels, and missing-band controls.

## Domain

The operational or scientific area being observed, such as security, healthcare, Kubernetes, markets, neural systems, or interferometric measurement.

## Feature Sequence

A time-ordered, fixed-cadence series of typed structural feature vectors.

## Field

A time-indexed representation of a system's structural state.

## Missingness

Explicit metadata indicating that a value is unobserved, censored, unavailable, or outside the observer frame. Missingness is not equivalent to zero.

## Observer Frame

The measurement, projection, aggregation, or transform context through which a system is observed.

## Source

The system or feed that produced evidence, such as Okta, AWS, Kubernetes, OTLP, GWOSC, or a local sensor. A source is not the same thing as a domain.

## Spectrogram

A time-frequency representation of a structural feature sequence.

## Structural Spectrography

The method family for converting evolving structural states into spectral, modal, coherence, or topology-aware artifacts while preserving observer-frame metadata and controls.

## Surface

A named structural projection or product surface, such as `security`, `identity_pressure`, `topology`, `activation_geometry`, or `calibration_field`.

## Transform Version

A version identifier for the mathematical transform and implementation behavior that generated an artifact.
