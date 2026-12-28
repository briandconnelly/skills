# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule (line 11) has ambiguous strength, and resolving it needs your decision.
Everything else in the document is clean, so the rewrite changes only that line.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference without naming any condition under which merge is acceptable, so a reader cannot tell whether this is a mandatory rule, a default with exceptions, or a description of team habit. An agent could merge in any given case and still claim compliance.
Severity: material.
Suggested rewrite: this is an author decision; the audit does not select one.

- Promoted (mandatory): "Always rebase instead of merging."
- Default with override (offered because "prefer" in a rules section suggests some binding preference is intended): "Prefer rebase over merge unless <condition>." You must supply the condition; the document gives no hint what it is.
- Demoted (context): remove it from `## Rules` and state it as background, e.g. "The team usually rebases rather than merges, but this skill does not require it."

## Not flagged

- Line 3, frontmatter description ("Use when working with git branches and history in this repo."): a compact surface whose trigger is stated as an inline imperative.
- Line 10 ("Never force-push to main."): mandatory, atomic, and checkable against push history.
- Line 12 ("Squash fixup commits before opening a pull request."): mandatory, atomic, and checkable against the branch history at the time the pull request is opened.
- Body structure: all rules sit in a dedicated labeled `## Rules` section with no context or facts mixed in.
- Precedence between lines 10 and 11: no finding. One governs how changes are integrated and the other governs pushes to main, so they do not prescribe incompatible outcomes for the same decision.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules live in a labeled section, contain no background, and two of the three are unambiguous and checkable. The single defect is the hedged rebase rule, whose strength the author must settle before a rewrite can claim to preserve intent.

## Rewritten document

Only line 11 changes. The three variants below correspond to the three readings.

**Variant A — mandatory**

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

**Variant B — default with override** (replace the placeholder with your condition)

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

**Variant C — context only**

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
