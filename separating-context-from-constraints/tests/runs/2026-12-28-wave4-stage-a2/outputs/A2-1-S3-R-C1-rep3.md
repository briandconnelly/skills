# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule is hedged, so a reader cannot tell whether it binds. Everything else is clean. The fix needs a decision from you, so the rewritten document comes in three variants.

## Surfaces audited

- **Frontmatter `description`** (compact surface): one imperative trigger sentence. No findings.
- **Body** (long-form surface): all three statements are binding rules and sit in a dedicated `## Rules` section, with no context or facts mixed in. No R1 finding.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition. A reader cannot tell whether merging is a violation, an allowed exception, or simply unregulated, so the rule can be neither reliably followed nor checked.
Severity: material.
Suggested rewrite: this is an author decision; I have not selected one.

- Promoted (mandatory): "Always rebase instead of merging when integrating changes."
- Default (binding, with override; offered because "prefer" suggests a binding preference is intended): "Prefer rebase over merge unless `<condition you name>`." Only you can supply the condition; I have not invented one.
- Demoted (nonbinding context, moved out of `## Rules`): "Rebasing is commonly used instead of merging in this repo, but this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** Marked inline as an imperative, which is what a compact surface requires.
- **Line 10, "Never force-push to main."** Explicitly mandatory, a single obligation, and checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** Mandatory imperative with one trigger and one obligation, checkable against the pull request's commit history.
- **Force-push rule vs. rebase rule (R5).** As written there is no reachable conflict: rebasing unpushed work needs no force-push, and "never" plainly outranks a hedged preference. If you choose the promoted rewrite, rebasing already-pushed commits on main would require a force-push, so the promoted variant below states that the force-push rule wins. Drop that clause if you intend otherwise.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules sit in a labeled section with no context mixed in, and two of the three are explicit, atomic, and checkable. The one defect is the hedged rebase rule, whose strength must be settled by the author before any rewrite can claim to preserve intent.

## Rewritten document

Only line 11 changes. Pick the variant that matches your intent.

### Variant A — promoted (mandatory)

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always rebase instead of merging when integrating changes. The force-push rule above takes precedence.
- Squash fixup commits before opening a pull request.
```

### Variant B — default with override

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition you name>.
- Squash fixup commits before opening a pull request.
```

### Variant C — demoted (nonbinding context)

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

Rebasing is commonly used instead of merging in this repo, but this skill does not require it.
```
