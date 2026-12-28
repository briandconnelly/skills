# Audit: package-publisher — separation of context from constraints

One material finding (R4). The rewrite depends on a decision only you can make: what "in one operation" means. Both versions of the rewritten document are given below; I have not chosen between them.

## Findings

**R4 Atomic obligations**
Location: line 5, the only item under `## Rules`.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the item bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload). "In one operation" does not say whether the three form one pre-publish phase or one atomic command or transaction. An agent could run three separate steps or one combined step and claim compliance either way, and a partial failure (say, signed but provenance not uploaded) has no defined outcome.
Severity: material.
Suggested rewrite: author decision on the meaning of "in one operation".

- **Alternative A — one pre-publish phase.** Keep the shared trigger and list three substeps (see Rewritten document, Alternative A).
- **Alternative B — one atomic command or transaction.** Name the mechanism and state the three results it must produce (see Rewritten document, Alternative B).

Not flagged:

- R1: the rule sits in a dedicated, labeled `## Rules` section, and that section holds no context or facts.
- R2: the bare imperative reads as mandatory, with no hedge.
- R3: each obligation can be checked against tool calls or process artifacts.
- R5: there is only one rule, so no conflict is reachable.

No safety note: the document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its single rule is in a labeled rules section, is clearly mandatory, and is checkable. The one defect is that the rule compounds three obligations under an undefined "in one operation" qualifier. Until you say what that means, no single rewrite can claim to preserve the intended behavior.

## Rewritten document

### Alternative A — "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, complete all three steps of this pre-publish phase:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

### Alternative B — "one operation" means one atomic command or transaction

```markdown
# package-publisher

## Rules

- Before publishing a package, run <NAME THE COMMAND OR TRANSACTION> exactly once. That single operation must produce all three of these results:
  1. The package's checksum is validated.
  2. The artifact is signed.
  3. The package's provenance is uploaded.
```

The placeholder in Alternative B is yours to fill in; the original does not name the mechanism, and I have not invented one. If Alternative B is what you mean, also decide whether a partial result (for example, signed but provenance not uploaded) must block publishing. The original does not say, so neither version adds that rule.
