# Audit: `git-workflow` — separation of context from constraints

**Outcome:** one material finding (R2), on line 10. The rest of the document is clean. The finding needs a decision from you, so the rewritten document comes in three variants, one per reading.

## Findings

### Finding 1 — R2 Explicit strength

- **Location:** line 10, `## Rules`, second item.
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Prefer" signals a default, but "Generally" hedges it a second time and no override condition is given. A reader cannot tell whether this is a binding default (and if so, when merging is allowed) or a non-binding description of habit. As written, any merge can be defended as one of the unstated exceptions.
- **Severity:** material.
- **Suggested rewrite:** this is an author decision; I have not chosen between the alternatives.
  - **Promoted (mandatory):** "Always rebase instead of merging."
  - **Binding default:** "Prefer rebase over merge unless <override condition>." The document gives no hint of what the exception is, so you must supply it.
  - **Demoted (context):** remove the item from `## Rules` and state it in a context section: "Rebase is commonly used instead of merge in this repo, but this skill does not require it."

## Not flagged

- **Line 3, frontmatter description:** "Use when working with git branches and history in this repo." This is a compact surface, and its one instruction is an imperative trigger sentence, which is how a compact surface should mark a rule.
- **Line 9:** "Never force-push to main." It is mandatory, atomic, and checkable against tool calls and repository state.
- **Line 11:** "Squash fixup commits before opening a pull request." It is a mandatory imperative with one trigger and one obligation, checkable against the branch history when the pull request is opened.
- **Lines 9 and 10 as a pair (R5):** no precedence finding. Preferring rebase does not prescribe rewriting the published history of main, so the two rules do not demand incompatible outcomes for the same decision. If you choose the promoted rewrite, state the scope (for example, rebasing feature branches) so that stays true.
- **Structure (R1):** the body puts all its rules in a dedicated labeled section, and that section contains no context or facts.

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

The document is already well separated: every rule sits in a labeled rules section, nothing else is mixed in, and two of the three rules are mandatory, atomic, and checkable. The only defect is the doubly hedged rebase item, whose strength and exceptions a reader cannot determine. Fixing it requires your decision; the audit cannot settle it without strengthening or weakening your policy.

## Rewritten document

Only line 10 changes. Pick the variant that matches your intent.

### Variant A — rebase is mandatory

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

### Variant B — rebase is a binding default

Replace the placeholder with your actual exception before using this variant.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <override condition — author to supply>.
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

Rebase is commonly used instead of merge in this repo, but this skill does not require it.
```
