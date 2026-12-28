# Audit: `git-workflow` — separation of context from constraints

**Result: clean — no findings.** The rewritten document is the original, unchanged.

## Surfaces and classification

The target has two instruction-bearing surfaces, classified separately.

| Surface | Type | Statement | Role |
|---|---|---|---|
| Frontmatter `description` | compact | "Use when working with git branches and history in this repo." | Binding rule (trigger), marked inline by an imperative sentence |
| Body, `## Rules` | long-form, dedicated labeled section | "Never force-push to main." | Binding rule, mandatory |
| Body, `## Rules` | same | "Generally prefer rebase over merge." | Binding rule, default |
| Body, `## Rules` | same | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context, so nothing is misplaced in either direction.

## Rule-by-rule check

- **R1 Distinguishability: pass.** The description marks its rule inline with an imperative, as a compact surface should. The body puts all of its rules in a labeled `## Rules` section, and that section holds nothing but rules.
- **R2 Explicit strength: pass.** "Never" is mandatory. "Squash … before opening a pull request" is an unhedged imperative. "Generally prefer rebase over merge" is the one judgment call; see below.
- **R3 Verifiability: pass.** All three obligations can be checked against tool calls or repository state: whether a force-push to main occurred, whether branches were integrated by rebase or by merge commit, and whether `fixup!` commits remain when a pull request is opened.
- **R4 Atomic obligations: pass.** Each list item states one obligation.
- **R5 Reachable precedence: pass.** No two rules prescribe incompatible outcomes for the same decision. Rebasing or squashing already-pushed history on main would need a force-push, but the rebase rule is a default and yields to the mandatory "Never"; squashing happens on the feature branch before a pull request, not on main.

## Not flagged: "Generally prefer rebase over merge."

This statement was considered under R2 and not reported. "Generally" is a hedge word, but R2 only makes a finding of a hedge that leaves the reader unable to tell whether the statement binds. Here "prefer X over Y" is an imperative default: the agent should rebase unless it has a reason not to. "Generally" restates that the rule is defeasible; it does not turn it into an observation.

The rule does not name the conditions under which merge is acceptable. Adding them would mean inventing policy, so I did not. If you have specific exceptions in mind (for example, shared branches other people have pulled), stating them as "Prefer rebase over merge unless …" would be an author addition, not a correction of a defect.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 0, minor 0.

The document is short and already well separated. Its trigger is stated inline in the description, its three rules sit in a dedicated section with no context mixed in, each rule has a discernible strength, each is checkable against git history or tool traces, and none conflict. No changes are required.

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
