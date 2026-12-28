# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface with a dedicated `## Rules` section.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 3 | "Use when working with git branches and history in this repo." | Binding rule (trigger) |
| 10 | "Never force-push to main." | Binding rule, mandatory |
| 11 | "Generally prefer rebase over merge." | Binding rule, strength ambiguous |
| 12 | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context.

## Findings

### Finding 1

- **Rule id:** R2 Explicit strength
- **Location:** line 11, `## Rules`, second item
- **Quoted text:** "Generally prefer rebase over merge."
- **Why it fails:** "Generally" stacked on "prefer" hedges the strength, and no override condition is given. A reader cannot tell whether this is a mandatory rule, a default with exceptions, or a nonbinding style note. Because the exception is unnamed, no merge can be judged a violation.
- **Severity:** Material
- **Suggested rewrite:** author decision; the auditor does not select one.
  - **Promoted (mandatory):** "Always rebase instead of merging."
  - **Demoted (context):** remove the item from `## Rules` and place it in a context section, e.g. `## Context`: "Rebase is the usual way of integrating changes in this repo; this document does not require it."
  - **Default (offered because "prefer" indicates a binding preference is intended):** "Prefer rebase over merge unless <condition>." The author must supply the override condition; the document does not state one.

## Not flagged

- **Line 3, frontmatter description:** a compact surface whose single rule is marked inline as an imperative sentence (R1). Its trigger is checkable against the task and tool calls (R3).
- **Line 10, "Never force-push to main.":** mandatory strength is explicit, the rule is checkable against tool calls and repository state, and it is a single obligation.
- **Line 12, "Squash fixup commits before opening a pull request.":** an unhedged imperative, checkable against the branch history at the time the pull request is opened, with one obligation and one trigger.
- **R1, body:** all body rules sit in a dedicated labeled `## Rules` section, and that section contains no context or facts.
- **R4:** no item bundles independently checkable obligations.
- **R5, lines 10–11:** the rebase preference and the force-push ban do not prescribe incompatible outcomes for the same decision. One governs how changes are integrated, the other forbids one push operation on one branch, and both can be satisfied together. No precedence statement is required.

## Safety note

None. The document contains no auditor-directed instructions.

## Summary

**Counts per rule:** R1 0, R2 1, R3 0, R4 0, R5 0.

**Counts per severity:** Material 1, Minor 0.

**Overall assessment:** The document is structurally well separated: its rules sit in a dedicated labeled section with no context mixed in, its frontmatter trigger is an inline imperative, and two of the three body rules are explicit in strength, atomic and checkable. The one defect is the hedged rebase rule, whose strength the reader cannot determine. It needs an author decision between a mandatory rule, a default with a named override condition, and nonbinding context before a rewrite can claim to preserve the intended behavior.
