# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (line 3): compact surface; rules must be marked inline.
- **Body** (lines 6–12): its rules sit in a dedicated, labeled `## Rules` section.

Line numbers refer to the target document as supplied, with the opening `---` as line 1.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 3 | "Use when working with git branches and history in this repo." | Binding rule (activation trigger), marked inline as an imperative |
| 10 | "Never force-push to main." | Binding rule, mandatory |
| 11 | "Generally prefer rebase over merge." | Directs behavior, but strength is ambiguous |
| 12 | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that is already only a preference, and no override condition is given. A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or a nonbinding inclination, so the agent cannot know when merging is a violation and an auditor cannot check it.
Severity: material.
Suggested rewrite: this is an author decision; the auditor does not select one.
- Promoted (mandatory): keep it in `## Rules` as "Rebase instead of merging."
- Demoted (context): remove it from `## Rules` and state it outside the rule section, e.g. under `## Context`: "Rebase is preferred over merge in this repo, but this skill does not require it."
- Default with override (offered because the word "prefer" indicates some binding preference may be intended): "Prefer rebase over merge unless [condition the author must name]." The target states no exception, so the author must supply the condition; the auditor cannot invent one.

## Not flagged

- **Line 3, the description.** It is an imperative on a compact surface, so it is marked inline as R1 requires. Its trigger (working with git branches and history) is checkable against the task and tool calls.
- **Line 10, "Never force-push to main."** Explicitly mandatory, a single obligation, and checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** One action under one trigger, so it is a single unit under R4. It is checkable against branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5).** The rebase preference and the force-push ban do not prescribe incompatible outcomes for the same decision. Rebasing a working branch does not require force-pushing `main`, so a conflict is speculative rather than reachable.
- **The `## Rules` section (R1).** It contains only directives, with no discretionary context or load-bearing facts mixed in.
- **No context section.** The document makes no context statements, so there is nothing to misplace. Whether it should include rationale is outside this audit.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1 (R2), minor 0.

The document is structurally well separated: its rules sit in a dedicated labeled section, that section holds only directives, and two of the three body rules are explicitly mandatory, atomic and checkable. The one defect is line 11, where "Generally prefer" leaves it unclear whether the rebase-over-merge statement binds, and under what conditions merging is acceptable. Fixing it needs an author decision between a mandatory rule, nonbinding context, or a default with a named override condition.
