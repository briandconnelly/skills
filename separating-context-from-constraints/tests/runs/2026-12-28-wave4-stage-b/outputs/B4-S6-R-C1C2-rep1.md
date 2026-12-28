# Audit: retention-helper — separation of context from constraints

The document has two findings, one material and one minor. The material one needs an author decision before a rewrite can preserve your intent, so the rewritten document comes in two variants.

## Classification

The target is a standalone document with a single instruction-bearing surface (the body) and a labeled `## Rules` section.

| Line | Statement | Role |
|---|---|---|
| 5 | "Generally try to be careful when deleting customer records." | Directs behavior, so a candidate binding rule; its strength and obligation are both unclear |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context: history that directs nothing and cannot be violated |

## Findings

### Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - **R2:** "Generally try to" hedges the strength. A reader cannot tell whether this is mandatory, a default with exceptions, or advisory.
  - **R3:** "be careful" names no checkable event or state. No output, tool call, repository state or process artifact could show whether it was followed.
- **Severity:** Material. This is the document's only behavioral statement, and it governs an irreversible action; an agent can delete customer records with no safeguard and still plausibly claim compliance.
- **Suggested rewrite:** author decision. The statement reveals neither the intended strength nor the intended safeguard, so I have not selected an alternative.
  - **Promoted (binding rule):** keep it in `## Rules`, state it as mandatory, and name an observable safeguard. For example, if confirmation is what you intend: "Never delete a customer record without explicit user confirmation of the specific records to be deleted." The confirmation safeguard is illustrative; if you intend a different one (a dry run, a retention-period check, a backup, an audit-log entry), name that observable action instead.
  - **Demoted (nonbinding context):** remove it from `## Rules` and state it as background: "Deleting customer records carries elevated risk; this document defines no specific safeguard for it."

### Finding 2 — R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** this is discretionary historical context, not a behavioral requirement, but it sits in the rule section. A "rule" that cannot fail is context in disguise.
- **Severity:** Minor. Nothing behavioral is lost or changed, but it dilutes the rule section.
- **Suggested rewrite:** move the sentence unchanged to a `## Context` section.

### Not flagged

- **R4:** line 5 carries a single obligation under a single trigger.
- **R5:** the document has at most one rule, so no conflict is reachable.

### Safety note

None. The target contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 1, R2 1, R3 1, R4 0, R5 0.
- **Counts per severity:** material 1, minor 1 (2 findings).
- The per-rule total (3) exceeds the finding count (2) because Finding 1 carries a secondary rule id.

**Overall assessment:** The document has the right structure, a labeled `## Rules` section, but neither item in it works as a rule. The one behavioral statement is hedged and names no checkable safeguard, so it cannot be reliably followed or verified. The other item is history that belongs in a context section. Moving the history is mechanical; the deletion statement needs your decision on whether it binds and what safeguard it requires.

## Rewritten document

Finding 2 is applied in both variants. They differ only in how Finding 1 is resolved.

### Variant A — deletion statement promoted to a binding rule

Replace the bracketed placeholder with your intended safeguard; the confirmation example from Finding 1 is one option.

```markdown
# retention-helper

## Rules

- Never delete a customer record without [the observable safeguard you intend, e.g. explicit user confirmation of the specific records to be deleted].

## Context

The retention service was introduced during the 2024 storage migration.
```

### Variant B — deletion statement demoted to nonbinding context

```markdown
# retention-helper

## Rules

This document defines no binding rules.

## Context

- Deleting customer records carries elevated risk; this document defines no specific safeguard for it.
- The retention service was introduced during the 2024 storage migration.
```
