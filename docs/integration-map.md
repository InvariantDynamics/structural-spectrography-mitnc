# Integration Map

This document maps Structural Spectrography to the active InvariantDynamics and Resonance Systems repositories discovered from GitHub and the local workspace.

## Primary Implementation Repositories

| Repo | Link | Integration role |
| --- | --- | --- |
| `soc-mesh` | https://github.com/InvariantDynamics/soc-mesh | First implemented spectrography package and CLI; security corpus, controls, artifact hashes. |
| `horizon-sensor-package` | https://github.com/InvariantDynamics/horizon-sensor-package | Edge sensor and observer station substrate; future source of structural observations. |
| `neural-geometry` | https://github.com/InvariantDynamics/neural-geometry-mitnc | Observer-frame fidelity, structural neural observability, Neural Atlas product architecture. |
| `structural-observability` | https://github.com/InvariantDynamics/structural-observability-mitnc | Earlier theory and experiments for structural observability, decision geometry, perceptual shadows. |
| `interferometric-systems-intelligence` | https://github.com/InvariantDynamics/interferometric-systems-intelligence | Physical measurement and calibration-aware structural observability lineage. |

## Platform and Product Repositories

| Repo | Link | Integration role |
| --- | --- | --- |
| `typed-world-platfrom` | https://github.com/InvariantDynamics/typed-world-platfrom | TypedWorld product platform; potential semantic-state and activity-mesh spectrography consumer. |
| `typedworld.ai` | https://github.com/InvariantDynamics/typedworld.ai | Public TypedWorld narrative and marketing surface. |
| `typed-world-code` | https://github.com/InvariantDynamics/typed-world-code | TypedWorld code references and semantic object concepts. |
| `typed-world-gate` | local workspace | Gateway and access concepts for typed worlds. |
| `Orion-platform` | https://github.com/InvariantDynamics/Orion-platform | Horizon/Orion platform services and control-plane concepts. |
| `orion-cartography-suite` | https://github.com/InvariantDynamics/orion-cartography-suite | Cartography and topology UX patterns. |
| `invariantdynamics-site` | https://github.com/InvariantDynamics/invariantdynamics-site | Company/product narrative surface. |
| `resonancesystems.ai` | https://github.com/InvariantDynamics/resonancesystems.ai | Resonance Systems brand/product narrative surface. |

## Research and Geometry Repositories

| Repo | Link | Integration role |
| --- | --- | --- |
| `distributed-knowledge-mesh` | https://github.com/InvariantDynamics/distributed-knowledge-mesh | Mesh objects, topology, surrogate-state, and knowledge substrate patterns. |
| `knowledge-replicable-geometry` | https://github.com/InvariantDynamics/knowledge-replicable-geometry | Geometry theory and TeX research lineage. |
| `integrated-forces-model` | https://github.com/InvariantDynamics/integrated-forces-model | Earlier force-field and decision framework lineage. |
| `model-interface-gateway` | https://github.com/InvariantDynamics/model-interface-gateway | Transport-neutral model/interface contracts and gateway patterns. |
| `model-interface-gateway-oss` | https://github.com/InvariantDynamics/model-interface-gateway-oss | Public OSS gateway reference. |

## Domain DSSM and Observer Repositories

| Repo | Link | Integration role |
| --- | --- | --- |
| `health-dssm` | https://github.com/InvariantDynamics/health-dssm | Healthcare DSSM surfaces, workbench patterns, domain-specific validation. |
| `crypto-dssm` | https://github.com/InvariantDynamics/crypto-dssm | Crypto/market structural analysis and DSSM conventions. |
| `k8s-dssm` | https://github.com/InvariantDynamics/k8s-dssm | Kubernetes DSSM work. |
| `k8s-corpus-dssm` | local workspace | Kubernetes corpus and DSSM experiment planning. |
| `fieldmind` | https://github.com/InvariantDynamics/fieldmind | Terrain-aware autonomy, mission planning, fleet telemetry; potential physical/field spectrography domain. |
| `rover` | https://github.com/InvariantDynamics/rover | Robotics and sensor-bench experiments. |

## Security and Infrastructure Repositories

| Repo | Link | Integration role |
| --- | --- | --- |
| `aws-infra` | https://github.com/InvariantDynamics/aws-infra | AWS infrastructure patterns. |
| `gcp-infra` | https://github.com/InvariantDynamics/gcp-infra | GCP infrastructure patterns. |
| `synadia-cloud` | https://github.com/InvariantDynamics/synadia-cloud | NATS/Synadia topology and cloud integration references. |
| `azure-hound` | https://github.com/InvariantDynamics/azure-hound | Azure topology and inventory signals. |
| `inventory-intake-service` | https://github.com/InvariantDynamics/inventory-intake-service | Inventory ingestion patterns. |

## Quantum Repositories

| Repo | Link | Integration role |
| --- | --- | --- |
| `quantum-horizon` | https://github.com/InvariantDynamics/quantum-horizon | Quantum observability product surface. |
| `quantum-orchestrator` | https://github.com/InvariantDynamics/quantum-orchestrator | Quantum workflow orchestration. |
| `quantum-typedworld` | https://github.com/InvariantDynamics/quantum-typedworld | Quantum typed interfaces and product semantics. |

## Planning and GTM Repositories

| Repo | Link | Integration role |
| --- | --- | --- |
| `product-planning` | https://github.com/InvariantDynamics/product-planning | Portfolio planning, roadmap coordination, and product briefs. |
| `business-writing` | https://github.com/InvariantDynamics/business-writing | Executive writing, positioning, and narrative assets. |
| `GTM-research` | local workspace | Market and buyer research inputs. |

## Integration Principles

- This repo owns language, contracts, and evidence discipline.
- Product repos own implementation, runtime, deployment, and operational tests.
- Shared schemas should be referenced, pinned, and validated rather than copied ad hoc.
- NATS/JetStream is the preferred event substrate for streaming and replayable integrations where it already exists.
- Generated artifacts should be reproducible from commands in owner repos.
- Cross-repo links must distinguish implemented capability from planned integration.
