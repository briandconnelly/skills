# Audit: `retention-helper` — separation of context from constraints

The document has two findings: one material (a hedged, uncheckable rule) and one minor (history sitting in the rules section).
The material one needs your decision before a single definitive rewrite is possible, so the rewritten document comes in two variants.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Generally try to be careful when deleting customer records." | Directs behavior, so it is a binding-rule candidate, but its strength and its obligation are both unclear |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context: it informs, and losing it would not make output wrong |

## Findings

### Finding 1: R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - **R2:** "Generally try to" hedges the strength. A reader cannot tell whether this is mandatory, a default with exceptions, or only advice.
  - **R3:** "be careful" names no checkable event or state. No output, tool call, repository state, or process artifact could show whether the rule was followed, and the statement does not reveal which safeguard you intend.
- **Severity:** Material. An agent can delete customer records in any manner and still plausibly claim compliance, and deletion is hard to reverse.
- **Suggested rewrite:** author decision; I have not selected one. You need to decide two things: whether the statement binds, and if so, which observable safeguard it requires.
  - **Promoted (binding rule):** keep it in `## Rules`, drop the hedge, and replace "be careful" with the safeguard you intend. The document does not say what that is, so these are illustrations only:
    - If confirmation is intended: "Never delete a customer record without explicit user confirmation of the specific records to be deleted."
    - If a pre-deletion check is intended: "Before deleting a customer record, verify that its retention period has expired."
    - If another safeguard is intended, name its observable action or evidence instead.
  - **Demoted (nonbinding context):** remove it from `## Rules` and state it as background, for example: "Deleting customer records carries elevated risk; this document defines no specific safeguard for it."

### Finding 2: R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** this is historical background, not a behavioral requirement. It cannot be violated, so it is context in disguise, and it dilutes the rules section.
- **Severity:** Minor. Intended behavior is unaffected; only the structure is unclear.
- **Suggested rewrite:** move the sentence unchanged to a `## Context` section.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1: 1, R2: 1, R3: 1, R4: 0, R5: 0.
- **Counts per severity:** material: 1, minor: 1 (two findings in total).
  The per-rule total of three exceeds two because Finding 1 carries both R2 and R3.

The document's only behavior-directing statement is both hedged and uncheckable, so as written it has no enforceable rule about deleting customer records. Its other "rule" is history that belongs in a context section. The context move is mechanical and preserves meaning. The deletion statement cannot be rewritten definitively until you decide whether it binds and what safeguard it requires. R4 and R5 raise nothing: there are no compound obligations and no pair of rules that could conflict.

## Rewritten document

Finding 2 is applied in both variants. They differ only in how Finding 1 is resolved.

### Variant A: the deletion statement is binding (promoted)

Replace the bracketed placeholder with the safeguard you intend; the document does not reveal it, so I have not invented one.

```markdown
# retention-helper

## Rules

- Never delete a customer record without [the required safeguard, e.g. explicit user confirmation of the specific records to be deleted].

## Context

- The retention service was introduced during the 2024 storage migration.
```

### Variant B: the deletion statement is nonbinding context (demoted)

```markdown
# retention-helper

## Rules

This document defines no binding rules.

## Context

- Deleting customer records carries elevated risk; this document defines no specific safeguard for it.
- The retention service was introduced during the 2024 storage migration.
```
