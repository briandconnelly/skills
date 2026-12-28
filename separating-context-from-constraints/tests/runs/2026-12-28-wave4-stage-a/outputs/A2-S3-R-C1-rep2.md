# Audit: `git-workflow` — separation of context from constraints

**Result: clean — no findings.** The rewritten document is the original, unchanged.

## Surfaces and classification

The target has two instruction-bearing surfaces, classified separately.

| Surface | Type | Statement | Role |
|---|---|---|---|
| Frontmatter `description` | Compact | "Use when working with git branches and history in this repo." | Binding rule (trigger), marked inline with an imperative |
| Body, `## Rules` | Long-form | "Never force-push to main." | Binding rule, mandatory |
| Body, `## Rules` | Long-form | "Generally prefer rebase over merge." | Binding rule, default |
| Body, `## Rules` | Long-form | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context.

## Findings

None.

## Checked and not flagged

- **R1 Distinguishability.** Every body rule sits in a dedicated, labeled `## Rules` section, and that section holds nothing but rules. The description is a compact surface and states its trigger as an inline imperative.
- **R2 Explicit strength — "Generally prefer rebase over merge."** This is the one statement that looks like a hedge, and I did not flag it.
  - "Prefer" is the marker of a binding default, so a reader can tell that the statement binds and that it is not mandatory.
  - "Generally" repeats the same default strength rather than obscuring it. This differs from "generally try to", where nothing says whether the statement binds at all.
  - The override conditions are not named. Adding them would mean inventing policy, so the audit does not do it. If you have specific cases in mind where merge is correct, you could state them as "Prefer rebase over merge unless …"; that is optional and not a defect.
- **R2, other rules.** "Never" is explicitly mandatory. "Squash … before opening a pull request" is an unhedged imperative.
- **R3 Verifiability.** All three obligations can be checked against repository state or tool calls: force-pushes to `main`, merge commits versus linear history, and `fixup!` commits present when a pull request is opened.
- **R4 Atomic obligations.** Each list item carries one obligation.
- **R5 Reachable precedence.** Rebasing already-pushed `main` would require a force-push, so the rebase default and the force-push ban touch the same situation. They do not prescribe incompatible outcomes: the rebase rule is a default and yields to the mandatory "never" by its own stated strength. No explicit precedence is needed.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 0, minor 0.

The document already separates constraints from context. Its rules are in a labeled section with nothing else in it, each rule signals its strength, each is checkable against repository state, and each states a single obligation. The only judgement call was "Generally prefer rebase over merge", which reads as a clear default rather than an ambiguous hedge. No rewrite is needed to preserve or clarify the intended behaviour.

## Rewritten document

Unchanged from the original, since no finding requires an edit.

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
