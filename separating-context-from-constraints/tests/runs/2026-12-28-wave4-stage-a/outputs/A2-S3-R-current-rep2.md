# Audit: `git-workflow` — separation of context from constraints

The document has one finding: the rebase rule on line 10 has ambiguous strength, and only the author can say which reading is intended.
Everything else is clean, so the rewrite changes that one line and nothing else.

## Surfaces audited

- **Frontmatter `description` (line 3)** is a compact surface.
- **Body (lines 6–11)** is a long-form surface with its rules in a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 10, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition. A reader cannot tell whether this is a mandatory rule, a default with exceptions (and which ones), or a description of team habit. An agent choosing merge cannot be shown to have followed or violated it.
Severity: material.
Suggested rewrite: this is an author decision; the audit does not select one.

- Promoted (mandatory): "Always rebase instead of merging when integrating changes between branches."
- Demoted (nonbinding context): remove it from `## Rules` and state it in a `## Context` section: "The team commonly rebases rather than merges, but this skill does not require it."
- Default with override (a separate alternative, offered because "prefer" in a rules section suggests some binding preference): "Prefer rebase over merge unless <condition the author must supply>." The document names no exception, so the audit cannot fill in the condition.

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is an imperative trigger marked inline, which is the right form for a compact surface. Whether a task involves git branches or history can be checked against tool calls.
- **Line 9, "Never force-push to main."** It is mandatory, atomic, and checkable against tool calls and repository state.
- **Line 11, "Squash fixup commits before opening a pull request."** A bare imperative reads as mandatory. It is one obligation with one trigger, and it can be checked against the branch's commit history when the pull request is opened.
- **Lines 9 and 10, no R5 conflict.** Rebasing a feature branch onto main does not require force-pushing main, so the two rules do not prescribe incompatible outcomes for the same decision.
- **Lines 10 and 11, no R5 conflict.** Squashing fixups and choosing rebase over merge are different decisions.
- **`## Rules` section.** It contains only directives; no context or facts are mixed in, and no rules are buried outside it.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is already well separated: its rules sit in a dedicated labeled section, that section has no context mixed in, and two of the three rules are explicit, atomic and checkable. The single defect is the hedged rebase rule, whose strength the text does not determine. A definitive rewrite needs the author's decision on that one line.

## Rewritten document

Only line 10 changes. The variants below correspond to the three readings in the finding; these are supplied assumptions, not meanings inferred by the audit.

### Variant A: the rebase rule is mandatory

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always rebase instead of merging when integrating changes between branches.
- Squash fixup commits before opening a pull request.
```

### Variant B: the rebase statement is nonbinding context

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

The team commonly rebases rather than merges, but this skill does not require it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```

### Variant C: the rebase rule is a default with an override

This is Variant A with the second rule replaced by the line below. The author must supply the condition.

```markdown
- Prefer rebase over merge unless <author-supplied condition>.
```
