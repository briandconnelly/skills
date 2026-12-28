# Audit: `git-workflow` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the target as line 1.

- **Frontmatter description (line 3)** is a compact surface, so its rules are marked inline.
- **Body (lines 6–12)** is a long-form surface, so its rules belong in a dedicated labeled section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges the preference without naming any condition under which merge is acceptable. A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or non-binding advice, so an agent that merges cannot be judged compliant or non-compliant.
Severity: material.
Suggested rewrite: this is an author decision; the document does not determine which reading is intended.
- Promoted (mandatory): "Rebase instead of merging."
- Demoted (context): remove it from `## Rules` and state it outside the rule section as non-binding, e.g. "Rebase is the preferred style over merge in this repo; this document does not require it."
- Default with override (offered because "prefer" suggests some binding preference is intended): "Prefer rebase over merge unless <condition>." The author must supply the override condition; the target names none, and the auditor cannot invent one without changing policy.

## Not flagged

- Line 3, "Use when working with git branches and history in this repo." This is an inline imperative trigger on a compact surface, which is the correct marking under R1.
- Line 10, "Never force-push to main." It has explicit mandatory strength, is a single obligation, and is checkable against tool calls and repository state.
- Line 12, "Squash fixup commits before opening a pull request." It is an unhedged imperative with one obligation and one trigger, checkable against the branch history at the time the pull request is opened.
- R1, body. All three rules sit in a dedicated labeled `## Rules` section, and that section contains no discretionary context or load-bearing facts.
- R5. No pair of rules prescribes incompatible outcomes on a realistic input. Rebasing or squashing a feature branch does not require force-pushing `main`, and line 10 is unambiguous if the question ever arose.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1 (R2), minor 0.
The finding carries no secondary rule id, so the per-rule total equals the one finding counted by severity.

The document is structurally well separated: its trigger is marked inline in the frontmatter description, its body rules sit in a dedicated `## Rules` section with no context mixed in, and two of its three rules are mandatory, atomic and verifiable. The one defect is the hedged rebase rule, whose strength is ambiguous and whose exceptions are unstated. Fixing it requires an author decision among mandatory, non-binding, and default-with-named-exception readings before any rewrite can claim to preserve intended behavior.
