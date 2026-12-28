# Audit: package-publisher

Audited for separation of binding rules from context, using rules R1–R5 of the separating-context-from-constraints skill.

The document has one defect: its single rule bundles three obligations, and "in one operation" can be read two ways. The rewrite therefore depends on a decision from you, and both versions are given below.

## Classification

| Line | Statement | Role |
|---|---|---|
| 1 | `# package-publisher` | Title; not a statement |
| 3 | `## Rules` | Section label |
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R4 Atomic obligations**

- Location: line 5, under `## Rules`.
- Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
- Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload). Each can be satisfied or violated on its own, so a partial failure cannot be pinned to a single rule. "In one operation" does not say whether the three actions form one pre-publish phase or one atomic command or transaction.
- Severity: material. Under one reading, three separate commands run before publishing comply; under the other, they violate the rule.
- Suggested rewrite: this needs an author decision about what "in one operation" means; I have not chosen between the alternatives.
  - Alternative A, one pre-publish phase: keep the shared trigger and list three separately checked actions (Rewrite A below).
  - Alternative B, one atomic command or transaction: name the mechanism and state the three results it must produce (Rewrite B below).
  - If you mean something else (for example, a single CI job), name that unit in place of "operation" and keep the three actions as separate items.

Not flagged:

- R1: the only rule sits in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- R2: the bare imperative reads as mandatory, with no hedge.
- R3: each of the three actions, and the "before publishing" trigger, can be checked against tool calls or process artifacts. The ambiguity of "in one operation" is covered by the R4 finding.
- R5: there is only one rule, so no conflict is reachable.
- The original does not say whether the three actions must happen in the listed order. Both rewrites use unordered bullets so they do not add an ordering requirement; if order matters, say so explicitly.

No safety note: the document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context cleanly: its one rule is in a labeled rules section, is unhedged, and is checkable. The single defect is that the rule compounds three obligations and joins them with an ambiguous "in one operation" qualifier. A definitive rewrite requires the author to say which meaning is intended.

## Rewritten Document

Both rewrites keep the mandatory strength and the "before publishing" trigger. They differ only in how they resolve "in one operation".

### Rewrite A: "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, you must complete all of the following as a single pre-publish phase:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
```

### Rewrite B: "one operation" means one atomic command or transaction

```markdown
# package-publisher

## Rules

- Before publishing a package, you must run <name the command or transaction> exactly once; do not perform its actions as separate invocations. That single operation must produce all three results:
  - The package's checksum is validated.
  - The artifact is signed.
  - The package's provenance is uploaded.
```

Rewrite B needs the placeholder replaced with the actual mechanism. The original does not name one, and I have not invented one.
