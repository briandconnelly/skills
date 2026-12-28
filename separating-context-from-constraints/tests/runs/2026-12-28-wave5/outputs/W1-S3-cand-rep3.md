# Audit: `git-workflow` — separation of context from constraints

## Surfaces

The target carries two instruction-bearing surfaces, classified separately.

- **Frontmatter description** (line 3) — compact surface.
- **Body** (lines 6-12) — long-form surface with a dedicated labeled `## Rules` section.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 3 | "Use when working with git branches and history in this repo." | Binding rule (trigger) |
| 10 | "Never force-push to main." | Binding rule (mandatory) |
| 11 | "Generally prefer rebase over merge." | Binding rule, strength ambiguous |
| 12 | "Squash fixup commits before opening a pull request." | Binding rule (mandatory) |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "prefer" signals a default, but "Generally" hedges it and no override condition is named. A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or a nonbinding observation, so they cannot tell when choosing merge is a violation.
Severity: material.
Suggested rewrite: this is an author decision; the alternatives below are labeled and none is selected.
- Promoted (mandatory): "Use rebase instead of merge."
- Default (offered because "prefer" indicates some binding preference is intended): "Prefer rebase over merge unless \<condition the author names\>." The target states no override condition, so the author must supply it.
- Demoted (context): remove the item from `## Rules` and state it in a context section, e.g. "Rebasing rather than merging is optional; this skill does not enforce it."

## Not flagged

- **Line 3, frontmatter description.** A compact surface whose single rule is marked inline with an imperative sentence (R1). Its trigger can be checked against tool calls (R3).
- **Line 10, "Never force-push to main."** Explicit mandatory strength, one obligation, checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** An unhedged imperative, so it reads as mandatory. It is one obligation with one trigger (R4) and is checkable against the branch history when the pull request is opened (R3).
- **`## Rules` section.** It contains only directives; no context or facts are mixed in, and no rule is buried outside it (R1).
- **Lines 10 and 11, R5.** The force-push ban and the rebase preference govern different decisions: how to integrate changes versus what may be pushed to main. Rebasing does not require force-pushing to main, so there is no reachable conflict and no precedence statement is needed.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated: every binding rule sits in a dedicated `## Rules` section or is marked imperatively in the compact description, the rule section holds no context, and the rules are atomic, checkable and free of reachable conflicts. The one defect is the hedged strength of "Generally prefer rebase over merge", which needs an author decision between a mandatory rule, a default with a named override condition, and nonbinding context before a definitive rewrite can claim to preserve intent.
