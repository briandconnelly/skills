# Audit: `git-workflow` — separation of context from constraints

The audit found one material finding: the rebase rule (line 11) has ambiguous strength, and only the author can resolve it. Everything else is clean, so the rewrite changes only that line.

## Surfaces

- **Frontmatter description (line 3)** is a compact surface. Its one statement, "Use when working with git branches and history in this repo.", is an imperative trigger and is marked inline as R1 requires.
- **Body (lines 6–12)** is a long-form surface. All three of its statements are binding rules, and they sit in a dedicated `## Rules` section with no context mixed in.

## Findings

**R2 Explicit strength**
Location: line 11.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that is already a preference, and no override condition is given. A reader cannot tell whether this is a mandatory rule, a binding default with unstated exceptions, or a description of team habit. An agent that merges cannot be judged as having followed or violated it.
Severity: material.
Suggested rewrite: this is an author decision; the audit does not select among the alternatives below.

- **Promoted (mandatory):** "Always rebase instead of merging."
- **Default (binding, with override):** "Prefer rebase over merge unless <condition the author names>." "Prefer" suggests a binding preference is intended, which is why this alternative is offered. The document does not state the exception, so the author must supply it; the audit cannot invent one.
- **Demoted (nonbinding context):** remove it from `## Rules` and state it in a `## Context` section: "This repo's history is mostly rebased rather than merged, but this skill does not require either."

## Not flagged

- **Line 3, the description:** it is correctly marked inline for a compact surface, and its trigger (working with branches and history) is checkable against the task.
- **Line 10, "Never force-push to main.":** it has explicit mandatory strength, is checkable against tool calls and remote state, and is a single obligation.
- **Line 12, "Squash fixup commits before opening a pull request.":** it is a mandatory imperative, is checkable against the branch history when the pull request opens, and has one trigger and one obligation.
- **R5, lines 10 and 11:** as written these do not prescribe incompatible outcomes for the same decision, because a hedged preference does not compel a force-push and the "never" is unambiguous. If the author chooses the promoted reading of line 11, rebasing already-pushed commits on main would require a force-push, and the two rules would then need stated precedence. The promoted variant below includes it.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is structurally sound: every body statement is a rule, the rules sit in a labeled section, and no context is mixed in or rules buried elsewhere. The single defect is the hedged rebase preference, whose strength the reader cannot determine. Two of the three rules and the description need no change.

## Rewritten document

Only line 11 differs between the variants, and the choice among them is the author's.

### Variant A — promoted (mandatory)

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always rebase instead of merging. If a rebase would require force-pushing to main, the force-push rule takes precedence.
- Squash fixup commits before opening a pull request.
```

The precedence clause here is an assumption that the "never" rule wins. If the author intends otherwise, they must say so.

### Variant B — binding default with override

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition the author names>.
- Squash fixup commits before opening a pull request.
```

The placeholder must be replaced with a checkable condition before use.

### Variant C — demoted (nonbinding context)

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

This repo's history is mostly rebased rather than merged, but this skill does not require either.
```
