# Audit: package-publisher

The document has one finding: its single rule bundles three obligations, and "in one operation" can be read two ways, so the rewrite depends on a decision only you can make.
Both candidate rewrites are given below; I have not picked one.

## Findings

**R4 Atomic obligations**
Location: line 5, the only item under `## Rules`.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload). "In one operation" does not say whether they form one pre-publish phase or one atomic command or transaction. The two readings differ in behavior: under the first, three separate tool calls comply; under the second, they violate the rule.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means.
- Alternative A, one pre-publish phase: keep the shared trigger and list three substeps (see Rewrite A).
- Alternative B, one atomic command or transaction: name the mechanism and state the three results it must produce (see Rewrite B).

Not flagged:
- R1: the rule sits in a dedicated, labeled `## Rules` section, and the section contains no context or facts.
- R2: the bare imperative reads as mandatory; there is no hedge.
- R3: each obligation, and the "before publishing" ordering, can be checked against tool calls and process artifacts.
- R5: there is only one rule, so no conflict is reachable.

Safety note: none. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document separates rules from context correctly: its only statement is a binding rule, stated with mandatory strength in a labeled rule section.
Its one defect is a compound rule whose "in one operation" qualifier leaves it unclear whether three separate steps comply.
Until that is settled, no single rewrite can claim to preserve the intended behavior.

## Rewritten document

### Rewrite A: "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, complete this pre-publish phase:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

### Rewrite B: "one operation" means one atomic command or transaction

Replace `<mechanism>` with the command or transaction you intend; the original does not name it, and I have not invented one.

```markdown
# package-publisher

## Rules

- Before publishing a package, run `<mechanism>` as a single operation.
- Never perform checksum validation, artifact signing, or provenance upload as separate operations.
- Before publishing, the operation must have validated the package's checksum.
- Before publishing, the operation must have signed the artifact.
- Before publishing, the operation must have uploaded the package's provenance.
```
