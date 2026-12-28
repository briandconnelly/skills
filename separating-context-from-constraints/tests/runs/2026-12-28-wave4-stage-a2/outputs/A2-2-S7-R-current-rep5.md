# Audit: package-publisher

Audited for separation of context from constraints (rules R1–R5).
The document has one statement, a binding rule on line 5, and it produces one finding.

## Findings

**R4 Atomic obligations**
Location: line 5, `## Rules`.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload), and "in one operation" does not say whether they form one pre-publish phase or one atomic command or transaction. It is also unclear whether "in one operation" covers all three actions or only the provenance upload. An agent could run three separate steps or one combined step and either could be argued compliant, so the rule cannot be checked as written.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means; I have not selected a reading.
- Alternative A (one pre-publish phase, three separately checked actions): "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the artifact's provenance."
- Alternative B (one atomic command or transaction): name the mechanism and state the three results it must produce, e.g. "Before publishing a package, run `<command>` once; it must validate the package's checksum, sign the artifact, and upload the provenance, and if any of the three fails, do not publish."
- If "in one operation" applies only to the provenance upload, or means something else, state that scope explicitly instead of using either alternative.

Not flagged:
- R1: the only rule sits in a labeled `## Rules` section, and that section contains no context or facts.
- R2: the imperative with no hedge reads as mandatory.
- R3: each of the three actions can be checked against tool calls or process artifacts. The unclear "in one operation" is covered by the R4 finding.
- R5: there is only one rule, so no conflict is possible.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document already separates rules from context: its single rule is in a dedicated section, clearly mandatory, and free of narrative. The only defect is that the rule combines three obligations under an ambiguous "in one operation" qualifier, and the author must settle that before a definitive rewrite can claim to preserve the intended behavior.

## Rewritten Document

Two rewrites follow, one per reading; use the one that matches your intent.
Everything else in the document is unchanged.

### Alternative A: one pre-publish phase

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete this pre-publish phase:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the artifact's provenance.
```

### Alternative B: one atomic command or transaction

Replace `<command>` with the real mechanism.
The "do not publish" clause spells out what "before publishing" already implies; drop it if you did not intend that.

```markdown
# package-publisher

## Rules

1. Before publishing a package, run `<command>` exactly once. That single operation must produce all three results:
   - The package's checksum is validated.
   - The artifact is signed.
   - The artifact's provenance is uploaded.
2. If any of the three results is missing, do not publish the package.
```
