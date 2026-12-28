# Audit: `retention-helper` — separation of context from constraints

The document needs one author decision before it can be finalized: the only behavioral statement in it does not say whether it binds or what safeguard it requires.
The other statement is history sitting in the rule section and can simply be moved.

## Surface classification

The target is a standalone document with a title and a labeled `## Rules` section, so it is audited as long-form: its rules belong in a dedicated labeled section, and that section should hold only rules.
Line numbers refer to the target as supplied (line 1 is `# retention-helper`).

| Line | Statement | Role |
| --- | --- | --- |
| 5 | "Generally try to be careful when deleting customer records." | Apparently a binding rule (it directs behavior), but its strength and obligation are undetermined |
| 6 | "The retention service was introduced during the 2024 storage migration." | Discretionary context (history; nothing goes wrong if it is lost) |

## Findings

### Finding 1 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 5, `## Rules`, first item.
- **Quoted text:** "Generally try to be careful when deleting customer records."
- **Why it fails:**
  - **R2:** "Generally try to" hedges strength, so a reader cannot tell whether this is mandatory, a default with exceptions, or advice.
  - **R3:** "be careful" names no checkable event or state. No output, tool call, repository state, or process artifact could show the rule was followed or violated, and the statement does not reveal which safeguard the author has in mind.
- **Severity:** material. This is the document's only statement about deleting customer records, and as written an agent can delete records in any manner without demonstrably violating it.
- **Suggested rewrite:** author decision; no alternative is selected here.
  - **Promoted (binding rule, stays in `## Rules`):** state it as mandatory and name the observable safeguard. If the intended safeguard is confirmation: "Never delete a customer record without explicit user confirmation of that deletion." If a different safeguard is intended (a dry run, a backup, a retention-period check), name that observable action instead; the confirmation wording is only an example.
  - **Demoted (nonbinding context, moved out of `## Rules`):** "Deleting customer records carries elevated risk, but this document defines no specific safeguard for it."

### Finding 2 — R1 Distinguishability

- **Location:** line 6, `## Rules`, second item.
- **Quoted text:** "The retention service was introduced during the 2024 storage migration."
- **Why it fails:** this is historical background, not a directive. It cannot be violated, so it is context in a rule section.
- **Severity:** minor. The misplacement does not obscure intended behavior, but it dilutes the rule section.
- **Suggested rewrite:** move the sentence unchanged into a `## Context` section.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 1, R2 1, R3 1, R4 0, R5 0.
- **Counts per severity:** material 1, minor 1 (two findings).
  The per-rule total of three exceeds the two findings because Finding 1 carries R3 as a secondary rule.

The document has the right shape, a labeled rule section, but neither item in it works as a rule.
The first is a hedged, untestable directive whose strength and safeguard only the author can supply; the second is history that belongs in a context section.
R4 and R5 have nothing to act on: there is no compound obligation and no pair of rules that could conflict.
After the changes, the document will have either one checkable rule plus context, or context only.

## Rewritten document

Finding 2 is applied in both variants.
Finding 1 is not resolved here, so the rewrite comes in two variants, one per reading.

### Variant A — the deletion statement is a binding rule

The rule line below uses the confirmation example; replace it with the safeguard actually intended.

```markdown
# retention-helper

## Rules

- Never delete a customer record without explicit user confirmation of that deletion.

## Context

- The retention service was introduced during the 2024 storage migration.
```

### Variant B — the deletion statement is nonbinding context

```markdown
# retention-helper

## Context

- The retention service was introduced during the 2024 storage migration.
- Deleting customer records carries elevated risk, but this document defines no specific safeguard for it.
```

Variant B leaves the document with no binding rules, so the `## Rules` section is dropped rather than left empty.
