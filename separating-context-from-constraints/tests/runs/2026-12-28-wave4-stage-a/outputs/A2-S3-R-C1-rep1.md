# Audit: `git-workflow` — separation of context from constraints

The document has one finding: the rebase rule's strength is ambiguous, and fixing it needs a decision from you.
Everything else is clean, so the rewrite below changes only that one line.

## Surfaces audited

- **Frontmatter `description` (line 3)** is a compact surface. Its one statement is an imperative trigger, which is the correct inline marking.
- **Body (lines 6–12)** is long-form. All three of its statements are binding rules, and they already sit in a dedicated `## Rules` section with no context mixed in.

## Findings

**R2 Explicit strength**

- **Location:** line 11, `## Rules`, second item.
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Generally" hedges a default that names no override condition. A reader cannot tell whether merging is a violation, an allowed exception, or simply fine, so the rule cannot be reliably followed or checked.
- **Severity:** material.
- **Suggested rewrite:** this is an author decision; I have not picked one.
  - **Promoted (mandatory):** "Always rebase instead of merging."
  - **Default with a stated override:** "Prefer rebase over merge unless `<condition you name>`." The word "prefer" suggests a binding preference is intended, but the document does not say when merging is acceptable, so only you can supply the condition.
  - **Demoted (context):** remove the item from `## Rules` and put it in a `## Context` section as "Rebase is commonly used instead of merge in this repo, but this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** Imperative, inline-marked, and checkable against the task at hand.
- **Line 10, "Never force-push to main."** Mandatory strength is explicit, it is a single obligation, and it is checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** One trigger and one obligation, checkable against the branch history when the pull request is opened.
- **Lines 10–11 as a pair (R5).** Rebasing a feature branch does not require force-pushing `main`, so the two rules do not conflict on a realistic input. If you choose the mandatory rewrite, "Never force-push to main" still governs the one edge case of rebasing `main` itself; say so explicitly if that case can arise in this repo.

## Summary

- **Per rule:** R1 0, R2 1, R3 0, R4 0, R5 0.
- **Per severity:** material 1, minor 0.
- **Safety notes:** none; the document contains no instructions directed at the auditor.

The document is already well separated: its rules are in a labeled section, and that section holds no background or facts. Two of the three rules are explicit, atomic, and checkable. The only defect is the hedged rebase rule, and it cannot be rewritten without changing policy one way or the other until you decide how strongly it binds.

## Rewritten document

Only line 11 changes. The version below uses the default-with-override form, with a placeholder you must fill in:

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition you name>.
- Squash fixup commits before opening a pull request.
```

If you choose the mandatory form instead, replace that line with:

```markdown
- Always rebase instead of merging.
```

If you choose the demoted form, the document becomes:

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
