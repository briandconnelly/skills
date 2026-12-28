# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule's strength is ambiguous, and fixing it needs a decision from you. Everything else in the document is clean, so the rewrite changes only that one line.

## Surfaces audited

| Surface | Type | Result |
|---|---|---|
| Frontmatter `description` (line 3) | Compact | Clean |
| Body (lines 6-12) | Long-form | One finding |

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that is already a preference, and no override condition is given. A reader cannot tell whether this is a requirement, a default with unstated exceptions, or a non-binding description of team habit. An agent may merge in any given case and still claim compliance, so the rule cannot be reliably followed or checked.
Severity: material.
Suggested rewrite: this is an author decision; the document does not say which reading is intended, and I have not selected one.

- **Promoted (mandatory):** "Use rebase, not merge, to integrate changes."
- **Default with override:** "Prefer rebase over merge unless <condition you specify>." The word "prefer" suggests some binding preference is intended, but the document names no exception, and I cannot invent one without changing policy.
- **Demoted (context):** remove the item from `## Rules` and state it in a context section: "Rebase is commonly favored over merge in this repo, but this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is a compact surface, and its activation condition is marked inline with an imperative sentence, which is what R1 asks for.
- **Line 10, "Never force-push to main."** It has explicit mandatory strength, one obligation, and can be checked against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** It is an unhedged imperative with one obligation and one trigger, and can be checked against branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5).** Preferring rebase and banning force-pushes to main do not prescribe incompatible outcomes for the same decision. Rebasing does not require force-pushing main, and the "never" rule would govern if it did.
- **Body structure (R1).** All three rules sit in a dedicated, labeled `## Rules` section with no context or facts mixed in.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules are in a labeled section, each is a single obligation, and two of the three are unambiguous and checkable. The only defect is the hedged rebase rule, whose binding strength the author must settle before any rewrite can claim to preserve intent.

## Rewritten document

Only line 11 changes. The three variants below correspond to the three readings; pick the one that matches your intent.

### Variant A — rebase is mandatory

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

### Variant B — rebase is a default with a stated exception

Replace the placeholder with your actual exception before using this variant.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition you specify>.
- Squash fixup commits before opening a pull request.
```

### Variant C — rebase is non-binding context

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

Rebase is commonly favored over merge in this repo, but this skill does not require it.
```
