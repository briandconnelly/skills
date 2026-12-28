# Audit: `git-workflow` — separation of context from constraints

## Surfaces

The target carries two instruction-bearing surfaces, classified separately:

- **Frontmatter description** (line 3) — compact surface.
- **Body** (lines 6–12) — long-form surface with a dedicated `## Rules` section.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 3 | "Use when working with git branches and history in this repo." | Binding rule (invocation trigger) |
| 10 | "Never force-push to main." | Binding rule, mandatory |
| 11 | "Generally prefer rebase over merge." | Binding rule, strength ambiguous |
| 12 | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "prefer" suggests a default, but the rule names no override condition, and "Generally" adds a second hedge on top of it. A reader cannot tell whether this is a mandatory rule stated softly, a default with unstated exceptions, or a non-binding style note. Since any merge can be excused as one of the unnamed exceptions, the rule also cannot be checked as followed or violated.
Severity: material.
Suggested rewrite: this is an author decision; the alternatives below are labeled and none is selected.
- Promoted (mandatory): "Always rebase instead of merging."
- Default with override (offered because "prefer" indicates some binding preference is intended): "Prefer rebase over merge unless <condition the author names>." The author must supply the override condition; the document gives no basis for inferring it.
- Demoted (context): remove the item from `## Rules` and state it in a separate section such as `## Context`: "Rebase is the usual way history is integrated in this repo; this document does not require it."

## Not flagged

- **Line 3, frontmatter description.** A compact surface whose single statement is an imperative trigger, which is the inline marking R1 requires for compact surfaces. "Working with git branches and history in this repo" names a checkable state.
- **Line 10, "Never force-push to main."** Explicit mandatory strength, a single obligation, and checkable against tool calls or repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** An unhedged imperative with one obligation and one trigger, checkable against the branch history when the pull request is opened.
- **`## Rules` section as a whole (R1).** The body's rules sit in a dedicated labeled section that contains only directives.
- **Lines 10 and 11 (R5).** Rebasing already-pushed history on main would require a force-push, but the document as written resolves that: line 10 is mandatory and line 11 is at most a preference, so the prohibition governs. If the author chooses the promoted rewrite for line 11, they should scope it so it does not prescribe rewriting main.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1 (R2), minor 0.
The single finding carries no secondary rule id, so the per-rule total equals the one finding counted by severity.

The document is structurally well separated: its compact description is an imperative trigger, its body rules sit in a dedicated `## Rules` section with no context mixed in, and two of its three rules are mandatory, atomic and checkable. The one defect is the doubly hedged "Generally prefer rebase over merge", which does not say whether it binds or under what conditions it yields. That finding needs an author decision among the mandatory, default-with-override and non-binding readings before a rewrite can claim to preserve the intended behavior.
