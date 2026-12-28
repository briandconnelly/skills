# Audit: package-publisher

Audited for separation of binding rules from context, using rules R1–R5 of the separating-context-from-constraints skill.

One material finding. The single rule bundles three obligations and leaves "in one operation" undefined, so the rewrite depends on a decision only the author can make.

## Classification

| Line | Text | Role |
|---|---|---|
| 1 | `# package-publisher` | Title; not a statement |
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

The document has no load-bearing facts and no discretionary context.

## Findings

**R4 Atomic obligations**
Location: line 5 (`## Rules`, only item).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload). It also adds "in one operation" without saying whether that means one pre-publish phase or one atomic command or transaction, or whether it covers all three actions or only the provenance upload. An agent that does the three as separate calls cannot tell whether it complied, and neither can a reviewer.
Severity: material.
Suggested rewrite: this needs an author decision about what "in one operation" means. I have not chosen between the alternatives.

- Alternative A, one pre-publish phase: keep the shared trigger and list three substeps (rewritten document A below).
- Alternative B, one command or transaction: name the mechanism and state the three results it must produce (rewritten document B below).
- Alternative C, the phrase applies only to the provenance upload: state the three obligations separately and attach the single-operation requirement to the upload alone, saying what that upload must be a single operation of.

## Not flagged

- R1: the only rule sits in a dedicated, labeled `## Rules` section, and that section holds no context or facts.
- R2: the bare imperative reads as mandatory, with no hedge. The rewrites use "must" only to keep that strength explicit after splitting.
- R3: each of the three actions, and the "before publishing" ordering, can be checked against tool calls or artifacts. The unclear "in one operation" is covered by the R4 finding rather than counted separately.
- R5: there is only one rule, so no conflict is reachable.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its one rule is in a labeled section, mandatory in form, with nothing else mixed in. The defect is inside the rule, which packs three obligations and an undefined "in one operation" qualifier into one sentence. The author needs to settle that qualifier before any rewrite can claim to preserve the intended behavior.

## Rewritten document

Two versions follow, one for each of the main readings. Alternative C would take the three separate items from version A, without the "single pre-publish phase" wording, plus the author's definition of the upload operation.

### Version A: "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, you must complete all three of the following steps in a single pre-publish phase. Never publish if any step has not succeeded.
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

### Version B: "one operation" means one command or transaction

```markdown
# package-publisher

## Rules

- Before publishing a package, you must run <named command or transaction> exactly once. Never perform its steps as separate invocations.
- That operation must produce all three of these results before the package is published:
  1. The package's checksum is validated.
  2. The artifact is signed.
  3. The package's provenance is uploaded.
```

In version B, `<named command or transaction>` is a placeholder for the author to fill in; the original does not name the mechanism.

Both versions add wording the original lacks, and the author should confirm it:

- Version A's "Never publish if any step has not succeeded" spells out what "before publishing" implies.
- Version B's "exactly once" and "never as separate invocations" spell out the atomic reading.
