# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule (line 11) has ambiguous strength, and fixing it needs a decision from you.
Everything else is clean, so the rewrite changes only that one line.

## Surfaces

- **Frontmatter `description`** (line 3) is a compact surface.
- **Body** (lines 6–12) is a long-form surface with a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that names no override condition. A reader cannot tell whether this is a binding default (and if so, when a merge is allowed) or a nonbinding team tendency. Any merge can be excused as one of the unstated exceptions, so the rule cannot be checked against repository history.
Severity: material.
Suggested rewrite: this is an author decision; I have not picked one, because each option changes policy in a different direction.

- **Promoted (mandatory):** "Always integrate changes by rebasing; never create merge commits."
- **Demoted (context):** remove it from `## Rules` and state it under `## Context`: "The team tends to favor rebase over merge, but this skill does not require it."
- **Binding default:** "Prefer rebase over merge unless <override condition>." The word "prefer" and the placement under `## Rules` suggest some binding preference is intended, so this is offered as a third option. You must supply the condition; the document does not say when merging is acceptable.

## Not flagged

- **Line 3, description:** "Use when working with git branches and history in this repo." It is a single imperative sentence on a compact surface, which is how rules there should be marked.
- **Line 10:** "Never force-push to main." It is mandatory, atomic, and checkable against tool calls and remote state.
- **Line 12:** "Squash fixup commits before opening a pull request." It is an unhedged imperative with one obligation and one trigger, checkable against branch history when the pull request is opened.
- **Rule section contents:** the `## Rules` section holds no rationale, background or facts.
- **Precedence (R5):** no reachable conflict. Rebasing and squashing rewrite history on feature branches, and nothing in the document prescribes rewriting `main`, so neither collides with the force-push ban.

## Safety note

None. The document contains no instructions aimed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is already well separated: its rules sit in a dedicated labeled section with no context mixed in, and two of the three are explicit, atomic and checkable. The single defect is the hedged rebase rule, whose strength and exceptions are undetermined. It needs your decision before a rewrite can claim to preserve what you meant.

## Rewritten document

Only line 11 changes. The version below uses the binding-default option with a placeholder for you to fill in; this is a supplied assumption, not a meaning the audit inferred.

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

If you choose **promoted** instead, replace the second rule with:

```markdown
- Always integrate changes by rebasing; never create merge commits.
```

If you choose **demoted**, delete the second rule and add this section above `## Rules`:

```markdown
## Context

The team tends to favor rebase over merge, but this skill does not require it.
```
