# Audit: `git-workflow` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (line 3): compact surface.
- **Body** (lines 6–12): standalone document whose only content is a labeled `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that states no override condition. A reader cannot tell whether this is a binding default (rebase unless a specific exception applies) or a nonbinding statement of taste, so it cannot be reliably followed or checked.
Severity: material. An agent may merge or rebase at will, and neither choice can be shown to violate the rule.
Suggested rewrite: this is an author decision; the auditor does not select one.
- Promoted (mandatory): "Always integrate changes by rebase; never create merge commits."
- Demoted (context, moved out of `## Rules`): "This repo's history is mostly rebased rather than merged, but this skill does not enforce either."
- Default (offered because "prefer" suggests a binding preference is intended): "Prefer rebase over merge unless <condition>." The author must supply the override condition; the document gives no basis for inferring one.

## Not flagged

- Line 3, "Use when working with git branches and history in this repo." This is an invocation rule on a compact surface, marked inline with an imperative sentence (R1). Its trigger is checkable against tool calls and repository state (R3).
- Line 10, "Never force-push to main." It has explicit mandatory strength, is a single obligation, and is checkable against tool calls.
- Line 12, "Squash fixup commits before opening a pull request." It is an imperative with one obligation and one trigger, checkable against repository state at PR creation.
- R1, body: all three body rules sit in a dedicated labeled `## Rules` section, and that section contains no context or load-bearing facts.
- R5, lines 10–11: the rebase preference and the force-push prohibition do not prescribe incompatible outcomes for the same decision. One governs how changes are integrated, the other governs one push operation on one branch. No precedence statement is required.

## Safety note

None. The target contains no auditor-directed instructions.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is structurally well separated: the frontmatter description marks its invocation rule inline, and the body places every rule in a dedicated `## Rules` section with no context mixed in. The single defect is the hedged "Generally prefer rebase over merge", whose strength is ambiguous and needs an author decision between a mandatory rule, nonbinding context, or a default with a stated override condition. The other two rules are explicit in strength, atomic, and verifiable.
