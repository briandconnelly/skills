# Audit: retention-helper — separation of context from constraints

The document has two statements and both produce a finding.
The first needs your decision before a final rewrite is possible, so two rewritten versions are given at the end.

Surface classification: a standalone multi-paragraph document (long-form), so its rules belong in a dedicated labeled section. It has one, `## Rules`.

## Statement classification

| Line | Statement | Role |
| --- | --- | --- |
| 5 | "Generally try to be careful when deleting customer records." | Undetermined: phrased as a directive, but the hedge leaves it unclear whether it binds |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context: it informs rather than directs, and losing it would not make output wrong |

## Findings

### Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - R2: "Generally try to" hedges the strength. A reader cannot tell whether this is mandatory, a default with unstated exceptions, or only a caution.
  - R3: "be careful" names no checkable event or state. No output, tool call, repository state or process artifact could show the rule was followed or broken, and the statement does not reveal which safeguard you intend.
- **Severity:** material. The only candidate rule about deleting customer records can be neither reliably followed nor verified.
- **Suggested rewrite:** author decision; I have not selected an alternative. You need to decide two things: whether the statement binds, and if so, which observable safeguard "careful" stands for.
  - **Promoted (binding rule):** keep it in `## Rules`, drop the hedge, and replace "be careful" with the safeguard you intend. Illustrative forms only; the document does not indicate which, if any, is meant:
    - If confirmation is intended: "Never delete a customer record without explicit user confirmation of that deletion."
    - If a pre-deletion check is intended: "Before deleting a customer record, verify that <condition you specify> holds."
    - If another safeguard is intended, name its observable action or evidence instead.
  - **Demoted (nonbinding context):** remove it from `## Rules` and state it as background, e.g. "Deleting customer records carries elevated risk, but this document defines no specific safeguard."

### Finding 2 — R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** this is historical background, not a behavioral requirement. It cannot be violated, so it is context sitting in the rule section, where it dilutes the signal that items there bind.
- **Severity:** minor. No behavior is at risk; only the structural separation is affected.
- **Suggested rewrite:** move the sentence unchanged to a `## Context` section.

### Not flagged

- R4: neither statement bundles independently checkable obligations.
- R5: there is no pair of rules that could conflict.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 1, R2 1, R3 1, R4 0, R5 0.
- **Counts per severity:** material 1, minor 1 (2 findings).
- Finding 1 carries a secondary rule id, so the per-rule total (3) exceeds the number of findings (2).

**Overall assessment:** the document has a labeled `## Rules` section, but neither item in it works as a rule. The only behavioral statement is hedged and names no checkable safeguard, so as written the document places no verifiable constraint on deleting customer records. The other item is history. Moving the history is mechanical; the deletion statement cannot be rewritten without your decision, because choosing a safeguard or dropping the statement would each change policy.

## Rewritten document

Both versions apply Finding 2 as is. They differ only in how Finding 1 is resolved.

### Version A — statement demoted to context

Use this if the statement was only a caution. The document then has no binding rules, so the `## Rules` section is removed rather than left empty.

```markdown
# retention-helper

## Context

The retention service was introduced during the 2024 storage migration.
Deleting customer records carries elevated risk, but this document defines no specific safeguard.
```

### Version B — statement promoted to a binding rule

Use this if the statement is meant to bind. The bracketed text is a placeholder for your choice of safeguard, not wording I am proposing; fill it with an observable action, such as one of the illustrative forms in Finding 1.

```markdown
# retention-helper

## Context

The retention service was introduced during the 2024 storage migration.

## Rules

1. [AUTHOR DECISION: state the mandatory, observable safeguard for deleting customer records, e.g. "Never delete a customer record without explicit user confirmation of that deletion."]
```
