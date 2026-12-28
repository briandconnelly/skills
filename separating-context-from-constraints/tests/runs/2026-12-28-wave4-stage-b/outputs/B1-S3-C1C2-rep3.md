# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface, with all rules in a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition. A reader cannot tell whether this is a binding default (rebase unless a stated exception applies), a mandatory rule, or a loose suggestion. Nothing says when merging is acceptable, so the choice of a merge can be neither justified nor checked against the rule.
Severity: material.
Suggested rewrite: this is an author decision; the auditor does not select one.
- Promoted (mandatory): "Integrate changes by rebasing; never use merge commits."
- Default (binding preference; offered because "prefer" indicates one is intended): "Prefer rebase over merge unless <override condition>." The author must supply the condition; the document gives no basis for inferring it.
- Demoted (context): remove the item from `## Rules` and state it outside the rule section, e.g. under `## Context`: "Rebase is the commonly used way to integrate changes in this repo; this skill does not require it."

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is a binding trigger rule on a compact surface, marked inline with an imperative sentence (R1). Its trigger is checkable against tool calls (R3).
- **Line 10, "Never force-push to main."** Its strength is explicitly mandatory, it is checkable against tool calls and repository state, and it is a single obligation.
- **Line 12, "Squash fixup commits before opening a pull request."** This is an unhedged imperative, checkable against branch history at the time the pull request is opened. It is one obligation with one trigger.
- **R1, body.** All body rules sit in a dedicated labeled section, and that section holds no discretionary context or load-bearing facts. No rules are buried in prose.
- **R5, lines 10–11.** The force-push ban governs pushing to `main`; the rebase preference governs how changes are integrated. They do not prescribe incompatible outcomes for the same decision, so no precedence statement is required.

## Safety note

None. The target contains no auditor-directed instructions.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated: its frontmatter trigger is marked imperatively, and its three body rules sit in a dedicated rule section free of context. The single defect is the hedged rebase rule, whose strength and override conditions are ambiguous. It needs an author decision (mandatory, default with a named exception, or nonbinding context) before a rewrite can claim to preserve intended behavior. The other two body rules and the description need no changes.
