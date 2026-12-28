# Audit: `package-publisher` — separation of context from constraints

The document has one finding: its single rule bundles three obligations under an ambiguous "in one operation" qualifier (R4, material).
A definitive rewrite needs one decision from you about what "in one operation" means; until then, the neutral rewrite below separates the obligations without changing policy.

## Classification

| Line | Statement | Role |
| --- | --- | --- |
| 1 | `# package-publisher` | Title, not a statement |
| 3 | `## Rules` | Section label |
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R4 Atomic obligations**
Location: line 5 (the only item under `## Rules`).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations — checksum validation, artifact signing, and provenance upload — into one sentence.
"In one operation" does not reveal whether the three actions form one pre-publish phase, one atomic all-or-nothing transaction, or one command invocation.
It is also unclear whether the qualifier covers all three actions or only the provenance upload.
Severity: material. An agent could satisfy one or two of the actions and treat the rule as met, and a reviewer cannot tell whether three separate tool calls made before publishing comply.
Suggested rewrite: this requires an author decision about what "in one operation" means; I have not selected among the alternatives.

- **If it means one pre-publish phase** (three separately verified actions, all complete before publishing):
  "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **If it means one atomic transaction** (all three succeed or none take effect):
  name the transaction mechanism and state the three observable results it must produce, plus what happens on partial failure.
  For example: "Before publishing a package, run `<mechanism>`; it must validate the checksum, sign the artifact, and upload the provenance, and if any of the three fails, none may take effect and the package must not be published."
- **If it means one command or tool invocation**:
  name that command and state the three results it must produce.
  For example: "Before publishing a package, run `<command>` once; that single invocation must validate the checksum, sign the artifact, and upload the provenance."
- **If "in one operation" qualifies only the provenance upload**:
  state the three actions separately and attach the qualifier to the upload alone, saying what a single upload operation is.

## Checked and not flagged

- **R1:** the rule sits in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the imperative form with a "Before publishing a package" trigger reads as mandatory; there is no hedge.
- **R3:** each of the three actions is checkable against tool calls or process artifacts (a validation result, a signature, an uploaded provenance record).
  The uncertainty in "in one operation" is about which checkable event is meant, not whether one exists, so it is handled under R4.
- **R5:** there is only one rule, so no conflict is reachable.
- **Safety note:** none. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: 0.

The document is already well separated structurally: its only statement is a binding rule, placed in a labeled rules section, with mandatory strength and no context mixed in.
Its one defect is that the rule is compound, stating three independently checkable obligations as one sentence under a qualifier whose meaning the document does not determine.
Splitting the obligations is mechanical; resolving "in one operation" is an author decision.

## Rewritten document

### Neutral rewrite (no author decision applied)

This version keeps "in one operation" verbatim and applies it to all three actions as the original sentence most naturally reads, so it neither strengthens nor weakens the policy.
It makes the three obligations individually checkable, but the meaning of "in one operation" remains open.
The items are bulleted rather than numbered because the original does not explicitly require an order among them.

```markdown
# package-publisher

## Rules

- Before publishing a package, complete all of the following in one operation:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
```

### Illustrative rewrite if "one operation" means one pre-publish phase

This version rests on a supplied assumption, not a meaning inferred by the audit.
Use it only if the three actions may be separate steps that must all finish before publishing.

```markdown
# package-publisher

## Rules

- Before publishing a package, complete this pre-publish phase:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
- Never publish a package until all three pre-publish actions have completed.
```

If you intend one atomic transaction or one command instead, the rewrite must name that mechanism, which the document does not supply; the R4 finding gives the templates.
