# Audit: `git-workflow` — separation of context from constraints

**Outcome: clean — no findings.**
The rewritten document is identical to the original.

## Surfaces audited

| Surface | Class | Result |
|---|---|---|
| Frontmatter `description` | Compact (single inline field) | Clean |
| Body (`# git-workflow` / `## Rules`) | Long-form with a dedicated labeled rule section | Clean |

## Statement classification

| # | Statement | Role | Strength |
|---|---|---|---|
| 1 | "Use when working with git branches and history in this repo." | Binding rule (invocation trigger) | Imperative, marked inline |
| 2 | "Never force-push to main." | Binding rule | Mandatory (never) |
| 3 | "Generally prefer rebase over merge." | Binding rule | Defeasible default (prefer) |
| 4 | "Squash fixup commits before opening a pull request." | Binding rule | Mandatory (imperative) |

The document contains no load-bearing facts and no discretionary context, so nothing is misplaced in either direction.

## Findings

None.

## Not flagged (false-positive guards)

- **"Generally prefer rebase over merge." (R2).**
  "Prefer" marks this as a default rather than a mandate, and the skill treats defaults as binding rules, not failed constraints.
  "Generally" restates that defeasibility; it does not leave the reader unable to tell whether the statement binds.
  The rule names no override conditions.
  Adding them would be new policy for the author to write, not a separation fix, so the rewrite leaves the sentence untouched.
- **"Never force-push to main." versus "Generally prefer rebase over merge." (R5).**
  Rebasing a branch that has already been pushed to main would need a force-push, so the two can meet on a realistic input.
  The document already settles it: one rule is an absolute "never" and the other is a default, so the prohibition wins.
- **"Squash fixup commits before opening a pull request." (R3, R4).**
  This is one obligation with one trigger, and it can be checked against the branch history at the time the pull request is opened.
- **"Never force-push to main." (R3).**
  It can be checked against tool calls and repository state.
- **Frontmatter description (R1).**
  It is a compact surface whose one directive is an imperative sentence, which is the correct inline marking.
- **`## Rules` section (R1).**
  It holds only rules: no rationale, history or facts are mixed in, and every item can fail.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 0, minor 0.
Safety notes: none; the document contains no instructions aimed at the auditor.

The document separates constraints from context cleanly, largely because it has no context to mix in.
Its three body rules sit in a dedicated labeled section, each states one obligation, each can be checked against tool calls or repository state, and each signals its strength: two are mandatory and one is a default.
The only reachable interaction, rebase preference against the force-push ban, is settled by the rules' own strengths.
This audit covers only the context/constraints axis; it does not assess whether the rule set is complete or how it fits with any parent instruction layers.

## Rewritten document

No changes are needed, so the document is reproduced as written.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Generally prefer rebase over merge.
- Squash fixup commits before opening a pull request.
```
