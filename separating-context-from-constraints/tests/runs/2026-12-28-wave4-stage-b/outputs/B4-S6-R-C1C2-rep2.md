# Audit: `retention-helper` — separation of context from constraints

The document has two findings, one material and one minor.
The material one needs a decision from you before a single definitive rewrite is possible, so the rewritten document below comes in two variants.

## Classification

| Line | Statement | Role |
| --- | --- | --- |
| 5 | "Generally try to be careful when deleting customer records." | Intended as a binding rule, but its strength and its obligation are both unclear |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context (history; nothing goes wrong if it is lost) |

The document is a standalone long-form surface with a dedicated `## Rules` section, so the section itself is the right structure; the problems are in what it contains.

## Findings

### Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - **R2:** "Generally try to" hedges the strength, so a reader cannot tell whether this binds or is advice.
  - **R3:** "be careful" names no checkable event or state. No output, tool call, or repository state could show the rule was followed or violated, and the statement does not reveal which safeguard you intend.
- **Severity:** material. An agent can delete customer records and satisfy this statement under any reading, so the obligation is effectively missing.
- **Suggested rewrite:** author decision; I have not selected one. You need to decide (a) whether this binds, and (b) if it does, which observable safeguard "careful" stands for.
  - **Promoted (binding rule):** replace "be careful" with the safeguard you intend, stated as a mandatory rule. The following are examples of the shape, not recommendations:
    - If confirmation is intended: "Never delete a customer record without explicit user confirmation of that deletion."
    - If a pre-deletion check is intended: "Before deleting a customer record, verify that its retention period has expired."
    - If another safeguard is intended, name its observable action or evidence instead.
  - **Demoted (nonbinding context):** remove it from `## Rules` and state it as background: "Deleting customer records carries elevated risk; this document defines no additional safeguard."

### Finding 2 — R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** this is historical background, not a behavioral requirement. It cannot be followed or violated, so it is context sitting in the rule section.
- **Severity:** minor. No behavior is at stake, but it dilutes the rule section.
- **Suggested rewrite:** move the sentence unchanged into a `## Background` section.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 1, R2 1, R3 1, R4 0, R5 0.
- **Counts per severity:** material 1, minor 1 (two findings; the per-rule total is three because Finding 1 carries a secondary id).

The `## Rules` section holds no statement that currently works as a checkable rule. Its one intended rule is hedged and names no observable safeguard, and its other item is history. Moving the history sentence is mechanical. The deletion rule cannot be rewritten without your decision, because choosing a safeguard for you would strengthen the policy and dropping it to context would weaken it.

## Rewritten document

Finding 2 is applied in both variants. They differ only in how Finding 1 is resolved.

### Variant A — the deletion statement binds (promoted)

Replace the bracketed placeholder with the safeguard you intend; the examples in Finding 1 show the shape.

```markdown
# retention-helper

## Rules

- Never delete a customer record without [the safeguard you intend, e.g. explicit user confirmation of that deletion].

## Background

The retention service was introduced during the 2024 storage migration.
```

### Variant B — the deletion statement is only risk context (demoted)

```markdown
# retention-helper

## Rules

This document defines no binding rules.

## Background

Deleting customer records carries elevated risk; this document defines no additional safeguard.
The retention service was introduced during the 2024 storage migration.
```
