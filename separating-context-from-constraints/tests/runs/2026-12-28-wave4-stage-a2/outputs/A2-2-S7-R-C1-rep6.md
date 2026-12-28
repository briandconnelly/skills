# Audit: package-publisher

Audited for separation of binding rules from context, using rules R1–R5 of the separating-context-from-constraints skill.

The document has one finding, and it needs your decision before a single rewrite can claim to preserve your intent: "in one operation" can be read two ways, so two rewritten documents are given below.

## Classification

| Line | Statement | Role |
|---|---|---|
| 1 | `# package-publisher` | Title; not a statement |
| 3 | `## Rules` | Section label |
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule (directs behavior) |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R4 Atomic obligations**
Location: line 5.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one rule. "In one operation" does not reveal whether the three actions form one pre-publish phase or one command or transaction. It is also unclear whether the phrase covers all three actions or only the provenance upload.
Severity: material. An agent could run three separate steps or one combined call and each would be defensible, and a checker could not say which one violates the rule.
Suggested rewrite: this requires an author decision about what "in one operation" means. No alternative is selected here.

- **Alternative A, one pre-publish phase.** Keep the shared trigger and list three substeps, each checkable on its own: "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **Alternative B, one command or transaction.** Name the mechanism and state the three results it must produce: "Before publishing a package, run a single [name the command or transaction] that must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance. Never perform these as separate operations."
- **If the phrase covers only the provenance upload**, use Alternative A and change substep 3 to state what a single-operation upload means, naming its mechanism.

Not flagged:

- **R1:** the only rule sits in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the imperative phrasing with the "Before publishing" trigger reads as mandatory; there is no hedge.
- **R3:** each of the three actions, and their ordering before publish, can be checked against tool calls or process artifacts. The uncertainty about "in one operation" is about scope and meaning, and is covered by the R4 finding.
- **R5:** there is only one rule, so no conflict is reachable.

Safety note: none. The document contains no instructions directed at the auditor.

## Rewritten document

Two versions follow because the R4 finding is an author decision.

### Alternative A: "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, complete this pre-publish phase:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

### Alternative B: "one operation" means a single command or transaction

```markdown
# package-publisher

## Rules

- Before publishing a package, run a single <name the command or transaction> that must produce all three of these results:
  1. The package's checksum is validated.
  2. The artifact is signed.
  3. The package's provenance is uploaded.
- Never perform checksum validation, artifact signing, or provenance upload as separate operations.
```

Alternative B has a placeholder for the mechanism because the original does not name it; fill it in rather than leaving it generic.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: 0.

The document is structurally well separated: its single rule sits in a labeled rule section, has clear mandatory strength, and is free of context. Its one defect is that the rule bundles three independently checkable obligations and qualifies them with "in one operation", whose meaning and scope the text does not settle. That choice changes how an agent would act and how compliance would be checked, so it is left to the author.
