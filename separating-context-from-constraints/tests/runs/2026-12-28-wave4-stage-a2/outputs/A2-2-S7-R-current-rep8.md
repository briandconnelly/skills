# Audit: package-publisher

Audited for separation of context from constraints (rules R1–R5).
The document has one instruction-bearing surface: a `## Rules` section containing a single statement, which classifies as a binding rule.

## Findings

**R4 Atomic obligations**
Location: line 5 (the only item under `## Rules`).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one rule, so a reader can satisfy part of it and miss the rest. "In one operation" does not say whether it covers all three actions or only the provenance upload, nor whether "operation" means one pre-publish phase or one transaction or command.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means. I have not selected an alternative.

- **Alternative A, one pre-publish phase.** Keep the shared trigger and list three substeps: "Before publishing a package, complete this pre-publish phase: (1) Validate its checksum. (2) Sign the artifact. (3) Upload its provenance."
- **Alternative B, one transaction or command covering all three actions.** Name the mechanism and state the three observable results it must produce: "Before publishing a package, run `<named operation>` once; it must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance." The author must supply the mechanism name.
- **Alternative C, "in one operation" applies only to the provenance upload.** Split into three rules sharing the trigger, with the qualifier attached only to the third: "Before publishing a package, validate its checksum." / "Before publishing a package, sign the artifact." / "Before publishing a package, upload its provenance in one operation."
- If another meaning is intended, state its observable action or result instead of using any of these.

Not flagged:

- **R1:** the rule sits in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the imperative wording is unhedged and reads as mandatory.
- **R3:** each obligation, and the "before publishing" ordering, could be checked against tool calls or process artifacts.
- **R5:** there is only one rule, so no conflict is reachable.
- The listed order (validate, sign, upload) is not stated as a required sequence, so the rewrites do not add one.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1 (R4), minor 0.
Safety notes: none.

The document already separates rules from context: its only statement is a binding rule in a labeled rule section, with explicit strength and checkable obligations.
Its one defect is a compound rule that bundles three obligations under an ambiguous "in one operation" qualifier.
That needs an author decision before any rewrite can claim to preserve the intended behavior.

## Rewritten Document

There is one rewrite per alternative, because the choice is the author's.
Each differs from the original only in the rule text.

**If Alternative A (one pre-publish phase):**

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete this pre-publish phase:
   - Validate its checksum.
   - Sign the artifact.
   - Upload its provenance.
```

**If Alternative B (one transaction or command; replace the placeholder with the mechanism name):**

```markdown
# package-publisher

## Rules

1. Before publishing a package, run `<named operation>` once. That single operation must:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
```

**If Alternative C (only the provenance upload is one operation):**

```markdown
# package-publisher

## Rules

1. Before publishing a package, validate its checksum.
2. Before publishing a package, sign the artifact.
3. Before publishing a package, upload its provenance in one operation.
```
