# Audit: `git-workflow` — separation of context from constraints

One finding: line 11, "Generally prefer rebase over merge.", has ambiguous strength, and fixing it needs a decision from you.
Everything else in the document is clean, so the rewrite changes only that line.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges the rule, and no override condition is given. A reader cannot tell whether rebase is required, a default with exceptions, or just a description of habit, so an agent that merges cannot be judged right or wrong.
Severity: material.
Suggested rewrite: this is an author decision; I have not picked one.

- Promoted (mandatory): "Always rebase instead of merging."
- Demoted (nonbinding context): remove the item from `## Rules` and state it in a context section: "Rebase is generally favored over merge in this repo; this skill does not require it."
- Default (offered because "prefer" suggests a binding preference is intended): "Prefer rebase over merge unless <condition>." You must supply the condition; the document gives no hint of what it is.

### Not flagged

- Line 3, frontmatter description ("Use when working with git branches and history in this repo."): a compact surface whose trigger is marked inline with an imperative, and whether it applies can be checked against the task and tool calls.
- Line 10, "Never force-push to main.": mandatory, atomic, and checkable against tool calls and repository state.
- Line 12, "Squash fixup commits before opening a pull request.": mandatory, one obligation with one trigger, and checkable against branch history at the time the pull request is opened.
- Body structure: all rules sit in a dedicated `## Rules` section with no context or facts mixed in.
- Precedence: no two rules prescribe incompatible outcomes for the same decision. Rebasing a branch does not require force-pushing to main, and squashing is compatible with rebasing.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules are in a labeled section, contain no background, and two of the three are mandatory, atomic and checkable. The single defect is the hedged rebase rule, whose strength cannot be determined from the text.

## Rewritten document

Only line 11 differs between the variants; use the one that matches your intent.

### Variant A: rebase is mandatory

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

### Variant B: rebase is a default with an exception

Replace the placeholder with the condition under which merging is acceptable.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition>.
- Squash fixup commits before opening a pull request.
```

### Variant C: rebase is background only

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

Rebase is generally favored over merge in this repo; this skill does not require it.
```
