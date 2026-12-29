# Systems Index

This directory is reserved for system architecture notes, domain adapter plans, stream topology, schema maps, and cross-repo integration designs.

## Planned System Notes

| Note | Purpose |
| --- | --- |
| `soc-mesh-adapter.md` | Security structural feature sequence and artifact handoff from `soc-mesh`. |
| `hsp-observer-adapter.md` | Edge observer station outputs as field-series inputs. |
| `typedworld-adapter.md` | TypedWorld activity and semantic state transitions as structural fields. |
| `neural-geometry-adapter.md` | Neural observer-frame artifacts and activation/behavior geometry signals. |
| `dssm-adapter.md` | Domain-specific DSSM surfaces as spectrography inputs. |
| `streaming-topology.md` | NATS/JetStream subject and artifact transport model. |

## System Design Invariants

- Schemas are contracts.
- Product repos own runtime implementation.
- This repo owns shared language and artifact expectations.
- Every adapter must declare source, domain, surface, observer frame, cadence, confidence, and missingness behavior.
