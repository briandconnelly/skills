# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule has ambiguous strength, and fixing it needs a decision from you.
Everything else is clean, so the rewrite changes only that one line.

Line numbers below count from the opening `---` of the document.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" stacked on "prefer" leaves the reader unable to tell whether this binds. It could be a mandatory rule, a default with exceptions, or a description of habit. If it is a default, the document names no condition under which merge is acceptable, so an agent that merges cannot be shown to have followed or broken it.
Severity: material.
Suggested rewrite: this is an author decision; I have not picked one.

- Promoted (mandatory): "Always rebase instead of merging."
- Default (binding, with an override): "Prefer rebase over merge unless <condition under which merge is acceptable>." Only you can supply the condition; the document gives no hint of it.
- Demoted (nonbinding context): remove it from `## Rules` and put it in a `## Context` section as "Rebase is the usual choice over merge in this repo, but this skill does not require it."

## Not flagged

- Line 3, the frontmatter description ("Use when working with git branches and history in this repo."): a compact surface whose one instruction is already an imperative sentence.
- Line 10, "Never force-push to main.": mandatory, atomic, and checkable against tool calls and repository state.
- Line 12, "Squash fixup commits before opening a pull request.": mandatory, a single obligation with a single trigger, and checkable against the branch's commits when the pull request is opened.
- Lines 10 and 11 as a pair (R5): no reachable conflict. Rebasing a feature branch, or rebasing local work onto main, never requires a force-push to main, so both rules can be satisfied together.
- The `## Rules` section holds only rules, and the body has no narrative prose with rules buried in it.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules sit in a dedicated labeled section with no context mixed in, and two of the three are mandatory, atomic and checkable.
The one defect is the hedged rebase rule, whose strength cannot be determined from the text.
It needs your decision before any rewrite can claim to preserve your intent.

## Rewritten document

Only line 11 differs between the versions; the frontmatter and the other two rules are unchanged.

### If rebase is mandatory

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

### If rebase is a default with an exception

Replace the placeholder with your condition before using this version.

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

### If rebase is only a habit, not a rule

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

Rebase is the usual choice over merge in this repo, but this skill does not require it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```
