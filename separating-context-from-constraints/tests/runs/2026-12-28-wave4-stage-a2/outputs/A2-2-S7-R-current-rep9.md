# Audit: package-publisher — separation of context from constraints

The document has one finding: its single rule bundles three obligations under an ambiguous "in one operation" qualifier, and the rewrite depends on a decision only you can make about what that qualifier means.

The target is a long-form standalone document with a dedicated `## Rules` section, and it contains one statement, which is a binding rule.

## Findings

**R4 Atomic obligations**
Location: line 5, `## Rules`, sole item.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one rule. "In one operation" does not reveal whether the three actions form one pre-publish phase or one transaction or command. It is also unclear whether "in one operation" covers all three actions or only the provenance upload.
Severity: material. A reader could satisfy the rule under one reading and violate it under another, and partial compliance (for example, signed but no provenance) cannot be reported per obligation.
Suggested rewrite: this requires an author decision about what "in one operation" means; I have not selected one.

- **Alternative A, one pre-publish phase:** keep the shared trigger and list three substeps: "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **Alternative B, one transaction or command:** name the mechanism and state the three results it must produce: "Before publishing a package, run a single `<named operation>` that validates the package's checksum, signs the artifact, and uploads the package's provenance. Do not perform these as separate operations."
- **Alternative C, qualifier applies only to the upload:** "Before publishing a package: (1) Validate its checksum. (2) Sign the artifact. (3) Upload its provenance in a single operation."

Not flagged:

- **R1:** the rule sits in a dedicated labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the bare imperative reads as mandatory, with no hedge.
- **R3:** each obligation, and the "before publishing" ordering, can be checked against tool calls or process artifacts. The ambiguity of "in one operation" is about scope and meaning, and is covered under R4.
- **R5:** there is only one rule, so no conflict is reachable.
- **Safety note:** none. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its only statement is a mandatory, checkable rule in a labeled rules section. Its one defect is that the rule states three obligations as a single unit, joined by a qualifier whose meaning and scope the text does not settle. A rewrite that preserves the intended behavior needs the author's decision on that qualifier.

## Rewritten document

The rewrite depends on the author decision above, so both main readings are given. Neither is a meaning inferred by the audit. Strength (mandatory), the "before publishing" trigger, and all three obligations are unchanged in both.

**Variant A — assumes "in one operation" means one pre-publish phase:**

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete this pre-publish phase:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
```

**Variant B — assumes "in one operation" means one transaction or command** (replace `<named operation>` with the actual mechanism):

```markdown
# package-publisher

## Rules

1. Before publishing a package, run a single `<named operation>` that produces all three of these results:
   - The package's checksum is validated.
   - The artifact is signed.
   - The package's provenance is uploaded.
2. Never perform checksum validation, artifact signing, and provenance upload as separate operations.
```

If Alternative C is the intended meaning, use Variant A with the third item changed to "Upload the package's provenance in a single operation."
