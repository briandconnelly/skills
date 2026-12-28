# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface with a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition. A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or a description of team habit, so they cannot tell when choosing merge is a violation.
Severity: material.
Suggested rewrite: this is an author decision; no alternative is selected here.
- Promoted (mandatory): "Use rebase, not merge, to integrate changes."
- Demoted (context, moved out of `## Rules`): "The team usually rebases rather than merges, but this skill does not require it."
- Default (offered because "prefer" suggests a binding preference is intended): "Prefer rebase over merge unless <condition>." The author must supply the override condition; the document gives none, and the auditor does not invent one.

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is a compact surface whose one directive is marked inline as an imperative sentence, which satisfies R1.
- **Line 10, "Never force-push to main."** It sits in the rules section, is explicitly mandatory, is checkable against tool calls and repository state, and is a single obligation.
- **Line 12, "Squash fixup commits before opening a pull request."** It is a bare imperative (mandatory), is checkable against commit history at the time the pull request is opened, and is one obligation with one trigger.
- **R1 on the body.** All body rules are in a labeled `## Rules` section, which contains no context or load-bearing facts. No rules are buried elsewhere.
- **R5.** No two rules prescribe incompatible outcomes for the same decision. Preferring rebase does not require force-pushing to main, and squashing fixups is compatible with rebasing.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally sound: its rules are in a dedicated section free of context, and two of the three are explicit, atomic and verifiable. The one defect is the hedged "Generally prefer rebase over merge", whose strength is ambiguous. The author must decide whether it is mandatory, a default with a named override condition, or nonbinding context before it can be rewritten without changing policy.
