# Audit: `git-workflow` — separation of context from constraints

One finding: line 11 ("Generally prefer rebase over merge.") has ambiguous strength, and fixing it needs your decision.
Everything else is clean, so the rewritten document differs from the original only on that line.

## Surfaces audited

- **Frontmatter `description`** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface, with all its rules in a dedicated `## Rules` section.

Line numbers count from the opening `---` as line 1.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges, and "prefer" names a default without saying when it may be overridden. A reader cannot tell whether this is a mandatory rule, a binding default with exceptions, or a nonbinding habit. An agent that merges cannot be shown to have violated it or to have used a permitted exception.
Severity: material.
Suggested rewrite: this is an author decision; the three alternatives below are not interchangeable and I have not selected one.

- **Promoted (mandatory):** "Use rebase, not merge, to integrate changes."
- **Default (binding, with override):** "Prefer rebase over merge unless <condition under which merging is acceptable>." Its placement under `## Rules` and the word "prefer" suggest some binding preference is intended, which is why this alternative is offered. You must supply the condition; the document gives no basis for one.
- **Demoted (context):** remove it from `## Rules` and state it in a context section: "Rebase is generally favored over merge in this repo, but this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is an imperative trigger sentence on a compact surface, which is the correct inline marking for that surface.
- **Line 10, "Never force-push to main."** It is mandatory, atomic, and checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** It is an unhedged imperative with one obligation and one trigger, checkable against the branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5).** The rebase preference governs how changes are integrated; the force-push ban governs how `main` is pushed. Rebasing does not require force-pushing `main`, so the two do not prescribe incompatible outcomes for the same decision.
- **The `## Rules` section (R1).** It contains only directives, with no context or facts mixed in.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is already well separated: its rules sit in a dedicated labeled section with no context mixed in, and its description is a properly marked trigger. Two of the three rules are mandatory, atomic, and checkable as written. The single defect is the hedged rebase rule, whose strength cannot be determined from the text.

## Rewritten document

Only line 11 changes. Each version below applies one of the three alternatives; pick the one that matches your intent.

### Version A — promoted (mandatory)

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Use rebase, not merge, to integrate changes.
- Squash fixup commits before opening a pull request.
```

### Version B — binding default with override

Replace the placeholder with your override condition before using this version.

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

### Version C — demoted (nonbinding context)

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

Rebase is generally favored over merge in this repo, but this skill does not require it.
```
