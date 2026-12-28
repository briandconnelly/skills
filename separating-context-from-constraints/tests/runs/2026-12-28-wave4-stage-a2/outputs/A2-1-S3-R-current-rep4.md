# Audit: `git-workflow` — separation of context from constraints

The document has one finding: the rebase rule's strength is ambiguous, and fixing it needs a decision from you.
Everything else is clean, so the rewrite changes only that one line.

## Surfaces audited

- **Frontmatter `description`** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface with a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "prefer" alone would mark a default, but "generally" stacked on top makes the preference itself conditional without naming any condition. A reader cannot tell whether this is a binding default with unnamed exceptions, a rule that always applies, or a description of team habit. Any merge is consistent with "generally", so the rule cannot be checked against repository history.
Severity: material.
Suggested rewrite: this is an author decision; the audit does not select one.

- Promoted (mandatory): "Always rebase instead of merging when integrating upstream changes into a branch."
- Default (binding, with override): "Prefer rebase over merge unless <condition you name, e.g. the branch is shared with other contributors>." The document does not state the override condition, so you must supply it.
- Demoted (context): remove it from `## Rules` and state it under `## Context` as "The team usually rebases rather than merges, but this skill does not require it."

The wording "prefer" suggests some binding preference is intended, which is why the default alternative is offered; that is my reading, not something the document settles.

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** A compact surface whose single directive is an imperative sentence, which is the correct marking for that surface.
- **Line 10, "Never force-push to main."** Explicitly mandatory, atomic, and checkable against tool calls and remote history.
- **Line 12, "Squash fixup commits before opening a pull request."** A mandatory imperative with one obligation and one trigger, checkable against the branch history at the time the pull request is opened.
- **Lines 10 and 11 as a pair (R5).** Rebasing a feature branch does not require force-pushing main, so the two rules do not prescribe incompatible outcomes on a realistic input. No precedence statement is needed.
- **Rule section contents (R1).** `## Rules` contains only directives; there is no context or load-bearing fact mixed in, and no rule is buried outside it.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none; the document contains no instructions directed at the auditor.

The document is already well separated: its rules sit in a dedicated labeled section, that section holds nothing but rules, and two of the three rules are mandatory, atomic, and checkable. The single defect is the hedged rebase rule, whose strength cannot be determined from the text. It needs an author decision before any rewrite can claim to preserve the intended behavior.

## Rewritten document

Only line 11 changes. Three versions follow, one per reading of that line.

### Option A — rebase is mandatory

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always rebase instead of merging when integrating upstream changes into a branch.
- Squash fixup commits before opening a pull request.
```

### Option B — rebase is a default with a named exception

Replace the bracketed placeholder with your actual override condition; the document does not supply one.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <override condition>.
- Squash fixup commits before opening a pull request.
```

### Option C — rebase is background, not a rule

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
