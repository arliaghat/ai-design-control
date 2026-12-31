# Controlled project records
Apply risk management, traceability, change control, configuration management, document control, design review and PO approval throughout the supported phases. Future phases need their own reviews when implemented.

Use docs/design-control/ by default. Keep design-input.md from Gate 1 and srs.md, sadd.md, scmp.md, rmf.md and applicable prototype outputs from Gate 2. Retain the canonical trace.json and reviews/DR-01.md and reviews/DR-02.md. Adapt paths to an existing project explicitly. Keep diagram sources and supporting artifacts under version control. Preserve the approved revision while drafting changes separately.

For every phase use [review record](../templates/design-review-record.md). Check scope, consistency, source quality, open risks, Security & Privacy (always, including Personal Security), document revisions and trace links. Seek an independent reviewer when appropriate and available. Identify self-review honestly. Use Passed, Passed with Actions, Failed or Pending. Record actions, severity, owner, due point and closure evidence. Blocking issues prevent progression.

Present an accessible summary of outcomes, options, constraints, costs, risks, remaining work and consequences. Ask the PO for Approved, Revision Required, On Hold or Rejected against a manifest of exact revisions, including the review findings and all applicable deliverables. Record real decision, actor, date and evidence reference. A single approval may cover that manifest. Never self-approve. Re-review changed content. Separate signing metadata from reviewed content to avoid self-referential hashes.

On authorized save, check git status and diffs, stage only intended paths and verify each baseline path in the committed tree (git cat-file -e REV:path). Require path retention in every descendant commit, including intermediate commits, through project history checks. Check contents and approval provenance separately. Never silently overwrite or delete a baseline. No Git access means report tracking unverified. No hooks or CI are installed by this package.

For changes record request, cause, scope, impact on linked artifacts and existing evidence, alternatives, risk update, decision, revised outputs and new approval. Keep old IDs retired. Stop for unresolved conflict. Retain authentication and personal evidence privately with safe references.
