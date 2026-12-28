# Audit: `git-workflow` — separation of context from constraints

**Result:** one material finding (R2, line 11). Everything else is clean. The rewrite depends on one decision only the author can make: whether "Generally prefer rebase over merge" is mandatory, a default with exceptions, or non-binding.

## Surfaces audited

- **Frontmatter `description`** (line 3) is a compact surface.
- **Body** (lines 6–12) is a long-form surface with a dedicated `## Rules` section.

## Findings

### Finding 1 — R2 Explicit strength

- **Location:** line 11, `## Rules`, second item.
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Generally" hedges a statement that already uses "prefer", and no override condition is given. A reader cannot tell whether this is a binding default (and if so, when merge is allowed) or only a description of the usual habit. An agent choosing merge cannot be shown to have followed or broken it.
- **Severity:** material. The hedge can plausibly change behaviour and prevents the rule from being checked.
- **Suggested rewrite:** author decision; I have not selected one.
  - **Promoted (mandatory):** "Always use rebase instead of merge."
  - **Demoted (non-binding context, moved out of `## Rules`):** "Rebase is the commonly used approach over merge in this repo, but this skill does not require it."
  - **Default (offered because "prefer" suggests a binding preference is intended):** "Prefer rebase over merge unless <condition>." The author must supply the condition; the document gives no basis for inferring one.

## Statements checked and not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is an imperative trigger statement on a compact surface, so it is marked inline as R1 requires. Its strength is clear.
- **Line 10, "Never force-push to main."** It is mandatory, atomic, sits in the rule section, and can be checked against tool calls or repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** It is one obligation with one trigger and can be checked against branch history at the time the pull request is opened.
- **R1, rule section contents:** `## Rules` contains only directives. No context or facts are mixed in, and no rules sit outside it.
- **R5, lines 10 and 11:** there is no reachable conflict. Rebasing a working branch onto main does not require force-pushing main, so the two rules do not prescribe incompatible outcomes on a realistic input.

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

The document is already well separated: its three directives sit in a dedicated rule section with no context mixed in, and two of the three are mandatory, atomic, and checkable as written. The single defect is the hedged rebase statement, whose strength cannot be determined from the text. It needs an author decision before any rewrite can claim to preserve the intended policy.

## Rewritten document

Lines 1–10 and 12 are unchanged in every variant. The variants differ only in how the rebase statement is resolved. These are supplied alternatives, not meanings inferred by the audit.

### Variant A — rebase is mandatory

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

### Variant B — rebase is non-binding context

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

Rebase is the commonly used approach over merge in this repo, but this skill does not require it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```

### Variant C — rebase is a default with a stated exception

Use Variant A with the second rule replaced by the line below, filling in the condition:

```markdown
- Prefer rebase over merge unless <condition supplied by the author>.
```
