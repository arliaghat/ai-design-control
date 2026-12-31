# Risk Management File
Use [RMF](../templates/rmf.md) and both catalogs. Apply Basic, Standard or Enhanced depth based on consequence, complexity and uncertainty. All retain identification, evaluation, control, tracing, residual review and PO approval. Increase failure analysis, quantitative evidence and independent expertise with risk. Document project-specific limits. Keep security visible even offline.

Phase 1: screen product, development process and project risks. Ask about absence, error, unnoticed error, misuse, data loss/disclosure, external failure and maintainability. Record PR ID, scenario, cause, event, consequence, preliminary severity (Negligible/Minor/Moderate/Major/Critical or Unknown), evidence and feasibility impact (none, investigate, modify scope, potential showstopper). Derive needs when warranted. No scoring yet.

Phase 2: preserve each PR link when creating R IDs. Record family, multiple categories where relevant, and one causal chain per risk. Product categories: functional, use, safety, Security & Privacy, integrity/availability, performance, reliability, interoperability. Project: economics, legal/licensing, resources, schedule, feasibility, vendors, sustainability, operations. Assess [development risks](../catalogs/ai-development-risks.yaml) individually and add novel risks. Assess [security](../catalogs/security-privacy-risks.yaml) in both product and development contexts. Record reason for N/A, including for offline products.

Obtain PO agreement on acceptability rules before scoring. Default proposed matrix, ordered by severity S1 to S5:
| Probability | Negligible | Minor | Moderate | Major | Critical |
|---|---|---|---|---|---|
| P5 Frequent | Medium | High | Critical | Critical | Critical |
| P4 Likely | Medium | High | High | Critical | Critical |
| P3 Possible | Low | Medium | High | Critical | Critical |
| P2 Unlikely | Low | Low | Medium | High | Critical |
| P1 Rare | Low | Low | Medium | High | High |

Anchor impact from negligible, easily reversible, significant rework, serious loss to irreversible or safety-critical harm. Calibrate frequency from exceptional to routine per operation, change or release. Record evidence and denominator. Missing evidence remains Unknown, never default to midpoint. No RPN. Low: document rationale. Medium: consider reduction and justify. High: require controls and special review. Critical: block release until reduced. Unknown: investigate proportionately and flag unresolved consequential uncertainty. Gate 2 approves the plan, never release or proven effectiveness.

Prioritize elimination, design reduction, protection, detection/recovery, then information/warnings/training. Explain selections and rejected stronger options. Assign RCM IDs, targets (SR, architecture, process or project), responsibilities and expected effect. Check each control for new risks and common causes. Keep severity unchanged unless consequence itself changes. Record initial and predicted residual estimates separately. Reserve implementation, effectiveness, evaluated residual, overall combined risk, PO acceptance and monitoring fields for evidence in future phases. No credit for unverified controls.
