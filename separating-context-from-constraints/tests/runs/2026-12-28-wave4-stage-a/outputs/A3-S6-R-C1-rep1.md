# Audit: `retention-helper` — separation of context from constraints

The document has two findings, one material and one minor. The material one needs your decision before a final rewrite is possible, so the rewritten document comes in two variants.

## Target and classification

The target is a standalone document with a title and a `## Rules` section, so it is long-form and its rules belong in a dedicated labeled section. It has one, but neither statement in it is a clean rule.

| Line | Statement | Role |
|---|---|---|
| 5 | "Generally try to be careful when deleting customer records." | Reads as a directive, but its strength and its obligation are both unclear |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context (history) |

## Findings

### Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - **R2:** "Generally try to" hedges the strength. A reader cannot tell whether this is mandatory, a default with exceptions, or just a caution.
  - **R3:** "be careful" names no checkable event or state. No output, tool call, repository state or process artifact could show the rule was followed or broken.
- **Severity:** Material. An agent can delete customer records under any procedure and still claim compliance, and the statement does not reveal which safeguard was intended.
- **Suggested rewrite:** This is an author decision; I have not selected an alternative.
  - **Promoted (binding rule):** state the safeguard as a mandatory, observable action. The document does not say which safeguard is meant, so the wording below is illustrative only:
    - If confirmation is intended: "Never delete a customer record without explicit user confirmation of the specific records to be deleted."
    - If another safeguard is intended (a dry run, a backup check, a retention-period check): name that observable action in the same must/never form.
  - **Demoted (nonbinding context):** remove it from `## Rules` and put it in a context section: "Deleting customer records carries elevated risk, but this document defines no additional safeguard."

### Finding 2 — R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** This is historical background, not a behavioral requirement. It cannot be violated, so it is context sitting in the rules section.
- **Severity:** Minor. It dilutes the rules section, but no intended behavior is obscured.
- **Suggested rewrite:** Move the sentence unchanged to a `## Background` section.

## Summary

| | Count |
|---|---|
| R1 | 1 |
| R2 | 1 |
| R3 | 1 (secondary id on Finding 1) |
| R4 | 0 |
| R5 | 0 |
| **Material** | 1 |
| **Minor** | 1 |
| **Total findings** | 2 |

The per-rule total (3) exceeds the finding count (2) because Finding 1 carries two rule ids. There are no safety notes: the document contains no instructions aimed at the auditor.

Overall, the `## Rules` section contains no statement that currently works as a checkable binding rule. Its only directive is hedged and unverifiable, and its other item is history. Moving the history is mechanical. The deletion statement cannot be rewritten definitively until you decide whether it binds and, if so, which safeguard it requires.

## Rewritten document

Finding 2 is applied in both variants. They differ only in how Finding 1 is resolved.

### Variant A — the deletion statement is a binding rule

Replace the rule text with your actual safeguard; the confirmation wording is a placeholder, not a recommendation.

```markdown
# retention-helper

## Rules

- Never delete a customer record without explicit user confirmation of the specific records to be deleted.

## Background

The retention service was introduced during the 2024 storage migration.
```

### Variant B — the deletion statement is nonbinding context

```markdown
# retention-helper

## Rules

This document defines no binding rules.

## Background

Deleting customer records carries elevated risk, but this document defines no additional safeguard.
The retention service was introduced during the 2024 storage migration.
```
