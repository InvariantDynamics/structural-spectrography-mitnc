# Structural Spectrography Visual Identity

This document captures the recommended visual identity for Structural Spectrography diagrams, decks, figures, and future workbench prototypes.

## 1. Design Principle

Structural Spectrography should look like a scientific instrument for structural fields.

The visual identity should communicate:

- measurement discipline;
- observer-frame awareness;
- mathematical seriousness;
- missingness and uncertainty;
- controlled inference;
- reproducible artifacts.

It should not look like a generic security dashboard, AI product landing page, or decorative analytics template.

## 2. Reference Aesthetic

The initial NotebookLM methodology deck suggests a strong direction:

- technical paper background;
- blueprint grid;
- thin rule lines;
- steel-blue measurement accents;
- rust warning/control accents;
- charcoal text;
- equation blocks;
- taxonomy diagrams;
- scientific checklists.

This should be refined into a consistent design system.

## 3. Palette

Recommended semantic palette:

| Role | Color family | Use |
| --- | --- | --- |
| Background | warm off-white / low-glare paper | decks, exported figures |
| Primary text | charcoal / blue-black | headings and body |
| Structural signal | steel blue | observed structural features |
| Control artifacts | desaturated slate | nulls, controls, baselines |
| Warning / missingness | rust / oxide | missingness, invalid assumptions, claim warnings |
| Positive highlight | muted cyan | selected observer frame or active region |
| Grid / axes | cool gray | measurement scaffolding |

Rules:

- Use rust sparingly. It should mean warning, missingness, or evidence constraint.
- Do not use rainbow heatmaps for scientific claims.
- Use texture as well as color for missingness.

## 4. Typography

Recommended typography direction:

- high-contrast serif or technical editorial face for deck titles;
- monospaced technical face for equations, schemas, field labels, and artifact names;
- narrow grotesk or humanist sans for labels and axes.

The typography should feel like a research memo and instrument panel, not a generic SaaS dashboard.

## 5. Diagram Primitives

Standard primitives:

- observer projection frame;
- structural field grid;
- typed node and edge marks;
- field sequence strip;
- spectrogram plane;
- missingness hatch;
- control comparator;
- claim hierarchy block;
- evidence rail;
- artifact hash badge.

Each primitive should have a defined semantic meaning.

## 6. Figure Metadata Standard

Every serious figure should include a metadata band or side rail:

- artifact ID or hash;
- surface ID;
- observer frame;
- source;
- domain;
- cadence;
- transform version;
- schema version;
- controls present;
- missingness summary;
- evidence class.

Figures without metadata are exploratory sketches, not scientific artifacts.

## 7. Deck Style Rules

- Lead with the question or invariant.
- Show the measured object before the transformed artifact.
- Put caveats on the slide, not in speaker notes only.
- Use claim hierarchy to prevent overreach.
- Make missingness visible.
- Show controls before saying signal.
- End with the scientific standard or next experiment.

## 8. Workbench Style Rules

- Low-glare canvas for long analysis sessions.
- Fixed metadata rail.
- Linked brushing between field sequence and spectrogram.
- Explicit control panel adjacent to signal view.
- Missingness overlay always available.
- Export includes metadata.
- Unsupported claims are disabled or clearly marked.
