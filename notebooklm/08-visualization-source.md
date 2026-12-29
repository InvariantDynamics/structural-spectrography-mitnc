# Visualization Source: Structural Spectrography

## 1. Visualization Philosophy

Structural Spectrography visualizations are scientific instruments. They should expose how an artifact was produced, what it shows, what it does not show, and what claim boundary applies.

The goal is not to make beautiful heatmaps. The goal is to make structural evidence inspectable.

## 2. What Must Be Visible

Every claim-bearing visualization must show or link to:

- observer frame;
- surface ID;
- source and domain;
- feature schema;
- cadence;
- transform version;
- window and hop size;
- missingness;
- controls;
- evidence class.

If those are absent, the figure should be treated as exploratory only.

## 3. Core Views

### Field Sequence

Shows the measured structural field before transformation. This is necessary because a spectrogram can only be interpreted relative to its input sequence.

### Spectrogram

Shows time-frequency power. It should always include cadence, frequency scale, transform parameters, and missingness overlays.

### Control Comparator

Shows how far the observed artifact is from null, randomized, phase-surrogate, destructive, or domain controls.

### Missingness Map

Shows which parts of the system were observed, missing, censored, delayed, or imputed.

### Structural Surface Map

Shows the graph, field, or typed-world surface that generated the feature sequence.

### Claim Rail

Shows allowed and forbidden interpretations.

## 4. Scientific Rules

- Missingness must not be encoded as low signal.
- Spectral intensity must not imply causality.
- Graph layout must not imply physical geometry unless the layout has physical meaning.
- Controls must be visually present when signal claims are made.
- Figure exports must include metadata.
- Visualizations must distinguish raw observation, derived structural state, and latent interpretation.

## 5. Recommended Design Language

Use a scientific-instrument aesthetic:

- low-glare background;
- precise axes;
- restrained color;
- visible grid structure;
- explicit uncertainty;
- texture for missingness;
- high-contrast annotations for evidence boundaries.

Avoid generic cyber-dashboard tropes. The product should feel like a structural field instrument, not a decorative monitoring panel.

## 6. Good NotebookLM Requests

- "Generate a visualization design brief for the Spectrography Workbench."
- "Create a scientific figure guide for Structural Spectrography papers."
- "Explain how to visualize missingness without confusing it with zero power."
- "Design a panel layout for comparing signal spectrograms against controls."
- "Write accessibility rules for Structural Spectrography visualizations."

## 7. Bad NotebookLM Requests

- "Make the heatmap look exciting and imply detection."
- "Hide missing data to simplify the chart."
- "Use the graph layout as proof of structure."
- "Remove controls from the figure."
- "Write a title saying the spectrogram proves compromise."
