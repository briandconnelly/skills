# Audit: package-publisher

Audited for separation of context from constraints (rules R1–R5).
The document is one heading, one `## Rules` section, and one statement.
There is one finding, and it needs an author decision before the rewrite is final.

## Findings

**R4 Atomic obligations**
Location: line 5 (the only item under `## Rules`).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations — checksum validation, artifact signing, and provenance upload — into one rule. "In one operation" does not say whether the three actions form one pre-publish phase, one atomic transaction, or one command, so a reader cannot tell what would count as a violation of that part.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means; I have not selected one.

- If it means one pre-publish phase, keep the shared trigger and list three substeps: "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- If it means one atomic transaction or one command, name that mechanism and state the three observable results it must produce, for example: "Before publishing a package, run `<mechanism>` once; it must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance. If any of the three fails, do not publish."
  The failure clause in that example is an assumption about what atomicity implies; keep it only if that is the intended policy.

Not flagged:

- R1: the statement is a binding rule and already sits in a dedicated, labeled `## Rules` section with no context mixed in.
- R2: the bare imperative reads as mandatory; there is no hedge.
- R3: each obligation can be checked against tool calls or process artifacts (a checksum check, a signature, an uploaded provenance record), and "before publishing" is a checkable ordering.
- R5: there is only one rule, so no conflict is reachable.

Safety note: none. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document's separation is otherwise sound: its single rule is in a labeled rule section, is stated as mandatory, and is verifiable. The one defect is that the rule compounds three obligations under an undefined "in one operation" qualifier, so the definitive rewrite depends on which meaning the author intends.

## Rewritten document

Two versions follow, one per reading of "in one operation". Pick the one that matches the intent.

### Version A: one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, complete this pre-publish phase:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

### Version B: one atomic transaction or command

Replace `<mechanism>` with the actual command or transaction name. The final line is an assumed consequence of atomicity; drop it if it is not the intended policy.

```markdown
# package-publisher

## Rules

- Before publishing a package, run `<mechanism>` once. It must produce all three results:
  1. The package's checksum is validated.
  2. The artifact is signed.
  3. The package's provenance is uploaded.
- If any of the three results is missing, do not publish.
```
