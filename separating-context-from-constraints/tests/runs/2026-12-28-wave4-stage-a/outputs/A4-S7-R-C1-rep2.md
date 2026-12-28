# Audit: `package-publisher` — separation of context from constraints

## Classification

The target is a standalone document with a title and a labeled `## Rules` section holding a single statement.

| Line | Statement | Role |
|---|---|---|
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule (directs behavior) |

There are no load-bearing facts and no discretionary context in the document.

## Findings

One finding.

**R4 Atomic obligations**
Location: line 5 (the only item under `## Rules`).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) behind one trigger. "In one operation" does not say whether the three form one pre-publish phase, one atomic transaction or command, or whether the phrase attaches only to the provenance upload. A reader cannot tell whether doing two of the three, or doing all three as separate calls, violates the rule.
Severity: material. The reading chosen changes what counts as compliant behavior, and a partial completion cannot be checked against the rule as written.
Suggested rewrite: this needs an author decision about what "in one operation" means. I have not selected one.

- **Alternative A — one pre-publish phase (three separate steps, all required):**
  "Before publishing a package, complete all of the following: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **Alternative B — one atomic transaction or command:**
  Name the mechanism and state the three results it must produce: "Before publishing a package, run `<single command or transaction — author to name>`, which must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance. Never perform these as separate invocations."
- **Alternative C — "in one operation" applies only to the provenance upload:**
  "Before publishing a package: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance in a single upload operation."

Not flagged:

- **R1:** the rule sits in a dedicated, labeled `## Rules` section, and the section contains no context or facts.
- **R2:** the imperative wording inside a rules section, with no hedge, reads as mandatory.
- **R3:** each obligation can be checked against tool calls or process artifacts (a validation call, a signature, an uploaded provenance record). The unclear scope of "in one operation" is covered by the R4 finding.
- **R5:** there is only one rule, so no conflict is reachable.

Safety note: none. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its single rule is in a labeled section, has clear mandatory strength, and is free of narrative. The one defect is that the rule is compound. It packs three independently checkable obligations into one sentence and joins them with "in one operation", which could mean a phase, an atomic transaction, or a qualifier on the last step only. The author has to settle that before any rewrite can claim to preserve the intended behavior.

## Rewritten document

The rewrite depends on the author decision above, so there is one version per alternative. Everything else is unchanged.

**Version A — one pre-publish phase**

```markdown
# package-publisher

## Rules

- Before publishing a package, complete all of the following:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

**Version B — one atomic transaction or command** (the author must fill in the mechanism)

```markdown
# package-publisher

## Rules

- Before publishing a package, run `<single command or transaction>`, which must:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
- Never perform checksum validation, signing, and provenance upload as separate invocations.
```

**Version C — "in one operation" applies only to the provenance upload**

```markdown
# package-publisher

## Rules

- Before publishing a package, complete all of the following:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance in a single upload operation.
```
