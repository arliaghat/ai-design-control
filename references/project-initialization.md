# Project Initialization
Run before Feasibility and on resume. This is a prerequisite outside the five phases. It grants no approval.

## Identify the product
Inspect only authorized workspace metadata. Reuse an unambiguous product target or explicit PO selection. An installed skill, its source repository, a random current directory and a list of accessible repositories cannot establish the product destination.

If the destination is missing or ambiguous, the first response must ask the Product Owner for a repository URL or owner/name, a local Git path, or a request to create a repository. Ask before requesting Intended Use or Voice of Customer. Also ask only for missing project name, new/existing product, PO role, working branch if unclear, conversation language, independent document language and custom documentation path. Suggest the user's language for both and docs/design-control/ as defaults. Preserve previously provided answers.

Example: “Where should this product's design records live? Send the repository URL, identify a local Git checkout, or tell me to create a new repository and specify owner, name and visibility.”

## Resolve the destination
- Existing remote: verify owner/name, visibility, default and selected branches, actual file listing or branch head, project instructions, existing records and reviews. Check whether a local remote and selected branch match. Do not equate a missing document with a new product.
- New remote: confirm owner, name, visibility and authorization before creation. Never default to public. Verify the resulting location. For an empty repository agree on the initial branch and authorized first commit. If creation is unavailable, state the limitation and request the missing setup only.
- Local: inspect Git root, branch, status, history and existing files. Resolve detached HEAD or mismatched paths before writing. Initialize a new Git directory only with permission. Never require a remote for local-only work.
- Resume: read .ai-design-control/project.yaml if present. Compare it with the actual repository, applicable instructions and dated, revision-specific review evidence. If inconsistent, describe the conflict and resolve it with the PO. Preserve unrecognized settings. Never advance based on a phase field alone.

## Report initialization before Activity 1
Report product, PO role, repository, provider, visibility, branch and head or empty status, read and write checks with evidence, documentation path, existing documents, languages, skill version, last evidenced gate, readiness and next action. Use Verified, Denied or Unverified per capability. Distinguish local writes, remote writes and branch restrictions. Read success or a reported account permission does not prove a direct push. Do not create probe commits. Use actual authorized writes to verify their respective scope.

- Pending: destination, branch or material conflict unresolved. Offer informal discussion only. Do not initiate formal intake or save project records.
- Draft only: confirmed destination but insufficient access. Report the exact limitation. Allow provisional work when requested. No claims of tracking or baseline.
- Ready: target and branch established, authorized access confirmed for the chosen workflow, configuration saved and checked. Start Feasibility for new projects or resume the last evidenced step. An authorized first configuration save may establish write access. For protected branches distinguish a proposed change from a merged record.

## Persist and resume
Use [project template](../templates/project.yaml) in the product repository only. Obtain missing write authorization. Keep credentials, private paths, personal contact data and tokens out. Use a project-relative documentation directory inside the checkout. Preserve existing settings and review the diff. Track the configuration from initialization onward. Record actual skill version and changes, not a fictional upgrade history. Verify committed content at the intended branch and report pending publication separately. Update phase and approval pointers only from real evidence. If there is no approval, keep gate and reference null. Never install this skill or change account permissions as part of initialization.
