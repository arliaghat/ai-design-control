# AI Design Control · 0.1.1

Portable, opt-in software design workflow for Product Owners. English instructions, independently selectable conversation and deliverable languages. No automatic installation. Use a compatible agent with access to this directory. Explicitly invoke $ai-design-control or ask it to follow SKILL.md and its relative links.

Example: “Start Feasibility for a local note editor. Speak Persian, draft in English. First ask where to keep product records, then collect intended use and original feedback. Stop for my review.”

Start a separate product workspace. Keep approved project documents there. Never include private data in a public repository. If the agent cannot browse, read files or run commands, record gaps and do not claim those actions.

## Project Initialization
Follow [initialization](references/project-initialization.md) before intake or resume. Select an existing product repository, request a new one with explicit visibility, or use local Git. Review the branch and separate read/write checks. Save the [configuration template](templates/project.yaml) as `.ai-design-control/project.yaml` in the product repository. No write permission means draft-only work after the destination is confirmed. No destination means informal discussion only.

## Scope
Feasibility → DR-01 and PO approval → Design → DR-02 and PO approval → stop.
Development, Verification & Validation and Maintenance are not yet implemented. The risk file includes deferred fields. This is a general method, not a compliance determination.

## Check the package
Python 3.9+ standard library only for these commands:
```sh
python3 scripts/validate-traceability.py examples/trace.json
python3 tests/check.py
```
The sample is a synthetic fragment, not a complete project. The checker validates core IDs, coverage and selected relationships, not semantics, approval, Git history or risk effectiveness. See references/traceability.md.

## Planned increments
0.2 Development · 0.3 Verification & Validation · 0.4 Maintenance · 0.5 cross-phase refinement · 0.6 field trials · 1.0 stable release subject to review.
