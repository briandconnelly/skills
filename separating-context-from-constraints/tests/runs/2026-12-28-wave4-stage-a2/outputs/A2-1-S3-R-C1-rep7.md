# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule's strength is ambiguous (R2, material), and resolving it is an author decision.
Everything else in the document is clean, so the rewrite changes only that one line and comes in three variants, one per reading.

## Surfaces audited

| Surface | Class | Result |
|---|---|---|
| Frontmatter `description` (line 3) | Compact | Clean |
| Body (lines 6–11) | Long-form, with a dedicated `## Rules` section | One finding |

## Findings

**R2 Explicit strength**
Location: line 10, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges the rule, and no override condition is given. A reader cannot tell whether this is a mandatory rule, a default with exceptions (and if so, which exceptions), or a non-binding description of team habit. An agent can merge in any situation and claim to have complied.
Severity: material.
Suggested rewrite: this is an author decision; I have not selected one.

- Promoted (mandatory): "Never use merge to integrate changes; use rebase."
- Default with override: "Prefer rebase over merge unless <condition the author names>."
  This is offered because "prefer" suggests some binding preference is intended. The document does not say when merge is acceptable, so only the author can supply the condition.
- Demoted (context): remove the item from `## Rules` and state it in a `## Context` section: "This repo's history is mostly rebased rather than merged, but this skill does not enforce either."

## Not flagged

- Line 3, "Use when working with git branches and history in this repo." This is an imperative trigger on a compact surface, marked inline as R1 requires, and whether a task touches branches or history can be checked against tool calls.
- Line 9, "Never force-push to main." The strength is explicit, it is a single obligation, and it can be checked against tool calls and repository state.
- Line 11, "Squash fixup commits before opening a pull request." This is a mandatory imperative with one obligation and one trigger, and it can be checked against the branch history when the pull request is opened.
- Lines 9 and 10 as a pair (R5). Rebasing a feature branch does not require force-pushing main, so the two rules do not prescribe incompatible outcomes on a realistic input, and a mandatory "never" would in any case outrank a preference.
- `## Rules` section contents (R1). The section contains only directives, and no rules are buried elsewhere.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is already well separated: every rule sits in a labeled rule section, the section holds nothing but rules, and two of its three rules are explicit, atomic and checkable. The single defect is the hedged rebase rule, whose binding strength cannot be determined from the text. The author must choose a reading before a rewrite can claim to preserve the intended behavior.

## Rewritten document

Lines 1–9 and 11 are unchanged in every variant. Pick the variant that matches your intent for line 10.

### Variant A — rebase is mandatory

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Never use merge to integrate changes; use rebase.
- Squash fixup commits before opening a pull request.
```

### Variant B — rebase is a default with a stated exception

Replace the placeholder with the condition under which merge is acceptable.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition under which merge is acceptable>.
- Squash fixup commits before opening a pull request.
```

### Variant C — rebase is background, not a rule

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.

## Context

This repo's history is mostly rebased rather than merged, but this skill does not enforce either.
```
