# Audit: package-publisher

**Result:** one material finding (R4), and it needs an author decision before the rewrite can be final.

The target is a standalone document with one instruction-bearing surface: the body, which holds a single statement inside a labeled `## Rules` section.
That statement directs behavior, so it is a binding rule and is correctly placed.

## Findings

**R4 Atomic obligations**
Location: line 5, the only item under `## Rules`.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one sentence.
"In one operation" does not say whether the three actions form one pre-publish phase or one command or transaction.
It also does not say whether the phrase covers all three actions or only the provenance upload.
Each reading prescribes different behavior and different evidence: three separate steps would satisfy one reading and violate another.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means; no alternative is selected here.

- **Alternative A — one pre-publish phase of three separately checked actions.**
  "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **Alternative B — one command or transaction covering all three.**
  Name that mechanism and state the three results it must produce, for example: "Before publishing a package, run `<single command or transaction>`; it must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance. Never perform these as separate operations."
  The author must also state whether a failure of any one part must abort the whole operation; the original does not say.
- **Alternative C — the phrase applies only to the provenance upload.**
  Three separate rules: "Before publishing a package, validate its checksum." / "Before publishing a package, sign the artifact." / "Before publishing a package, upload its provenance in a single operation."

Not flagged:

- **R1:** the rule sits in a dedicated labeled section, and that section contains no context or facts.
- **R2:** the bare imperative reads as mandatory, with no hedge.
- **R3:** each action, and the "before publishing" ordering, can be checked against tool calls or process artifacts.
- **R5:** there is only one rule, so no conflict is reachable.

No safety note: the document contains no auditor-directed instructions.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its only statement is a binding rule in a labeled rule section, with explicit strength and checkable actions.
The single defect is that the rule compounds three obligations under a coupling phrase, "in one operation", whose meaning and scope are undetermined.
A definitive rewrite needs the author's choice among the alternatives above.

## Rewritten Document

This rewrite assumes Alternative A (one pre-publish phase containing three separately checked actions).
That is a supplied assumption, not a meaning inferred by the audit.
If Alternative B or C is intended, replace the rule with the corresponding text from the finding.

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete this pre-publish phase:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
```
