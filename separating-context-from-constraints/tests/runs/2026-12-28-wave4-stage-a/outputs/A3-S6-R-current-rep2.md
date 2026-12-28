# Audit: `retention-helper` — separation of context from constraints

The document has two findings: one material, one minor.
The material one needs a decision from you before a single definitive rewrite is possible, so the rewritten document is given in two labeled versions.

Surface classification: this is a standalone document with a dedicated `## Rules` section, so it is audited as long-form; rules belong in that section and context belongs outside it.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Generally try to be careful when deleting customer records." | Apparently intended as a binding rule, but its strength and its obligation are both unclear |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context (history; nothing goes wrong if it is lost) |

## Findings

### Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - **R2:** "Generally try to" hedges the strength, so a reader cannot tell whether this binds or is only advice.
  - **R3:** "be careful" names no checkable event or state. No output, tool call, repository state or process artifact could show the rule was followed or broken, and the wording does not reveal which safeguard you intend.
- **Severity:** material. An agent can delete customer records and still plausibly claim compliance, and deletion is hard to reverse.
- **Suggested rewrite:** this is an author decision; I have not selected one.
  - **Promoted (mandatory, with a named safeguard):** replace the item with a must/never rule that names an observable action. For example, if explicit confirmation is the intended safeguard: "Never delete a customer record without explicit confirmation from the requester." The confirmation safeguard is an illustration, not something the document says.
  - **Demoted (nonbinding context):** remove the item from `## Rules` and state it as background: "Deleting customer records carries elevated risk, but this document defines no specific safeguard."
  - **Another safeguard:** if you mean something else (a retention-period check, a dry run, soft-delete only, a logged approval), state that observable action as the mandatory rule instead of the example above.

  I have not offered a "prefer X unless Y" default, because the document names neither a preferred action nor an override condition.

### Finding 2 — R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** this is historical background, not a directive. It cannot be violated, so it is context sitting in the rule section, and it dilutes the signal that everything under `## Rules` binds.
- **Severity:** minor. The intended behavior is unaffected; only the structure is off.
- **Suggested rewrite:** move the sentence unchanged to a `## Context` section.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 1, R2 1, R3 1, R4 0, R5 0.

**Counts per severity:** material 1, minor 1 (2 findings in total).
The per-rule total is 3 because Finding 1 carries both R2 and R3.

**Overall assessment:** the `## Rules` section contains no statement that currently works as a checkable binding rule.
Its first item is hedged and names no verifiable safeguard, and its second is history rather than a rule.
Moving the history sentence is mechanical and changes no meaning.
The deletion statement cannot be rewritten definitively until you decide whether it binds and which observable safeguard it requires.
R4 and R5 raise nothing: there are no compound obligations and no pair of rules that can conflict.

## Rewritten document

Both versions apply Finding 2 identically; they differ only in how Finding 1 is resolved.

### Version A — promoted (the deletion statement becomes a mandatory rule)

This version assumes explicit confirmation is the safeguard you intend.
That is a supplied assumption; substitute your own safeguard if it is different.

```markdown
# retention-helper

## Context

The retention service was introduced during the 2024 storage migration.

## Rules

- Never delete a customer record without explicit confirmation from the requester.
```

### Version B — demoted (the deletion statement becomes nonbinding context)

With the statement demoted, the document has no binding rules, so the `## Rules` section is omitted.

```markdown
# retention-helper

## Context

The retention service was introduced during the 2024 storage migration.
Deleting customer records carries elevated risk, but this document defines no specific safeguard.
```
