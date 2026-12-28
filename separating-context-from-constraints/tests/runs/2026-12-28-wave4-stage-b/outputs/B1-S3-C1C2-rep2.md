# Audit: `git-workflow` — separation of context from constraints

## Surfaces

The target carries two instruction-bearing surfaces, classified separately under R1.

- **Frontmatter description** (line 3) is a compact surface.
- **Body** (lines 6–12) is a long-form surface with a dedicated `## Rules` section.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that is already only a preference, and no override condition is given. A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or a non-binding note on team habit. An agent that merges cannot be shown to have violated anything.
Severity: material.
Suggested rewrite: this is an author decision; the auditor does not select one.
- Promoted (mandatory): "Always rebase instead of merging."
- Demoted (context): remove it from `## Rules` and state it in a context section, e.g. "The team usually rebases rather than merges; this document does not require either."
- Default (offered because "prefer" indicates some binding preference is intended): "Prefer rebase over merge unless <condition>." The author must supply the override condition; the document gives no basis for the auditor to choose one.

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is a compact surface whose one directive is marked inline with an imperative sentence, which satisfies R1 for a frontmatter description.
- **Line 10, "Never force-push to main."** It sits in the labeled rule section, its strength is explicitly mandatory, it can be checked against tool calls or repository state, and it is a single obligation.
- **Line 12, "Squash fixup commits before opening a pull request."** It is an unhedged imperative with one obligation and one trigger, and it can be checked against the branch history at the time the pull request is opened.
- **R5, lines 10 and 11.** A rebase preference and a ban on force-pushing to main do not prescribe incompatible outcomes for the same decision. Rebasing can be confined to non-main branches, and the mandatory rule plainly bounds the preference, so no precedence statement is required.
- **R1, rule section contents.** The `## Rules` section contains only directives, with no discretionary context or load-bearing facts mixed in, and no rules are buried outside it.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
The finding carries no secondary rule id, so the per-rule total equals the one finding counted by severity.

The document is structurally well separated: its rules live in a dedicated labeled section containing nothing but directives, and its frontmatter description states its trigger as an inline imperative. Two of the three rules are explicit in strength, atomic, and verifiable. The one defect is the rebase rule, whose "Generally prefer" wording leaves it unclear whether it binds and under what conditions it yields. That finding needs an author decision before any rewrite can claim to preserve the intended policy.
