# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (line 3) is a compact surface.
- **Body** (lines 6–12) is a long-form surface with a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "prefer" signals a default, but "Generally" stacks a second hedge on it and no override condition is given. A reader cannot tell whether this is a binding default with unnamed exceptions or a nonbinding tendency, and cannot tell when a merge would be compliant.
Severity: material.
Suggested rewrite: this is an author decision; the document does not say which reading is intended, so none is selected here.
- Promoted (mandatory): "Always rebase instead of merging when integrating changes."
- Demoted (context): remove it from `## Rules` and state it as background, e.g. under `## Context`: "This repo's history is mostly rebased rather than merged; this skill does not require either."
- Default (offered because "prefer" inside `## Rules` indicates a binding preference is intended): "Prefer rebase over merge unless <author-supplied condition>." The author must supply the override condition; the document gives none to draw on.

## Not flagged

- Line 3, "Use when working with git branches and history in this repo." The trigger rule is marked inline with an imperative sentence, which is what a compact surface requires (R1). Its strength is clear and its condition is checkable against the task and repository.
- Line 10, "Never force-push to main." It is explicitly mandatory, a single obligation, and checkable against tool calls and repository state.
- Line 12, "Squash fixup commits before opening a pull request." It is an unhedged imperative with one obligation and one trigger, checkable against commit history at the time the pull request is opened.
- R1, body: all three rules sit in a dedicated labeled section, and that section contains no discretionary context or load-bearing facts. No rules are buried elsewhere.
- R4: no item bundles independently checkable obligations.
- R5, lines 10–11: no precedence finding. The only way the two rules collide is rebasing already-pushed commits on main, and the explicit "Never" against a hedged preference already determines the outcome. If the author promotes line 11 to mandatory, they should scope it so it cannot require a force-push to main.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
The finding carries no secondary rule id, so the per-rule total equals the one finding counted by severity.

The document is structurally well separated: its trigger is an inline imperative in the description, and its body puts all three rules in a dedicated `## Rules` section with no context mixed in. Two of the three rules are explicit in strength, atomic and checkable. The one defect is the doubly hedged "Generally prefer rebase over merge", whose strength and exceptions are unstated; fixing it needs an author decision between a mandatory rule, nonbinding context, or a default with a named override condition.
