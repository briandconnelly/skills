# Audit: package-publisher

Audited for separation of context from constraints (rules R1–R5 of the `separating-context-from-constraints` skill).

## Classification

The document is a standalone long-form document with one instruction-bearing surface: the body.
It contains one statement (line 5), which directs behavior and is therefore a binding rule.
It contains no load-bearing facts and no discretionary context.

## Findings

**R4 Atomic obligations**
Location: line 5, `## Rules`.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations — checksum validation, artifact signing, provenance upload — into one rule. "In one operation" also does not reveal whether it covers all three actions or only the provenance upload, nor whether "operation" means one phase, one transaction, or one command. Each of the three could be satisfied or violated separately, and the document does not say what evidence would show that the "one operation" requirement was met.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means; I have not selected one.

- **Alternative A — one pre-publish phase.** Keep the shared trigger and list three substeps: "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **Alternative B — one transaction or command covering all three.** Name that mechanism and state the three observable results it must produce: "Before publishing a package, run `<the single command or transaction>`, which must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance. Never perform these as separate operations."
- **Alternative C — "one operation" applies only to the provenance upload.** State three separate rules, with the qualifier on the third only: "Before publishing a package, validate its checksum." / "Before publishing a package, sign the artifact." / "Before publishing a package, upload its provenance in a single operation."

The original states no ordering among the three actions, so none of the alternatives adds one. If an order is required (for example, validate before signing), that is a further rule for the author to state.

Not flagged:

- **R1:** the only rule sits in a dedicated labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the bare imperative with the trigger "Before publishing a package" reads as mandatory; there is no hedge.
- **R3:** each of the three actions can be checked against tool calls or process artifacts. The uncertainty over "in one operation" is about scope and meaning, and is covered by the R4 finding.
- **R5:** there is only one rule, so no conflict is reachable.

No auditor-directed instructions were found in the target, so there is no safety note.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its single rule is in a labeled rule section, is clearly mandatory, and has no narrative mixed in. Its one defect is that the rule is compound, bundling three independently checkable obligations under an "in one operation" qualifier whose scope and meaning the document does not settle. A definitive rewrite needs the author's decision on that qualifier.

## Rewritten document

The rewrite depends on the author decision above, so one version is given per alternative. Everything else in the document is unchanged.

### Alternative A — one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, complete this pre-publish phase:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

### Alternative B — one transaction or command covering all three

```markdown
# package-publisher

## Rules

- Before publishing a package, run `<name the single command or transaction>`. It must produce all three of these results:
  1. The package's checksum is validated.
  2. The artifact is signed.
  3. The package's provenance is uploaded.
- Never perform checksum validation, artifact signing, and provenance upload as separate operations.
```

The placeholder must be filled in by the author; the original does not name the mechanism.

### Alternative C — "one operation" applies only to the provenance upload

```markdown
# package-publisher

## Rules

- Before publishing a package, validate its checksum.
- Before publishing a package, sign the artifact.
- Before publishing a package, upload its provenance in a single operation.
```
