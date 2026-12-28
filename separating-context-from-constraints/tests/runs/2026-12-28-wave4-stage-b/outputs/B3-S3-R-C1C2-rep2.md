# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule on line 11 has ambiguous strength, and fixing it needs your decision.
Everything else is clean, so the rewritten document changes only that line.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "prefer" suggests a default, but "Generally" adds an open-ended exception with no override condition.
A reader cannot tell whether a merge ever violates this rule, so any merge can be excused as one of the unstated exceptions.
Severity: material — an agent can rebase or merge at will and still claim compliance.
Suggested rewrite: this is an author decision; I have not picked one.

- **Promoted (mandatory):** "Always rebase instead of merging."
- **Default with override:** "Prefer rebase over merge unless <condition you name>."
  The wording "prefer" indicates some binding preference is intended, so this alternative is offered, but the document does not say when merging is acceptable and I have not invented a condition.
- **Demoted (context):** remove it from `## Rules` and state it as background, e.g. "Most history in this repo is rebased rather than merged; this skill does not require either."

## Not flagged

- **Line 3, frontmatter description:** "Use when working with git branches and history in this repo." is a compact surface with its trigger stated as an inline imperative.
- **Line 10:** "Never force-push to main." has explicit mandatory strength, is a single obligation, and is checkable against tool calls and repository state.
- **Line 12:** "Squash fixup commits before opening a pull request." is a mandatory imperative, a single obligation, and is checkable against branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5):** integrating into main by rebase does not require force-pushing main, so the two rules do not prescribe incompatible outcomes on a realistic input.
- **Structure (R1):** all three rules sit in a labeled `## Rules` section, which contains no context or facts.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules sit in a dedicated section with no context mixed in, and two of the three are explicit, atomic and checkable.
The only defect is the hedged rebase rule, whose strength the author must settle before a rewrite can claim to preserve intent.

## Rewritten document

The three versions differ only in how line 11 is resolved.

**Version A — mandatory**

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

**Version B — default with override**

Same as Version A, with the second rule replaced by the line below and the condition filled in by you:

```markdown
- Prefer rebase over merge unless <condition you name>.
```

**Version C — demoted to context**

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

Most history in this repo is rebased rather than merged; this skill does not require either.
```
