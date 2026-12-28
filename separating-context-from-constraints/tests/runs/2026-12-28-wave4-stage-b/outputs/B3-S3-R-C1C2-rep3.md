# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule has ambiguous strength, and fixing it needs a decision from you.
Everything else in the document is clean, so the rewrite changes only that one line.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface. Its one statement is an imperative trigger rule, marked inline as required.
- **Body (lines 6–12)** is a long-form surface. All three of its statements are binding rules, and all sit in a dedicated `## Rules` section with no context mixed in.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that is already only a preference, and no override condition is given. A reader cannot tell whether rebase is required, is a default with specific exceptions, or is just a description of habit. Because the exceptions are unnamed, no merge can be checked as a violation.
Severity: material.
Suggested rewrite: this is an author decision; the document does not say which reading is intended.

- Promoted (mandatory): "Always rebase instead of merging."
- Default (the word "prefer" suggests some binding preference is intended): "Prefer rebase over merge unless `<override condition>`." You must supply the condition; the document gives none and I have not invented one.
- Demoted (context): remove the item from `## Rules` and state it in a `## Context` section, e.g. "Rebase is the usual way to integrate changes in this repo; this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** It is an imperative with unhedged strength, and its trigger can be checked against the git operations in a session.
- **Line 10, "Never force-push to main."** It is mandatory, atomic, and checkable against tool calls and remote state.
- **Line 12, "Squash fixup commits before opening a pull request."** It is one mandatory obligation with one trigger, checkable against the branch history when the pull request is opened.
- **R5, lines 10–11 and 10/12.** Rebasing or squashing a feature branch may require force-pushing that branch, but not main. The rules decide different things (integration method versus what may be pushed to main), so there is no reachable conflict that needs stated precedence.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is structurally sound: its rules are in a labeled section, the section contains nothing but rules, and two of the three body rules are mandatory, atomic, and checkable. The one defect is the hedged rebase rule, which leaves the reader unable to tell whether it binds or when it yields. That needs your decision before a rewrite can claim to preserve what you meant.

## Rewritten document

Line 11 is the only line that changes. The version below uses the default reading, with a placeholder for the override condition you need to supply.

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

If you intend the mandatory reading, replace that line with:

```markdown
- Always rebase instead of merging.
```

If you intend the rebase statement as context only, the document becomes:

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

Rebase is the usual way to integrate changes in this repo; this skill does not require it.
```
