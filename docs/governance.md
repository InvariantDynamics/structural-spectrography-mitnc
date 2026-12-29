# Governance

## Repository Role

This repository owns research framing, artifact contracts, product-suite design, and cross-repo coordination for Structural Spectrography. Runtime implementation belongs in product repos unless a shared reference library is deliberately created.

## Contribution Rules

- Keep docs professional, research-grade, and claim-disciplined.
- Link implementation claims to owner repos and paths.
- Mark speculative ideas as speculative.
- Do not commit secrets, credentials, customer telemetry, patient data, private model payloads, raw activations, downloaded models, or large generated artifacts.
- Prefer schemas, manifests, and small synthetic fixtures over prose-only contracts.

## Artifact Policy

Allowed:

- Small synthetic examples.
- Schema files.
- Metadata-only manifests.
- Publication drafts.
- Product briefs and architecture memos.

Not allowed by default:

- Raw telemetry.
- Customer data.
- Patient data.
- Model weights.
- Raw prompts or activations from private tests.
- Generated benchmark payloads.
- Unreviewed binary artifacts beyond existing foundational documents.

## Review Requirements

Research docs must be reviewed for:

- evidence class;
- scope and non-goals;
- unsafe overclaims;
- link validity;
- terminology consistency;
- artifact hygiene.

Product docs must also identify:

- owner repo;
- input contract;
- output contract;
- validation path;
- rollback path;
- buyer/operator surface;
- non-goals.

## Naming Rules

- Use `Structural Spectrography` for the method family.
- Use `Horizon Spectrography` only for productized Horizon-facing modules.
- Use domain prefixes when claims are domain-specific: `Security Spectrography`, `Neural Atlas Spectrography`, `Edge Observer Spectrography`.
- Do not introduce new product names unless the module has a distinct buyer or operator job.

## Promotion Process

Research idea -> contract note -> schema -> synthetic fixture -> implementation repo prototype -> controls -> golden artifact -> product brief -> product integration.
