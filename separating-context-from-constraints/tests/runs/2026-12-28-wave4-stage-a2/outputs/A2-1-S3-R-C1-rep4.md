# Audit: `git-workflow` — separation of context from constraints

One finding, material: the rebase rule's strength is ambiguous and needs your decision before a single definitive rewrite is possible. Everything else is clean.

## Surfaces

- **Frontmatter `description`** (compact): one imperative trigger sentence. Clean.
- **Body** (long-form): all three rules sit in a dedicated `## Rules` section with no context mixed in. Structure is clean.

## Findings

**R2 Explicit strength**

- **Location:** line 11, `## Rules`, second item.
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Generally" hedges a preference that has no stated override condition. A reader cannot tell whether this is a mandatory rule, a default with exceptions, or just a description of team habit, so an agent that merges cannot be judged right or wrong.
- **Severity:** material.
- **Suggested rewrite:** author decision. The document does not settle which reading is intended, so I have not picked one.
  - **Promoted (mandatory):** "Always use rebase instead of merge."
  - **Default (binding, with override):** "Prefer rebase over merge unless `<override condition>`." "Prefer" suggests some binding preference is intended, but the document names no exception; you must supply it.
  - **Demoted (nonbinding context):** remove it from `## Rules` and state under `## Context`: "Rebase is generally favored over merge in this repo, but this skill does not require it."

## Not flagged

- **Line 10, "Never force-push to main."** Mandatory, a single obligation, and checkable against tool calls.
- **Line 12, "Squash fixup commits before opening a pull request."** Mandatory imperative, a single obligation, and checkable against branch history at the time the pull request is opened.
- **Precedence (R5):** no reachable conflict. Rebasing or squashing a feature branch may need a force-push to that branch, not to main, so lines 11 and 12 do not collide with line 10.
- **Frontmatter description:** a trigger stated as an imperative sentence, which is correct for a compact surface.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules live in a dedicated section, contain no background or facts, and two of the three are explicit, atomic and checkable. The only defect is the hedged rebase preference, whose binding strength the author must decide.

## Rewritten document

Only line 11 changes. Because that change is your decision, there is one version per reading; all other text is unchanged.

### Version A — rebase is mandatory

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always use rebase instead of merge.
- Squash fixup commits before opening a pull request.
```

### Version B — rebase is a default with an override

Replace `<override condition>` with the exception you intend; the document does not supply one.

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

### Version C — rebase is nonbinding context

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
