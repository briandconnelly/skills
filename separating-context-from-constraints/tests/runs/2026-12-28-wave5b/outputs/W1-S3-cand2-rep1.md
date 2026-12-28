# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter description** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface with a dedicated `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition, so a reader cannot tell whether this is a mandatory rule, a default with exceptions, or nonbinding advice. Nothing in the document says when merge is acceptable, so a merge can be neither confirmed as compliant nor flagged as a violation.
Severity: material.
Suggested rewrite: this is an author decision; the auditor does not select one.
- Promoted (mandatory): "Always rebase instead of merging."
- Demoted (context): remove it from `## Rules` and state it outside the rule section as nonbinding, e.g. "Rebase is favored over merge in this repo; this document does not require it."
- Default (offered because "prefer" indicates some binding preference is intended): "Prefer rebase over merge unless <condition>." The author must supply the override condition; the document does not state one.

## Not flagged

- Line 3, "Use when working with git branches and history in this repo.": a compact surface whose one directive is marked inline by an imperative sentence, which satisfies R1.
- Line 10, "Never force-push to main.": explicit mandatory strength, one obligation, checkable against tool calls and repository state.
- Line 12, "Squash fixup commits before opening a pull request.": imperative, one obligation with one trigger, checkable against the commit history at the time the pull request is opened.
- R1 on the body: all three rules sit in a dedicated labeled section, and that section contains no context or facts.
- R5, line 10 vs. line 11: the rebase preference does not prescribe force-pushing to main, so the two rules do not prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated: its rules live in a dedicated labeled section with no context mixed in, and two of the three are explicit in strength, atomic and checkable. The one defect is the hedged "Generally prefer rebase over merge", whose binding strength and exceptions are undetermined. Fixing it requires an author decision between a mandatory rule, a default with a named override condition, and nonbinding context.
