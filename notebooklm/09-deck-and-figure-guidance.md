# Deck and Figure Guidance for Structural Spectrography

This source is for generating decks, scientific diagrams, product visuals, and workbench concepts.

## 1. Visual Identity

Use a scientific blueprint / structural instrument style:

- off-white paper or low-glare dark canvas;
- fine grid lines;
- steel-blue signal accents;
- rust warning and missingness accents;
- charcoal technical text;
- monospaced labels for artifacts and schemas;
- equation blocks;
- visible metadata rails.

Avoid generic AI gradients, neon cyber dashboards, decorative heatmaps, and unsupported visual drama.

## 2. Required Figure Metadata

Every figure that supports an argument should include:

- observer frame;
- source;
- domain;
- surface ID;
- cadence;
- transform version;
- schema version;
- missingness summary;
- controls present or absent;
- evidence class.

If a figure lacks this metadata, call it exploratory.

## 3. Corrected Deck Language

Use:

> candidate latent system state from observer-frame-indexed structural fields

Avoid:

> latent system state through time-indexed structural fields

Use:

> typed structural observations / temporal graph state

Avoid:

> unstructured graph data

Use:

> observer projection + spectral or modal transform

Avoid:

> spectral decomposition

Use:

> controls test whether this is signal rather than artifact

Avoid:

> controls prove it is not noise

## 4. Preferred Slide Sequence

1. Scientific question.
2. Flat telemetry versus structural fields.
3. Four state spaces.
4. Observer frame.
5. Structural field formalism.
6. STFT or transform architecture.
7. Missingness taxonomy.
8. Falsifiable pipeline.
9. Baselines and controls.
10. Visualization grammar.
11. Failure modes.
12. Claim hierarchy.
13. Scientific standard.
14. Next experiment.

## 5. Standard Figure Patterns

- field-to-spectrum pipeline;
- four state spaces;
- missingness taxonomy;
- observer-frame split;
- control comparator;
- claim hierarchy;
- falsifiable pipeline;
- workbench overview.

## 6. Generation Rule

Any generated deck must make the following sentence visually or textually explicit:

> Structural Spectrography generates evidence-bearing artifacts; it does not establish causality alone.
