# Audit: `git-workflow` — separation of context from constraints

The document has one finding: the rebase rule's strength is ambiguous, and fixing it needs a decision from you.
Everything else is clean, so the rewrite below changes only that one line.

Two surfaces were audited: the frontmatter `description` (compact) and the body (long-form, with rules in a dedicated `## Rules` section).

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a statement that already only says "prefer", and no override condition is given. A reader cannot tell whether this is a mandatory rule, a default with exceptions, or a description of habit, so an agent can merge at any time and still claim compliance.
Severity: material.
Suggested rewrite: this is an author decision; the alternatives are labeled and none is selected.
- Promoted (mandatory): "Always rebase instead of merging."
- Default (offered because "prefer" suggests a binding preference is intended): "Prefer rebase over merge unless <override condition>." You must supply the condition; the document does not state one.
- Demoted (context): remove it from `## Rules` and state it in a `## Context` section: "Rebase is generally preferred over merge in this repo, but this skill does not require it."

## Not flagged

- Line 3, "Use when working with git branches and history in this repo." On a compact surface, an inline imperative sentence is enough to mark the rule.
- Line 10, "Never force-push to main." Its strength is explicit, it is a single obligation, and it can be checked against tool calls and remote history.
- Line 12, "Squash fixup commits before opening a pull request." It is a mandatory imperative with one trigger and one obligation, and it can be checked against the branch history when the pull request is opened.
- Lines 10 and 11 as a pair (R5). Preferring rebase does not require force-pushing main on any realistic input, and under every reading of line 11 the mandatory "Never" still governs, so there is no reachable conflict.
- The `## Rules` section contains no context or load-bearing facts, and no rules sit outside it.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: its rules sit in a dedicated labeled section, each is a single obligation, and nothing in the section is context.
The only defect is the hedged rebase rule, whose binding strength cannot be determined from the text.
That rewrite cannot preserve your intent until you choose one of the three readings.

## Rewritten document

Only line 11 changes. The three variants correspond to the three alternatives above.

### Variant A — promoted (mandatory)

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always rebase instead of merging.
- Squash fixup commits before opening a pull request.
```

### Variant B — default with override condition

Replace `<override condition>` with your actual exception before using this variant.

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <override condition>.
- Squash fixup commits before opening a pull request.
```

### Variant C — demoted (context)

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Context

Rebase is generally preferred over merge in this repo, but this skill does not require it.

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.
```
