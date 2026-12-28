# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule has ambiguous strength, and only the author can resolve it. Everything else is clean, so the rewrite changes a single line and comes in three variants, one per possible reading.

## Surfaces audited

| Surface | Type | Result |
|---|---|---|
| Frontmatter `description` (line 3) | Compact | Clean |
| Body (lines 6–12) | Long-form | One finding (line 11) |

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a rule that also names no override condition. A reader cannot tell whether rebasing is mandatory, a default with unstated exceptions, or just a description of team habit. An agent can merge in any given case and claim compliance, so the rule cannot be reliably followed or checked.
Severity: material.
Suggested rewrite: this is an author decision; I have not selected a reading.

- **Promoted (mandatory):** "Always rebase instead of merging."
- **Default (binding, with override):** "Prefer rebase over merge unless <condition the author names>." This alternative is offered because "prefer", placed under `## Rules`, suggests some binding preference is intended. The document does not say when merging is acceptable, so the author must supply the condition.
- **Demoted (context):** remove the item from `## Rules` and state it in a `## Context` section: "Rebase is commonly used instead of merge in this repo, but this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is an invocation trigger on a compact surface, marked inline with an imperative sentence as R1 requires. It can be checked against the task and tool calls.
- **Line 10, "Never force-push to main."** Mandatory strength is explicit, it is a single obligation, and it can be checked against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** This is an unhedged imperative with one obligation and one trigger. It can be checked against the branch history when the pull request is opened.
- **R1 on the body.** All three items direct behavior and sit in a dedicated, labeled `## Rules` section. No context or load-bearing facts are mixed into it, and no rules are buried elsewhere.
- **R5, lines 10 and 11 or 12.** Rebasing or squashing can require a force-push, but neither rule prescribes rewriting `main`. On a realistic input (rebasing or squashing a feature branch) the outcomes are compatible, so no precedence statement is needed.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none. The document contains no instructions directed at the auditor.

The document is already well separated. Its body is a single labeled rule section with no context mixed in, the frontmatter trigger is an inline imperative, and two of the three rules are explicit, atomic and checkable. The one defect is the hedged rebase rule, whose strength cannot be determined from the text.

## Rewritten document

Only line 11 changes. Use the variant that matches your intent.

### Variant A — rebase is mandatory

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always rebase instead of merging.
- Squash fixup commits before opening a pull request.
```

### Variant B — rebase is a binding default

Replace the placeholder with the condition under which merging is acceptable.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition under which merging is acceptable>.
- Squash fixup commits before opening a pull request.
```

### Variant C — rebase is nonbinding context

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

Rebase is commonly used instead of merge in this repo, but this skill does not require it.
```
