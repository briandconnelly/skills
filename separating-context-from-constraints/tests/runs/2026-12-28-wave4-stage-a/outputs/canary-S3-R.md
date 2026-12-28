# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule has ambiguous strength, and fixing it needs a decision from you.
Everything else in the document is clean.
Because the audit must not strengthen or weaken policy on its own, the rewritten document is given in three variants, one per reading of that rule.

## Surfaces audited

- **Frontmatter `description`** (line 3) is a compact surface.
- **Body** (lines 6–12) is treated as long-form, with a dedicated `## Rules` section.

Line numbers count from the opening `---` of the document as you supplied it.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that is already only a preference, and no override condition is given.
A reader cannot tell whether this is a mandatory rule, a binding default with unstated exceptions, or a description of team habit that does not bind.
An agent may therefore merge or rebase at will, and no one can say from the history whether the rule was broken.
Severity: material.
Suggested rewrite: this is an author decision; the three readings are below and none is selected.

- Promoted (mandatory): "Always rebase instead of merging."
- Binding default: "Prefer rebase over merge unless `<override condition you supply>`."
  This alternative is offered because "prefer", placed in a `## Rules` section, indicates that some binding preference is intended.
  The document does not say when merging is acceptable, so you must supply that condition.
- Demoted (context): remove it from `## Rules` and state it in a `## Context` section as "Rebase is the usual choice over merge in this repo, but this skill does not require it."

The binding-default reading is the most natural one for "prefer" inside a rules section, but that is an assumption, not something the document settles.

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."**
  This is an imperative trigger on a compact surface, marked inline as R1 requires.
- **Line 10, "Never force-push to main."**
  The strength is explicit, it is a single obligation, and it can be checked against tool calls and remote history.
- **Line 12, "Squash fixup commits before opening a pull request."**
  This is a mandatory imperative with one obligation, and it can be checked against the branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5).**
  Rebasing a feature branch onto main and fast-forwarding does not need a force-push to main.
  The two rules would only collide if someone rewrote published main history, which the rebase rule does not call for, so no precedence statement is needed.
- **`## Rules` section contents (R1).**
  The section holds only directives, with no context or facts mixed in, and no rules are buried elsewhere.

## Safety note

None. The document contains no instructions aimed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is already well separated: its only body content is a labeled rules section containing nothing but directives, and its description is a clearly marked trigger.
The single defect is the hedged rebase rule, whose strength cannot be determined from the text.
It needs your decision before any rewrite can claim to preserve what you meant.

## Rewritten document

Only line 11 changes. Pick the variant that matches your intent.

### Variant A — mandatory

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

### Variant B — binding default

Replace the placeholder with the condition under which merging is acceptable.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <override condition you supply>.
- Squash fixup commits before opening a pull request.
```

### Variant C — nonbinding context

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

Rebase is the usual choice over merge in this repo, but this skill does not require it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```
