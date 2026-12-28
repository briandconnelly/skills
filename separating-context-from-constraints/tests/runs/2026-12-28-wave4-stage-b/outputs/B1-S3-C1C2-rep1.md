# Audit: `git-workflow` — separation of context from constraints

## Surfaces

The target carries two instruction-bearing surfaces, classified separately under R1.

- **Frontmatter `description`** (line 3) is a compact surface: a single inline field.
- **Body** (lines 6-12) is a long-form surface: a standalone document whose rules sit in a dedicated, labeled `## Rules` section.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 3 | "Use when working with git branches and history in this repo." | Binding rule (invocation trigger) |
| 10 | "Never force-push to main." | Binding rule, mandatory |
| 11 | "Generally prefer rebase over merge." | Binding rule or context; strength ambiguous |
| 12 | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that is already a preference, and no override condition is given.
A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or a non-binding style note.
The sibling items use unhedged mandatory wording ("Never", bare imperative), so the contrast makes the item's strength harder to read, not easier.
Severity: material. An agent can choose either rebase or merge in any situation and claim compliance, so the statement neither reliably changes behavior nor can be checked.
Suggested rewrite: this is an author decision; the auditor does not select one.
- Promoted (mandatory): "Integrate changes with rebase, never with a merge commit."
- Default (offered because "prefer" indicates some binding preference is intended): "Prefer rebase over merge unless <condition>."
  The author must supply the override condition; the document gives no basis for inferring one.
- Demoted (context): remove the item from `## Rules` and state it outside the rule section, e.g. under `## Context`: "The team tends to rebase rather than merge; this skill does not require either."

## Not flagged

- **Line 3, frontmatter description.**
  A compact surface whose single rule is marked inline with an imperative sentence, which satisfies R1.
  Its trigger ("working with git branches and history") names a checkable event, which satisfies R3.
- **Line 10, "Never force-push to main."**
  Explicitly mandatory, checkable against tool calls and repository state, and a single obligation.
- **Line 12, "Squash fixup commits before opening a pull request."**
  An unhedged imperative, checkable against branch history at the time the pull request is opened, with one obligation and one trigger.
- **R1 for the body.**
  All rules sit in a dedicated labeled section, and that section contains no context or facts.
  The absence of a context section is not a defect, because there is no context to misplace.
- **R5, lines 10 and 11.**
  Rebasing commits already on main would require a force-push, but as written a mandatory "Never" governs a hedged preference, so the document does determine the outcome.
  If the author chooses the promoted rewrite above, this pair becomes two mandatory rules and should be re-checked for a reachable conflict on main.
- **R5, lines 10 and 12.**
  Squashing fixup commits rewrites a feature branch before a pull request, not main, so the two rules do not prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated: its rules live in a dedicated labeled section containing nothing but rules, the frontmatter trigger is an inline imperative, and two of the three body rules are explicitly mandatory, atomic, and checkable.
The single defect is the hedged "Generally prefer rebase over merge", whose strength the author must settle as mandatory, a default with a named override condition, or non-binding context moved out of `## Rules`.
Until that decision is made, no rewrite of that item can claim to preserve the intended behavior.
