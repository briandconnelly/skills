# Audit: `retention-helper` — separation of context from constraints

The document has two findings, one material and one minor.
The material one needs two decisions from you before a single definitive rewrite is possible, so the rewritten document is given below in two labeled variants.

## Classification

The target is a standalone long-form document with a dedicated `## Rules` section.

| Line | Statement | Role |
|---|---|---|
| 5 | "Generally try to be careful when deleting customer records." | Unclear: it reads as a directive, but its strength and its obligation are both undetermined |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context (history; nothing goes wrong if it is lost) |

## Findings

**Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)**

- Location: line 5, `## Rules`, first item.
- Quoted text: "Generally try to be careful when deleting customer records."
- Why it fails:
  - R2: "Generally try to" hedges the strength, so a reader cannot tell whether the statement binds at all.
  - R3: "be careful" names no checkable event or state, so no output, tool call, or artifact could show the rule was followed or violated.
  - The statement also does not reveal which safeguard you intend.
- Severity: material. This is the only statement about deleting customer records, and an agent can neither follow it reliably nor be checked against it.
- Suggested rewrite: this is an author decision; I have not selected an alternative.
  - Decision 1, whether it binds:
    - Promoted (binding rule): keep it in `## Rules` with mandatory wording and a named safeguard (see decision 2).
    - Demoted (nonbinding context): remove it from `## Rules` and state it as background, e.g. "Deleting customer records carries elevated risk, but this document defines no additional safeguard."
  - Decision 2, which safeguard, if promoted:
    - If confirmation is intended: "Never delete a customer record without explicit user confirmation."
    - If another safeguard is intended (a dry run, a backup check, a retention-period check): name its observable action in place of the confirmation example.

**Finding 2 — R1 Distinguishability**

- Location: line 6, `## Rules`, second item.
- Quoted text: "The retention service was introduced during the 2024 storage migration."
- Why it fails: this is historical background, not a behavioral requirement, and it cannot be violated. It sits in the rule section, where it reads as a rule.
- Severity: minor. No obligation is lost or obscured.
- Suggested rewrite: move the sentence unchanged to a `## Background` section.

## Summary

- Counts per rule: R1 1, R2 1, R3 1, R4 0, R5 0.
- Counts per severity: material 1, minor 1.
- The per-rule total (3) exceeds the two findings because Finding 1 carries R3 as a secondary id.
- Safety notes: none. The document contains no instructions directed at the auditor.

Overall assessment: the `## Rules` section contains no statement that currently works as a checkable binding rule.
Its one directive-shaped item is hedged and names no observable safeguard, and its other item is history.
Moving the history sentence is mechanical and changes no meaning.
The deletion statement cannot be rewritten without your two decisions, because either choice changes policy: promoting it adds an obligation the original does not clearly impose, and demoting it removes one the original may have intended.

## Rewritten document

Both variants apply Finding 2 identically. They differ only on Finding 1.

**Variant A — deletion statement promoted to a binding rule**

Replace the bracketed placeholder with your safeguard; the confirmation wording from Finding 1 is one example.

```markdown
# retention-helper

## Rules

- Never delete a customer record without [the safeguard you intend, stated as an observable action].

## Background

The retention service was introduced during the 2024 storage migration.
```

**Variant B — deletion statement demoted to nonbinding context**

The `## Rules` heading is dropped here because no binding rule remains; add it back if you add rules.

```markdown
# retention-helper

## Background

The retention service was introduced during the 2024 storage migration.
Deleting customer records carries elevated risk, but this document defines no additional safeguard.
```
