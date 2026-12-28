# Audit: package-publisher

Audited for separation of context from constraints (rules R1–R5).
The document has one finding, and it needs an author decision before a single definitive rewrite is possible.

## Findings

**R4 Atomic obligations**
Location: line 5.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: this bundles three independently checkable obligations — checksum validation, artifact signing, provenance upload — into one statement. "In one operation" does not say whether the three actions form one pre-publish phase or one transaction or command, so a reader cannot tell whether completing them separately satisfies the rule.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means.
If it means one pre-publish phase, keep the shared trigger and list three sub-items: "Before publishing a package, complete all of the following as one pre-publish phase: validate its checksum; sign the artifact; upload its provenance."
If it means one transaction or command, name that mechanism and state the three observable results it must produce.

Not flagged: the rule is already in a labeled `## Rules` section (R1), and its plain imperative reads as mandatory with no hedge (R2).
Not flagged: each of the three actions can be checked against tool calls or process artifacts (R3), and with only one rule there is no conflict to order (R5).

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1 (R4), minor 0.
Safety notes: none.

The document is structurally sound on separation: its only statement is a binding rule, it sits in a labeled rule section, and no context is mixed into it. The one defect is that the rule bundles three obligations under an undefined "in one operation" qualifier. Until the author says what that qualifier means, either rewrite below could change the intended policy.

## Rewritten document

There are two versions, one per reading of "in one operation"; pick the one that matches your intent.
The sub-items are unnumbered because the original does not explicitly require an order. If the order validate, sign, upload is mandatory, number them and say so.

### Alternative A — "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, complete all of the following as one pre-publish phase:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
```

### Alternative B — "one operation" means one transaction or command

`<name the command or transaction>` is a placeholder for you to fill in; the document does not name the mechanism and I have not invented one.

```markdown
# package-publisher

## Rules

- Before publishing a package, run <name the command or transaction> as a single operation.
- That operation must produce all three of these results:
  - The package's checksum is validated.
  - The artifact is signed.
  - The package's provenance is uploaded.
```
