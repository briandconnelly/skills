# Audit: `git-workflow` — separation of context from constraints

## Surfaces

The target carries two instruction-bearing surfaces, classified separately under R1.

- **Frontmatter description** (line 3): compact surface.
- **Body** (lines 6–12): long-form surface with a dedicated `## Rules` section.

## Statement classification

| Line | Text | Role |
|---|---|---|
| 3 | "Use when working with git branches and history in this repo." | Binding rule (activation trigger) |
| 10 | "Never force-push to main." | Binding rule, mandatory |
| 11 | "Generally prefer rebase over merge." | Binding rule, strength unclear |
| 12 | "Squash fixup commits before opening a pull request." | Binding rule, mandatory |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R2 Explicit strength** (secondary: R3 Verifiability)
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "prefer" signals a default, but "Generally" stacks a hedge on top of it and no override condition is given.
A reader cannot tell whether this is a binding default with unnamed exceptions or a loose tendency that does not bind.
Under R3, "generally" names no checkable event or state, so no evidence could settle whether a given merge is a permitted exception or a violation.
Severity: material — the rule cannot be verified against repository state, and two agents could reasonably behave differently on the same branch.
Suggested rewrite: this is an author decision; the document does not say when a merge is acceptable, so no single rewrite preserves the intended meaning.

- Promoted (mandatory): "Always rebase instead of merging."
- Default with override (the word "prefer" indicates some binding preference is intended): "Prefer rebase over merge unless <condition the author names>."
  The author must supply the condition as a checkable state, for example a branch that others have already pulled; the auditor does not choose it.
- Demoted (context): remove the item from `## Rules` and state it outside the rule section, e.g. under `## Context`: "Rebase is the common way of integrating changes in this repo, but this skill does not enforce it."

## Not flagged

- Line 3, the frontmatter description: on a compact surface, an inline imperative ("Use when…") is the correct marking for a rule; its trigger is checkable against the task at hand.
- Line 10, "Never force-push to main.": mandatory strength is explicit, the obligation is single, and it is checkable against tool calls and remote history.
- Line 12, "Squash fixup commits before opening a pull request.": an unhedged imperative with one trigger and one obligation, checkable against the branch's commit history at the time the pull request is opened.
- R1 on the body: all three body rules sit in a labeled `## Rules` section, and that section holds no context or facts.
- R5: no reachable conflict.
  The rebase preference (line 11) and the squash rule (line 12) can both require rewriting history on a working branch, but neither prescribes force-pushing to main, so neither prescribes an outcome incompatible with line 10.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 1, R4 0, R5 0.
Counts per severity: material 1, minor 0.
The single finding carries a primary id (R2) and a secondary id (R3), so the per-rule total of two exceeds the one finding counted by severity.

The document is structurally well separated: its rules sit in a dedicated labeled section, the section contains nothing but rules, each rule is atomic, and no two rules conflict on a realistic input.
The one defect is the rebase rule on line 11, whose "Generally prefer" wording leaves both its strength and its exceptions undetermined, so compliance cannot be checked.
Resolving it requires the author to choose between a mandatory rule, a default with a named override condition, or nonbinding context; the other three statements need no changes.
