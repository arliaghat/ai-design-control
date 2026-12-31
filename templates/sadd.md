# Software Architectural Design Description
1. Document control — ID, revision, status, history and approvals
2. Purpose and scope
3. References and definitions — SRS and RMF revisions

## 4. System Context
4.1 Insert technical context diagram with system centered and neighboring systems labeled.
4.2 NS ID | System | Description | Responsibility
4.3 External IF ID | Endpoints | SRS IF/DF | Type | Protocol | Format | Direction | Authentication | Error handling | Risks | Spec

## 5. System Decomposition
### 5.1 Hardware Decomposition
Hardware ID | Role | Resources | Connections | Limitations
### 5.2 Software Decomposition
Begin with hierarchy/dependency diagram covering all SW units.

| ID | SW Unit | Description | Satisfies | Design Spec. |
|---|---|---|---|---|
| | | | | |

For each unit record parent, dependencies, provided/required interfaces, pre/postconditions, error behavior, CQA, risks, design status and later code location. Include contracts here or in SDD.
### 5.3 External Decomposition
Insert diagram mapping internal units to local and remote dependencies.
EXT ID | Component | Description | Used by | Satisfies | Specification
Record version, supplier, license, source, direct/transitive, local/remote, ownership, data access, known anomalies, limitations, security, affected SR/CQA/risks, updates, replacement, failure consequences and SOUP applicability. Reference applicable SOUP, model, service and resource records. Mark deferred SDD scope, unit, ID and status.

## 6. Deployment View
Insert device → execution environment → deployed units diagram.
6.1 Recommended hardware (CPU, memory, GPU, disk, network, display, peripherals)
6.2 Recommended software (OS, runtime, browser, drivers, services, database)
6.3 Minimum supported profile where known and SR references

## 7. Runtime View
Draw normal and exceptional workflows with user actions, automated actions, units, decision points, start/end states. Cover failure, retry, timeout, interruption, cancellation, concurrency, recovery, shutdown and state diagrams as applicable.

## 8. Security Architecture
8.1 System security — trust boundaries, access, authentication, secrets, secure communication/storage, diagnostics, updates, dependencies, RCM references.
8.2 Data privacy — purpose, minimization, personal security, flow diagram with actors, processes, stores and trust boundaries. Inventory data ID, type, purpose, location, access, retention, protection through backup and deletion.
8.3 AI processing — local/cloud, provider, sensitive inputs, prompts, logs, transfer necessity, model replacement impacts.

## 9. Architectural Key Aspects
Record applicability, decision, rationale, SR/CQA and limits for maintainability, persistence, performance, internationalization/localization, scalability, reliability, recovery, modularity, testability, portability, observability/diagnostics, backward compatibility and extensibility. Justify N/A.

## 10. Development Environment
10.1 Standards — coding, naming, documentation, relevant technical and security rules
10.2 Methods — review, testing approach, dependency handling, static analysis, AI rules
10.3 Tools — item, version, purpose, configuration path, clean environment setup

## 11. Architectural decisions
ADR ID | Context | Alternatives | Decision | Rationale | Consequences | SR | Risk | Status
## 12. Review and approval
DR-02 / manifest reference
