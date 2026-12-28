# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule (line 11) has ambiguous strength, and fixing it needs a decision from you.
Everything else is clean, so the rewrite below changes only that line.

## Surfaces audited

| Surface | Class | Result |
|---|---|---|
| Frontmatter `description` (line 3) | Compact | Clean |
| Body (lines 6–12) | Long-form | One finding |

The document contains only binding rules: one trigger rule in the description and three rules in the body.
It has no load-bearing facts and no discretionary context, so nothing is misplaced.

## Findings

### Finding 1 — R2 Explicit strength

- **Rule id:** R2
- **Location:** line 11, under `## Rules`
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Prefer" signals a default, but "generally" hedges it without naming when the default gives way.
  A reader cannot tell whether merging is a violation, an allowed exception, or simply a discouraged option.
- **Severity:** Material — an agent could merge or rebase in the same situation and justify either from this text.
- **Suggested rewrite:** author decision; the three readings below are labeled alternatives and I have not selected one.
  - **Promoted (mandatory):** "Always rebase instead of merging."
  - **Default with override (included because "prefer" indicates some binding preference is intended):** "Prefer rebase over merge unless `<condition you name>`."
    The document does not say what the exception is, so you must supply it.
  - **Demoted (nonbinding context, moved out of `## Rules`):** "Rebase is commonly used instead of merge in this repo, but this skill does not enforce it."

## Checked and not flagged

- **Line 3, "Use when working with git branches and history in this repo."** — a compact surface with its rule stated as an inline imperative; the trigger is checkable against the task at hand.
- **Line 10, "Never force-push to main."** — explicitly mandatory, a single obligation, checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** — an unhedged imperative, a single obligation, checkable against the branch history at the time the pull request is opened.
- **Lines 10 and 11 as a pair (R5)** — no reachable conflict: preferring rebase and banning force-pushes to main do not prescribe incompatible outcomes for the same decision.
- **R1 for the body** — the rules sit in a dedicated labeled section that contains no context.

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

Safety notes: none — the document contains no instructions aimed at the auditor.

Overall, the document is already well separated: its rules live in a labeled section, each is atomic, and two of the three state their strength plainly.
The single defect is the hedged rebase rule, which leaves an agent unable to tell whether merging is ever acceptable.
A definitive rewrite cannot claim to preserve your intent until you choose among the three readings.

## Rewritten document

Only line 11 changes.
Each version below applies one of the three alternatives; these are supplied assumptions, not meanings inferred by the audit.

### Option A — rebase is mandatory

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

### Option B — rebase is a default with a named exception

Replace `<condition>` with the case where merging is allowed; the document is not usable until you do.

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

### Option C — rebase is nonbinding context

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

Rebase is commonly used instead of merge in this repo, but this skill does not enforce it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```
