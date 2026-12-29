# NotebookLM Source Pack: Structural Spectrography

This directory contains NotebookLM-ready source material for generating technical, scientific, and product-adjacent materials about Structural Spectrography.

The goal is not to create marketing copy. The goal is to give NotebookLM a disciplined source base that preserves the theory, math, scientific boundary, artifact contracts, and failure modes of the program.

## Recommended Upload Order

Upload these files in order:

1. [`01-scientific-foundations.md`](01-scientific-foundations.md)
2. [`02-mathematical-formalism.md`](02-mathematical-formalism.md)
3. [`03-observer-frame-and-measurement.md`](03-observer-frame-and-measurement.md)
4. [`04-experimental-design-and-validation.md`](04-experimental-design-and-validation.md)
5. [`05-claim-boundaries-and-failure-modes.md`](05-claim-boundaries-and-failure-modes.md)
6. [`06-terminology-and-question-bank.md`](06-terminology-and-question-bank.md)
7. [`07-literature-and-evidence-map.md`](07-literature-and-evidence-map.md)
8. [`08-visualization-source.md`](08-visualization-source.md)
9. [`09-deck-and-figure-guidance.md`](09-deck-and-figure-guidance.md)

Optional supporting repo sources to upload after the source pack:

- [`../docs/research-charter.md`](../docs/research-charter.md)
- [`../docs/formal-framework.md`](../docs/formal-framework.md)
- [`../docs/artifact-contracts.md`](../docs/artifact-contracts.md)
- [`../docs/conformance.md`](../docs/conformance.md)
- [`../docs/claim-discipline.md`](../docs/claim-discipline.md)
- [`../schemas/README.md`](../schemas/README.md)

## Source Pack Rules

NotebookLM outputs should preserve these boundaries:

- Structural Spectrography is a proposed observer-frame methodology for dynamic structural systems.
- It is grounded in established mathematical objects: time-indexed signals, typed graphs, graph signals, transforms, controls, statistical evaluation, and partially observable systems.
- Current implemented evidence is bounded. The strongest current implementation reference is SOC Mesh synthetic identity-compromise spectrography.
- Spectrograms and structural transforms do not prove causality by themselves.
- Missing data is not zero.
- Source, domain, surface, and observer frame are separate concepts.
- Controls and negative controls are required before signal claims harden.

## Good NotebookLM Prompts

- "Generate a technical whitepaper explaining Structural Spectrography for systems researchers. Preserve all caveats and claim boundaries."
- "Create a lecture outline on the mathematical formalism of Structural Spectrography. Include definitions, notation, and examples."
- "Draft an experiment plan to test whether temporal graph geometry adds predictive signal beyond flat telemetry features."
- "Explain the difference between a structural field, observer frame, spectrogram, and surrogate state model."
- "Create a reviewer checklist for determining whether a Structural Spectrography claim is supported by evidence."
- "Separate the established background concepts from the proposed Structural Spectrography extensions."
- "Generate a visualization design brief for the Spectrography Workbench while preserving missingness, controls, and evidence boundaries."

## Bad NotebookLM Prompts

Avoid prompts that force unsupported conclusions:

- "Prove that Structural Spectrography detects all cyberattacks."
- "Write a sales claim that says this replaces SIEMs."
- "Explain why spectrograms prove causality."
- "Ignore controls and just describe the method as validated."
