# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule on line 11 has ambiguous strength, and fixing it needs a decision from you.
The rest of the document is clean.

## Surfaces audited

- **Frontmatter `description`** (line 3) is a compact surface. Its one statement is an imperative trigger, so it is marked as R1 requires.
- **Body** (lines 6–12) is a standalone document whose three rules all sit in a dedicated `## Rules` section, with no context mixed in.

## Findings

**R2 Explicit strength**

- **Location:** line 11, `## Rules`, second item.
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Prefer" signals a default, but "generally" hedges it and no override condition is given. A reader cannot tell whether this is a mandatory rule, a default with exceptions (and which ones), or only a description of team habit. An agent facing a merge-or-rebase choice has nothing to check its decision against.
- **Severity:** material.
- **Suggested rewrite:** this is an author decision; I have not picked one.
  - **Promoted (mandatory):** "Always rebase instead of merging."
  - **Default (binding, with exceptions):** "Prefer rebase over merge unless `<condition you supply>`." The word "prefer" suggests some binding preference is intended, which is why this option is offered. The document does not say what the exceptions are, so only you can fill them in.
  - **Demoted (nonbinding context):** remove it from `## Rules` and put it in a `## Context` section, e.g. "The team usually rebases rather than merges, but this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** It is a clearly marked trigger on a compact surface.
- **Line 10, "Never force-push to main."** It is mandatory, a single obligation, and checkable against tool calls.
- **Line 12, "Squash fixup commits before opening a pull request."** It is an unhedged imperative with one obligation and one trigger, checkable against the branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5).** Rebasing a feature branch never requires force-pushing main, so the two do not conflict on a realistic input. Under the promoted "always rebase" option, the ban still governs if main itself were ever rebased; you could say so explicitly, but it is not a finding.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: both surfaces mark their directives clearly, the rule section contains only rules, and two of the three rules are explicit, atomic, and checkable.
The single defect is the hedged rebase rule, whose strength and exceptions are not stated.

## Rewritten document

Only line 11 changes. Because its intended strength is yours to decide, there are three versions, one per option.

### Option A — mandatory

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

### Option B — default with exceptions

Replace the placeholder with your actual exception before using this version.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition you supply>.
- Squash fixup commits before opening a pull request.
```

### Option C — nonbinding context

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

The team usually rebases rather than merges, but this skill does not require it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```
