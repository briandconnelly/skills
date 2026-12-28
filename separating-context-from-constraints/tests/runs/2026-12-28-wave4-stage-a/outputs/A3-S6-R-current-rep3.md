# Audit: retention-helper — separation of context from constraints

The document has two findings, one material and one minor. A single definitive rewrite is not possible yet: the only candidate rule needs two author decisions, so the rewritten document is given as two labeled variants.

Surface: a standalone document with a title and a labeled `## Rules` section, audited as long-form.

## Classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Generally try to be careful when deleting customer records." | Undetermined: either a binding rule or discretionary context, depending on the author's intent |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context (history; nothing goes wrong if it is lost) |

## Findings

### Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - **R2:** "Generally try to" hedges strength, so a reader cannot tell whether the statement binds or is advisory.
  - **R3:** "be careful" names no checkable event or state. No output, tool call, repository state or process artifact could show the rule was followed or violated, and the statement does not reveal which safeguard the author has in mind.
- **Severity:** Material. This is the document's only candidate rule and it governs deletion of customer records; as written it can be neither reliably followed nor checked.
- **Suggested rewrite:** This needs two author decisions, and I have not selected among the alternatives.
  1. **Does the statement bind?**
     - **Promoted (binding rule):** keep it in `## Rules`, with mandatory wording and a named safeguard (see decision 2).
     - **Demoted (nonbinding context):** remove it from `## Rules` and put it in `## Context`, for example: "Deleting customer records carries elevated risk, but this document defines no safeguard for it."
  2. **If it binds, what is the safeguard?** The examples below are illustrations, not meanings inferred from the document.
     - **If confirmation is intended:** "Never delete a customer record without explicit user confirmation of the specific records to be deleted."
     - **If a pre-deletion check is intended:** "Before deleting a customer record, verify that [author-named condition, such as retention period expired] holds."
     - **If another safeguard is intended:** name its observable action or evidence in place of either example.

### Finding 2 — R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** This is historical background, not a directive. It cannot be violated, so it is context sitting in the rules section, where it dilutes the signal that items there bind.
- **Severity:** Minor. Intended behavior is unaffected; only the structure is wrong.
- **Suggested rewrite:** Move the sentence unchanged to a `## Context` section.

## Summary

- **Counts per rule:** R1 1, R2 1, R3 1, R4 0, R5 0. The per-rule total of three exceeds the two findings because Finding 1 carries a secondary rule id.
- **Counts per severity:** Material 1, Minor 1.
- **Safety notes:** none. The document contains no instructions directed at the auditor.

Overall assessment: the `## Rules` section currently contains no statement that works as a checkable binding rule. One item is hedged and untestable, and the other is history. The history sentence can be moved without any decision. The deletion statement cannot be rewritten definitively until the author says whether it binds and, if so, which observable safeguard it requires; choosing for them would strengthen or weaken policy.

## Rewritten document

Neither variant is selected; the choice between them is decision 1 in Finding 1. The move of the history sentence is the same in both.

### Variant A — deletion statement demoted to context

```markdown
# retention-helper

## Context

- The retention service was introduced during the 2024 storage migration.
- Deleting customer records carries elevated risk, but this document defines no safeguard for it.

## Rules

This document defines no binding rules.
```

### Variant B — deletion statement promoted to a binding rule

The safeguard is left as a placeholder because the original does not identify it. The confirmation wording from Finding 1 is one way to fill it, as a supplied assumption.

```markdown
# retention-helper

## Context

The retention service was introduced during the 2024 storage migration.

## Rules

1. Never delete a customer record without [author-named safeguard, e.g. explicit user confirmation of the specific records to be deleted].
```
