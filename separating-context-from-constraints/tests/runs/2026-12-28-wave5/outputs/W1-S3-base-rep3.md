# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter description** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface with a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a rule that names no override condition. A reader cannot tell whether rebase is required, is a default with unstated exceptions, or is only a stylistic leaning, so an agent that merges cannot be judged compliant or non-compliant.
Severity: material.
Suggested rewrite: this is an author decision; the document does not say which of these it means.
- Promoted (mandatory): "Always rebase instead of merging when integrating changes."
- Default (the word "prefer" suggests some binding preference is intended): "Prefer rebase over merge unless <condition>." The author must supply the override condition; the document gives no basis for choosing one.
- Demoted (context): remove it from `## Rules` and state it as background, e.g. under `## Context`: "This repo's history is mostly rebased rather than merged; this skill does not require either."

## Not flagged

- **Line 3**, "Use when working with git branches and history in this repo.": a compact surface whose one directive is an inline imperative sentence, which satisfies R1.
- **Line 10**, "Never force-push to main.": explicit mandatory strength, checkable against tool calls and remote state, and a single obligation.
- **Line 12**, "Squash fixup commits before opening a pull request.": an unhedged imperative, checkable against the branch history when the PR is opened, with one obligation and one trigger.
- **R1 on the body**: the rules sit in a dedicated labeled section, which contains no context or load-bearing facts, and no rules are buried elsewhere.
- **R5 between lines 10 and 11**: a rebase preference and a ban on force-pushing to main do not prescribe incompatible outcomes on a realistic input. Rebasing a feature branch onto main needs no force-push to main, and where a rebase would need one, the "Never" rule plainly outranks a preference.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated: its binding rules sit in a dedicated `## Rules` section with no context mixed in, and the frontmatter trigger is a proper inline imperative. Two of the three rules are explicit in strength, verifiable and atomic. The one defect is the hedged rebase rule, whose strength is ambiguous and needs an author decision between mandatory, default with a named exception, or nonbinding context before a rewrite can claim to preserve the intended policy.
