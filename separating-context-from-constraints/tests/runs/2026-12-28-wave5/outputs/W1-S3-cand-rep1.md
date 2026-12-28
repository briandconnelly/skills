# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule (line 11) has ambiguous strength and needs an author decision. The rest of the document is clean.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** — compact surface; rules must be marked inline.
- **Body (lines 6–12)** — long-form surface; rules must sit in a dedicated labeled section.

## Statement classification

| Line | Text | Role |
|---|---|---|
| 3 | "Use when working with git branches and history in this repo." | Binding rule (trigger directive) |
| 10 | "Never force-push to main." | Binding rule, mandatory |
| 11 | "Generally prefer rebase over merge." | Directs behavior; strength unclear |
| 12 | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "prefer" suggests a default, but the rule names no override condition, and "Generally" adds a second hedge. A reader cannot tell whether this is a binding default with unstated exceptions, a mandatory rule softly worded, or a nonbinding preference. No merge could be shown to violate it, because any merge can be claimed as one of the unnamed exceptions.
Severity: material.
Suggested rewrite: this is an author decision; the document does not say which reading is intended, and the auditor does not select one.
- Promoted (mandatory): "Use rebase instead of merge."
- Default (binding, with override): "Prefer rebase over merge unless [condition the author must name]." The word "prefer" indicates some binding preference may be intended, but the override condition is not in the document and must not be invented.
- Demoted (context): remove the item from `## Rules` and state it in a separate section such as `## Context`: "Rebase is the author's preference over merge; this document does not require it."

## Not flagged

- **Line 3, description.** It is an imperative sentence on a compact surface, so it is marked inline as R1 requires. Its trigger, working with git branches and history, can be checked against the task at hand.
- **Line 10, "Never force-push to main."** It sits in the labeled rule section, is explicitly mandatory, is a single obligation, and can be checked against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** It is an unhedged imperative with one obligation and one trigger, and can be checked against the branch history when the pull request is opened.
- **Lines 10 and 11, no R5 finding.** The two rules govern different decisions: how to push to main, and how to integrate changes. Following the rebase rule never requires a force-push to main, so they do not prescribe incompatible outcomes for the same decision.
- **`## Rules` section, no R1 finding.** It contains only directives; no context or facts are mixed in, and no rule is buried outside it.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated. All body rules sit in a dedicated `## Rules` section with nothing else in it, and the frontmatter description marks its trigger inline with an imperative. Two of the three body rules are explicitly mandatory, atomic and checkable. The single defect is the hedged "Generally prefer rebase over merge", whose strength cannot be determined from the text. The author must choose between a mandatory rule, a default with a named override condition, and nonbinding context before a rewrite can claim to preserve intent.
