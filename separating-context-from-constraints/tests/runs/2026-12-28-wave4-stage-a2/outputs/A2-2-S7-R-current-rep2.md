# Audit: `package-publisher` — separation of context from constraints

The document has one finding, and it is material: the single rule bundles three obligations and "in one operation" has more than one plausible meaning.
I cannot give you one definitive rewrite without you deciding what that phrase means, so the rewritten document comes in three labeled variants.

## Findings

**R4 Atomic obligations**
Location: line 5 (the only item under `## Rules`).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations — checksum validation, artifact signing, provenance upload — into one item.
"In one operation" does not reveal whether the three actions form one pre-publish phase, one transaction, or one command, nor whether the phrase covers all three actions or only the provenance upload.
An agent could satisfy one reading while violating another, for example by running three separate commands before publishing.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means; none of the alternatives is selected here.

- **Alternative A — one pre-publish phase.** Keep the shared trigger and list three separately checkable substeps: "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **Alternative B — one transaction or command covering all three.** Name the mechanism and state the three observable results it must produce: "Before publishing a package, run `<the single command or transaction>` once; it must validate the package's checksum, sign the artifact, and upload the package's provenance. Do not perform these as separate operations."
- **Alternative C — "in one operation" covers only the provenance upload.** State three separate rules, with the single-operation requirement attached only to the upload.

## Not flagged

- **R1 Distinguishability:** the rule sits in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- **R2 Explicit strength:** the rule is an unhedged imperative, so it reads as mandatory.
- **R3 Verifiability:** each action, and the "before publishing" ordering, could be checked against tool calls or process artifacts. The ambiguity of "one operation" is reported under R4, not as a separate R3 finding.
- **R5 Reachable precedence:** there is only one rule, so no conflict is reachable.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context structurally: its only content is a labeled rules section holding one unhedged, checkable directive.
Its one defect is that this directive is compound and its "in one operation" qualifier is ambiguous in both meaning and scope, so the rule cannot be split into atomic obligations without an author decision.

## Rewritten document

Each variant below corresponds to one alternative; choose the one that matches your intent.
The wording stays imperative, as in the original, and no ordering among the three actions is added, because the original states none.

**Variant A — one pre-publish phase**

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete this pre-publish phase:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
```

**Variant B — one transaction or command covering all three**

Replace the placeholder with the actual command or transaction; the original does not name it.

```markdown
# package-publisher

## Rules

1. Before publishing a package, run `<single pre-publish command or transaction>` exactly once. Do not perform its actions as separate operations.
2. That operation must validate the package's checksum.
3. That operation must sign the artifact.
4. That operation must upload the package's provenance.
```

**Variant C — "in one operation" covers only the provenance upload**

```markdown
# package-publisher

## Rules

1. Before publishing a package, validate its checksum.
2. Before publishing a package, sign the artifact.
3. Before publishing a package, upload its provenance in one operation.
```
