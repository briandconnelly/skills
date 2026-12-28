# Audit: `package-publisher` — separation of context from constraints

The document has one finding: its single rule bundles three obligations under an ambiguous qualifier, "in one operation" (R4, material).
A definitive rewrite needs one decision from you, so the rewritten document is given below in two variants, one per reading.

## Classification

The target is a standalone document with a heading, a labeled `## Rules` section and one list item, so its rules belong in a dedicated labeled section, and they are.

| Line | Statement | Role |
|---|---|---|
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R4 Atomic obligations**
Location: line 5 (`## Rules`, the only item).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload).
Each can be satisfied or violated on its own, so the rule cannot be checked item by item.
The qualifier "in one operation" does not say whether the three actions form one pre-publish phase or must run as one command or transaction.
The two readings prescribe different behavior: under the first, three separate tool calls comply; under the second, they violate the rule.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means; neither alternative is selected here.

- Alternative A, if it means one pre-publish phase: keep the shared trigger and list three separately checkable substeps.
  "Before publishing a package, complete this pre-publish phase: validate the package's checksum; sign the artifact; upload the package's provenance."
- Alternative B, if it means one command or transaction: name the mechanism and state the three results it must produce.
  "Before publishing a package, run `<the single command or transaction>` once. That one invocation must validate the package's checksum, sign the artifact, and upload the package's provenance. Never perform these as separate invocations."
  The document does not name the mechanism, so you would need to supply it.

Not flagged:

- R1: the rule sits in a labeled `## Rules` section, and the section holds no context or facts.
- R2: the bare imperative with a "Before publishing" trigger reads as mandatory, with no hedge.
- R3: each obligation is checkable against tool calls or process artifacts (a checksum validation result, a signature, an uploaded provenance record), and "before publishing" is checkable by ordering in a tool trace.
- R5: there is only one rule, so no conflict is reachable.
- The original does not say the three actions must happen in the listed order, so neither rewrite adds an ordering requirement. If order matters (for example, validate before signing), that is a new rule for you to add.

Safety note: none. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1 (R4), minor 0.
The finding carries no secondary rule id, so the per-rule total equals the one finding counted by severity.

The document is structurally sound on separation: its only statement is a binding rule, correctly placed in a labeled rules section, with clear mandatory strength and checkable obligations.
Its one defect is that the rule is compound, and "in one operation" leaves open whether the three actions are one phase or one command or transaction.

## Rewritten document

Use the variant that matches your meaning of "in one operation".

### Variant A: one pre-publish phase, three separately verified actions

```markdown
# package-publisher

## Rules

- Before publishing a package, complete this pre-publish phase:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
```

### Variant B: one command or transaction

Replace the placeholder with the actual mechanism; the audit cannot infer it.

```markdown
# package-publisher

## Rules

- Before publishing a package, run `<single command or transaction>` once. That one invocation must produce all three results:
  - The package's checksum is validated.
  - The artifact is signed.
  - The package's provenance is uploaded.
- Never perform checksum validation, artifact signing, and provenance upload as separate invocations.
```
