# Audit: `git-workflow` — separation of context from constraints

The audit found one material finding: the rebase rule on line 11 has ambiguous strength.
Everything else in the document is clean.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3)** is a compact surface.
- **Body (lines 6–12)** is treated as long-form; its three rules sit in a dedicated, labeled `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition.
A reader cannot tell whether this is a binding default (rebase unless a stated exception applies) or a nonbinding statement of taste.
No exception is given, so there is no way to tell a permitted merge from a violation.
Severity: material.
Suggested rewrite: this is an author decision; the alternatives below are labeled and none is selected.

- Promoted (mandatory): "Always rebase instead of merging."
  The author must confirm the scope, for example whether this covers updating a feature branch, integrating into main, or both.
- Default with override (offered because "prefer" suggests some binding preference is intended): "Prefer rebase over merge unless <condition>."
  The author must supply the override condition; the document gives none, and the auditor does not invent one.
- Demoted (context): remove it from `## Rules` and state it outside the rule section, e.g. "This repo's history is mostly rebased rather than merged, but this skill does not enforce either."

## Not flagged

- **Line 3**, "Use when working with git branches and history in this repo.": an imperative trigger statement, marked inline as a compact surface requires (R1).
- **Line 10**, "Never force-push to main.": mandatory strength is explicit, the obligation is single, and it can be checked against tool calls or repository state.
- **Line 12**, "Squash fixup commits before opening a pull request.": one action under one trigger, unhedged, and checkable against the commit history at the time the pull request is opened.
- **R1, rule section purity**: `## Rules` contains only directives; no context or load-bearing facts are mixed in, and no rules are buried elsewhere.
- **R5, lines 10 and 11**: the rebase preference and the force-push ban do not prescribe incompatible outcomes on a realistic input.
  Rebasing a feature branch onto main does not require force-pushing main, so no precedence statement is needed.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated: its rules live in a dedicated labeled section containing nothing but directives, and the frontmatter description marks its trigger imperatively.
The single defect is the hedged rebase rule, whose strength cannot be determined from the text.
It needs an author decision between mandatory, default-with-exception, and nonbinding context before a rewrite can claim to preserve the intended behavior.
The force-push and squash rules are explicit, atomic, and verifiable as written.
