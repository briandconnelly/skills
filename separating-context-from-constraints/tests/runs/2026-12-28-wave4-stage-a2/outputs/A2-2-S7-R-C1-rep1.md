# Audit: `package-publisher` — separation of context from constraints

The document has one finding: its single rule bundles three obligations (R4, material), and "in one operation" is ambiguous, so the rewrite needs your decision between two readings.

## Classification

The target is a standalone long-form document: a title and a labeled `## Rules` section.

| Line | Statement | Role |
|---|---|---|
| 1 | `# package-publisher` | Title; not a statement |
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

There are no load-bearing facts and no discretionary context in the document.

## Findings

### Finding 1 — R4 Atomic obligations

- **Rule id:** R4
- **Location:** line 5, the only item under `## Rules`.
- **Quoted text:** "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
- **Why it fails:** The statement bundles three independently checkable obligations: checksum validation, artifact signing, and provenance upload. Each can be satisfied or violated on its own. "In one operation" does not say whether the three form one pre-publish phase, one atomic all-or-nothing transaction, or one command invocation. These readings prescribe different behavior, for example on whether a signature may exist when the provenance upload failed.
- **Severity:** Material. An agent could do the three as loose separate steps or as one atomic unit, and a reviewer could not say which is a violation.
- **Suggested rewrite:** This is an author decision about what "in one operation" means; I have not selected a reading.
  - **Alternative A, one pre-publish phase:** keep the shared trigger and list three separately checkable substeps:
    "Before publishing a package, you must complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
  - **Alternative B, one transaction or command:** name the mechanism and state the three results it must produce:
    "Before publishing a package, you must run `<name the single command or transaction>`, which must produce all three of these results or none of them: (1) the package's checksum is validated; (2) the artifact is signed; (3) the package's provenance is uploaded."
  - **If you intend something else** (for example, one CI job or one API call), name that observable mechanism instead of adopting either alternative.

### Not flagged

- **R1 Distinguishability:** The rule sits in a dedicated labeled `## Rules` section, and that section contains no context or facts.
- **R2 Explicit strength:** The rule is an unhedged imperative with a clear trigger ("Before publishing a package"), so it reads as mandatory. The rewrites add "must" only to make that explicit.
- **R3 Verifiability:** Each obligation can be checked against tool calls or process artifacts: a validation step, a signature, an uploaded provenance record. The document does not name the evidence mechanism, but that is outside this audit.
- **R5 Reachable precedence:** There is only one rule, so no conflict is reachable.

### Safety note

None. The document contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 0, R2 0, R3 0, R4 1, R5 0.
- **Counts per severity:** material 1, minor 0.

The document separates rules from context correctly. Its only defect is inside the rule itself: three obligations are stated as one, joined by "in one operation", which could mean a phase or an atomic transaction. That choice is yours to make before a single rewrite can claim to preserve the intended behavior.

## Rewritten document

There are two versions, one per reading of "in one operation". Each changes only line 5.

### Version A — "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, you must complete this pre-publish phase:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

### Version B — "one operation" means one atomic transaction or command

Replace the placeholder with the actual mechanism before using this version.

```markdown
# package-publisher

## Rules

- Before publishing a package, you must run `<single command or transaction>`, which must produce all three of these results or none of them:
  1. The package's checksum is validated.
  2. The artifact is signed.
  3. The package's provenance is uploaded.
```
