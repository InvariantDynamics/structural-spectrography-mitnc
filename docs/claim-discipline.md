# Claim Discipline

Structural Spectrography is a research program and product architecture. Its credibility depends on restrained claims, explicit evidence classes, and reproducible artifacts.

## Claim Classes

| Class | May say | Must not say |
| --- | --- | --- |
| Established | Reproduced under documented commands and controls. | Generalizes to other domains without evidence. |
| Implemented | Exists in a named repo with tests or artifacts. | Validated for production use. |
| Plausible | Supported by theory, adjacent work, or design reasoning. | Proven or benchmarked. |
| Speculative | Candidate research direction. | Product-ready or scientifically established. |
| Rejected | Known unsafe or misleading. | Use as product language. |

## Current Safe Claims

- Structural Spectrography can represent fixed-cadence structural feature sequences as time-frequency artifacts.
- `soc-mesh` contains a deterministic implementation for synthetic identity-compromise security features.
- Missing observed values must fail closed rather than become zeros.
- Control reports are necessary to distinguish signal from transform artifact or visualization artifact.

## Current Unsafe Claims

- Spectrograms prove causal mechanisms.
- Structural Spectrography replaces SIEM, graph analysis, clinical review, or scientific instrumentation.
- Neural, medical, financial, security, or physical-domain signatures are validated before domain-specific controls exist.
- Any current artifact is frame-neutral.

## Review Checklist

Before merging docs or product language:

- Does the claim name its evidence class?
- Is the owner repo linked when implementation is mentioned?
- Are missingness, confidence, calibration, or blind spots represented when relevant?
- Are controls described before signal claims?
- Are domain-specific claims tied to a domain-specific corpus or benchmark?
- Are speculative features explicitly marked speculative?

## External Narrative Rule

Public-facing language may describe Structural Spectrography as a method for observing dynamic structural signatures. It must not imply validated forecasting, clinical diagnosis, security detection superiority, model safety certification, or physical-instrument discovery without the corresponding evidence package.
