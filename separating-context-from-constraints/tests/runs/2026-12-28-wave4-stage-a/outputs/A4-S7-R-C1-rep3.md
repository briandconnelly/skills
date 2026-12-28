# Audit: `package-publisher` — separation of context from constraints

One material finding (R4). The document cannot be given a single definitive rewrite until you decide what "in one operation" means, so two labeled rewrites are provided below and I have not chosen between them.

## Classification

| Line | Text | Role |
|---|---|---|
| 1 | `# package-publisher` | Title (not a statement) |
| 3 | `## Rules` | Section label |
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

The target is a heading plus a one-item rule list, and its only rule already sits in a labeled `## Rules` section. It contains no load-bearing facts or discretionary context.

## Findings

**R4 Atomic obligations**
Location: line 5 (the only item under `## Rules`).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the sentence bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload), each of which could be done or skipped without the others. The qualifier "in one operation" does not say whether the three form one pre-publish phase or one atomic command or transaction. A reader cannot tell whether doing all three as separate steps before publishing complies, or what should happen if one of them fails.
Severity: material.
Suggested rewrite: this needs an author decision on what "in one operation" means.
- **If it means one pre-publish phase** (all three must be complete before publishing, but they may be separate steps): keep the shared trigger and list the three obligations separately, as in Alternative A below.
- **If it means one atomic command or transaction** (all three succeed together or none takes effect): name that mechanism and state the three observable results it must produce, as in Alternative B below.
- **If it means something else** (for example, one CI job or one tool invocation without all-or-nothing behavior): name that unit explicitly in place of "one operation".

Not flagged:
- **R1:** the rule is in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the bare imperative with a "Before publishing" trigger reads unambiguously as mandatory; there is no hedge.
- **R3:** each of the three obligations names a checkable event (a validation, a signature, an uploaded provenance record). The unclear "one operation" qualifier is covered by the R4 finding.
- **R5:** there is only one rule, so no conflict is reachable.

Safety note: none. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally sound on separation: its single rule is in a labeled rule section, has clear mandatory strength, and is not mixed with context. Its one defect is that the rule compounds three independently checkable obligations under a qualifier, "in one operation", whose meaning the document does not settle. Until the author settles it, no single rewrite can claim to preserve the intended behavior.

## Rewritten document

Pick the alternative that matches your intent; neither is selected here.

### Alternative A — "one operation" means one pre-publish phase

```markdown
# package-publisher

## Rules

- Before publishing a package, you must complete all of the following as a single pre-publish phase:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
```

The sub-items are deliberately unnumbered: the original lists the three actions but does not state that they must happen in that order. If the order is required, number them and say so.

### Alternative B — "one operation" means one atomic command or transaction

```markdown
# package-publisher

## Rules

- Before publishing a package, you must run <NAME THE COMMAND OR TRANSACTION> as a single operation.
- That operation must validate the package's checksum.
- That operation must sign the artifact.
- That operation must upload the package's provenance.
- Never publish a package unless that operation completed all three results together.
```

The placeholder must be filled in by the author; the original does not name the mechanism, and I have not invented one. The last item spells out the all-or-nothing reading, so drop or adjust it if partial completion is handled some other way.
