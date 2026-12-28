# Audit: `git-workflow` — separation of context from constraints

The document has one finding: the rebase rule's strength is ambiguous, and fixing it needs a decision from you. Everything else is clean, so the rewrite changes only that one line.

## Surfaces audited

- **Frontmatter `description`** (line 3, compact surface): its one trigger rule is marked inline with an imperative sentence.
- **Body** (lines 6–12, long-form surface): all three rules sit in a dedicated `## Rules` section with no context mixed in.

## Findings

**R2 Explicit strength**

- **Location:** line 11, `## Rules`, second item.
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Generally" hedges a preference that names no override condition. A reader cannot tell whether this is a binding default (and if so, when merge is allowed) or a non-binding habit. Any merge can be read as either a violation or a permitted exception, so the rule cannot be checked.
- **Severity:** material.
- **Suggested rewrite:** author decision; the audit does not pick one.
  - **Promoted (mandatory):** "Always rebase rather than merge."
  - **Default with override:** "Prefer rebase over merge unless <condition you supply>." The word "prefer" suggests some binding preference is intended, but the document does not say when merge is acceptable, so only you can fill in the condition.
  - **Demoted (context):** remove it from `## Rules` and state it in a `## Context` section: "Rebase is generally favored over merge in this repo; this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is a trigger rule, marked inline with an imperative, and its trigger is a checkable event.
- **Line 10, "Never force-push to main."** It is mandatory, atomic and checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** It is a mandatory imperative with a single obligation, checkable against branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5).** These do not conflict. One governs how changes are integrated and the other governs pushing to main; preferring rebase does not prescribe a force-push. If a real conflict did arise, "never" already outranks a preference.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings |
|---|---|
| R1 Distinguishability | 0 |
| R2 Explicit strength | 1 |
| R3 Verifiability | 0 |
| R4 Atomic obligations | 0 |
| R5 Reachable precedence | 0 |

| Severity | Findings |
|---|---|
| Material | 1 |
| Minor | 0 |

The document is already well separated: its rules are in a labeled section, there is no narrative context for them to hide in, and two of the three body rules are mandatory, atomic and checkable. The one defect is the hedged rebase rule, which leaves its strength and its exceptions undetermined.

## Rewritten document

Only line 11 changes. Because that change is your decision, there are three versions, one per reading. None of them is inferred by the audit to be your intent.

### Variant A: rebase is mandatory

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always rebase rather than merge.
- Squash fixup commits before opening a pull request.
```

### Variant B: rebase is a default with a stated override

Replace the placeholder with your actual condition before using this version.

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

### Variant C: rebase is non-binding context

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

Rebase is generally favored over merge in this repo; this skill does not require it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```
