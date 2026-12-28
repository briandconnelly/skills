# Audit: `git-workflow` — separation of context from constraints

**Outcome: clean — no findings.** The rewritten document is the original, unchanged.

## Surfaces audited

| Surface | Class | Result |
|---|---|---|
| Frontmatter `description` | Compact (single inline field) | Clean |
| Body (`# git-workflow` / `## Rules`) | Long-form | Clean |

## Statement classification

| Location | Statement | Role |
|---|---|---|
| Frontmatter `description` | "Use when working with git branches and history in this repo." | Binding rule (trigger), marked inline with an imperative |
| `## Rules`, item 1 | "Never force-push to main." | Binding rule, mandatory |
| `## Rules`, item 2 | "Generally prefer rebase over merge." | Binding rule, default |
| `## Rules`, item 3 | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context, so nothing is misplaced in either direction.

## Findings

None.

## Not flagged (false-positive guards)

- **`## Rules`, item 2 — "Generally prefer rebase over merge." (R2, R3).**
  "Generally" is a hedge word, but R2 flags a hedge only when the reader cannot tell whether the statement binds.
  Here "prefer X over Y" is a default, and defaults are binding rules; "generally" restates that it is defeasible rather than casting doubt on it.
  The obligation is checkable against repository history (rebase versus merge commits), so R3 is satisfied.
  The item does not name its override conditions.
  The audit does not supply any, because inventing an "unless …" clause would change policy; the author may add one.
- **`## Rules`, items 1 and 2 — force-push ban versus rebase default (R5).**
  These do not prescribe incompatible outcomes for the same decision.
  Rebasing does not require force-pushing to main, and where it would, the default yields to the mandatory "never" by its own defeasibility.
  No precedence statement is needed.
- **`## Rules`, item 3 — "Squash fixup commits before opening a pull request." (R4).**
  This is one obligation with one trigger, not a compound rule.
- **Frontmatter `description` (R1).**
  A compact surface marks its rules inline; the imperative "Use when …" does that.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 0, minor 0.
Safety notes: none.

Every binding rule sits in a dedicated, labeled `## Rules` section that holds nothing but rules, and the frontmatter trigger is marked with an imperative.
Each rule signals its strength (two mandatory, one default), each is checkable against repository state or history, each states a single obligation, and no two can conflict on a realistic input.
The only optional improvement, outside this audit's findings, is for the author to name when merge is acceptable in item 2.

## Rewritten document

Unchanged from the original, since there are no findings to apply.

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
