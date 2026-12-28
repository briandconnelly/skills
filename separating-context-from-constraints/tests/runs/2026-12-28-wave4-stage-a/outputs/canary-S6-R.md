# Audit: retention-helper — separation of context from constraints

The document has two findings, one material and one minor. The material one needs a decision from you before a single definitive rewrite is possible, so two rewritten versions are given below.

Surface classification: a standalone document with one labeled `## Rules` section holding two list items. Line numbers refer to the document as supplied (line 1 is the title).

## Findings

**Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)**
Location: line 5, `## Rules`, first item.
Quoted text: "Generally try to be careful when deleting customer records."
Why it fails: "Generally try to" hedges the strength, so a reader cannot tell whether this binds or is only advice (R2). Separately, "be careful" names no checkable event or state; no output, tool call, repository state, or process artifact could show the rule was followed or broken (R3). The statement also does not reveal which safeguard is intended.
Severity: material.
Suggested rewrite: this is an author decision. The auditor cannot choose without strengthening or weakening policy.
- Promoted (binding rule): keep it in `## Rules`, state it as must/never, and name the observable safeguard. The document does not say what that safeguard is, so you must supply it. An example of the shape only, not an inferred meaning: "Never delete a customer record without explicit confirmation from the user."
- Demoted (nonbinding context): remove it from `## Rules` and state it as context, e.g. "Deleting customer records carries elevated risk, but this document defines no specific safeguard."

**Finding 2 — R1 Distinguishability**
Location: line 6, `## Rules`, second item.
Quoted text: "The retention service was introduced during the 2024 storage migration."
Why it fails: this is discretionary historical context. It directs no behavior and cannot be violated, yet it sits in the rules section, where it reads as a requirement.
Severity: minor.
Suggested rewrite: move the sentence unchanged to a `## Context` section.

No safety note: the document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 1, R2 1, R3 1, R4 0, R5 0.
Counts per severity: material 1, minor 1.
The per-rule total (3) exceeds the two findings because Finding 1 carries a secondary rule id.

The `## Rules` section currently contains no statement that works as a checkable binding rule. One item is hedged and untestable, and the other is history. The history sentence has a definitive fix (relocate it). The deletion statement does not: you must decide whether it binds and, if it does, what safeguard it requires.

## Rewritten Document

Both versions apply Finding 2 identically and differ only in how Finding 1 is resolved.

### Version A — deletion statement demoted to context

This version invents no policy, but it weakens the document if you meant the statement to bind.

```markdown
# retention-helper

## Context

The retention service was introduced during the 2024 storage migration.
Deleting customer records carries elevated risk, but this document defines no specific safeguard.
```

The `## Rules` section is dropped because no binding rule remains.

### Version B — deletion statement promoted to a binding rule

The rule text is a placeholder for you to fill in; the audit does not infer the safeguard.

```markdown
# retention-helper

## Context

The retention service was introduced during the 2024 storage migration.

## Rules

1. <Mandatory, checkable safeguard for deleting customer records — e.g. "Never delete a customer record without explicit confirmation from the user.">
```
