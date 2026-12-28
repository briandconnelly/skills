# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule has ambiguous strength, and fixing it needs a decision from you. Everything else is clean.

## Surfaces

- **Frontmatter `description`** (compact): "Use when working with git branches and history in this repo." It is a single imperative trigger sentence, marked inline as required for a compact surface. No finding.
- **Body** (long-form): all three statements are binding rules and all sit in a dedicated `## Rules` section, with no context or facts mixed in. No R1 finding.

## Findings

**R2 Explicit strength**
Location: line 10 (`## Rules`, second item).
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" stacked on "prefer" hedges the strength. A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or a non-binding observation. If it is a default, no override condition is given, so a merge can never be judged a violation.
Severity: material.
Suggested rewrite: this is an author decision; I have not selected one.

- **Promoted (mandatory):** "Use rebase, not merge, to integrate changes."
- **Default (binding, with override):** "Prefer rebase over merge unless <condition you supply>." Its placement under `## Rules` and the word "prefer" suggest some binding preference is intended, but the document does not say when merge is acceptable. Only you can supply that condition.
- **Demoted (context):** remove it from `## Rules` and state it in a `## Context` section: "Rebase is commonly favored over merge in this repo, but this skill does not enforce it."

## Not flagged

- Line 9, "Never force-push to main.": explicitly mandatory, atomic, and checkable against tool calls and repository state.
- Line 11, "Squash fixup commits before opening a pull request.": an unhedged imperative with one obligation and one trigger, checkable against branch history at the time the pull request is opened.
- R5, rebase rule against the force-push rule: rebasing a feature branch does not require force-pushing `main`, so the two do not prescribe incompatible outcomes on a realistic input. No precedence statement is needed.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules live in a labeled section with no context mixed in, and two of the three are explicit, atomic and checkable. The only defect is the hedged rebase rule, whose binding strength cannot be determined from the text. Resolving it requires your decision; no rewrite can preserve the intended meaning without it.

## Rewritten document

Only line 10 changes. Because its intended strength is your call, there are three variants, one per alternative; the other lines are unchanged in all of them.

**Variant A — promoted (mandatory)**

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

**Variant B — default with override** (replace the placeholder with your exception)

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

**Variant C — demoted (context)**

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

Rebase is commonly favored over merge in this repo, but this skill does not enforce it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```
