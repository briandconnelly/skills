# Audit: package-publisher — separation of context from constraints

One material finding (R4). The rewrite depends on an author decision about what "in one operation" means, so the rewritten document is given in two labeled versions and I have not picked between them.

## Classification

The target is a standalone long-form document: a title and a `## Rules` section holding one statement.

| Line | Statement | Role |
|---|---|---|
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule (directs behavior) |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R4 Atomic obligations**
Location: line 5 (`## Rules`, only item).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload). Each can be done or skipped independently of the others, so the rule can be two-thirds followed with nothing that marks the missed part. "In one operation" does not say whether the three form one pre-publish phase or one transaction or command, so the rule cannot be split without choosing a meaning for it.
Severity: material.
Suggested rewrite: this requires an author decision about what "in one operation" means.

- If it means one pre-publish phase, keep the shared trigger and list the three obligations separately: "Before publishing a package, complete all of the following: validate the package's checksum; sign the artifact; upload the package's provenance."
- If it means one transaction or command, name that mechanism and state the three observable results it must produce. The document does not name the mechanism, so I have not supplied one.
- If it means something else (for example, all-or-nothing behavior where a failure in one blocks or rolls back the others), state that behavior as its own rule.

The original gives no order among the three actions, so the rewrites below use unordered sub-items. If an order is required, number them and say so.

## Not flagged

- **R1:** the only rule sits in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the bare imperative reads as mandatory; there is no hedge.
- **R3:** each obligation can be checked against tool calls or process artifacts (a checksum validation, a signature, an uploaded provenance record), and so can the "before publishing" ordering. The vagueness of "in one operation" is covered by the R4 finding.
- **R5:** with a single rule, no conflict is reachable.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1 (R4), minor 0.

The document already separates rules from context: its one rule is in a labeled rules section, is mandatory in strength, and is checkable. The single defect is that the rule compounds three obligations under an undefined "in one operation" qualifier. The author must decide what that qualifier means before either rewrite can claim to preserve the intended behavior.

## Rewritten document

### Version A — "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, complete all of the following:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
```

### Version B — "one operation" means one transaction or command

The author must replace the bracketed placeholder with the actual mechanism.

```markdown
# package-publisher

## Rules

- Before publishing a package, run [named command or transaction] once. That single operation must produce all of the following:
  - A validated checksum for the package.
  - A signed artifact.
  - An uploaded provenance record for the package.
```
