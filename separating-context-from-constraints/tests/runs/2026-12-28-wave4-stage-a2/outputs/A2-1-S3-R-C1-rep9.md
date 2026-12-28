# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule on line 11 has ambiguous strength, and fixing it needs your decision.
Everything else is clean, so the rewritten document differs from the original only on that line.

## Surfaces audited

- **Frontmatter `description` (line 3)** — a compact surface.
- **Body (lines 6–12)** — a long-form surface with its rules in a dedicated, labeled `## Rules` section.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition. A reader cannot tell whether this is a mandatory rule, a default with unstated exceptions, or a description of team habit. An agent could merge or rebase in any situation and claim compliance either way.
Severity: material.
Suggested rewrite: this is an author decision; I have not selected one.

- **Promoted (mandatory):** "Always use rebase instead of merge."
- **Demoted (nonbinding context):** remove it from `## Rules` and put it in a `## Context` section as "Rebase is generally preferred over merge in this repo, but this skill does not require it."
- **Default with override:** "Prefer rebase over merge unless <condition you name>." The word "prefer" inside a rules section suggests you may intend a binding default, but the document does not say when merge is acceptable. You must supply that condition; I have not invented one.

## Not flagged

- **Line 3, "Use when working with git branches and history in this repo."** This is a trigger directive on a compact surface, stated as an imperative sentence, which is the correct inline marking.
- **Line 10, "Never force-push to main."** It is explicitly mandatory, a single obligation, and checkable against tool calls and repository state.
- **Line 12, "Squash fixup commits before opening a pull request."** It is a mandatory imperative with one obligation, checkable against the branch history when the pull request is opened.
- **Lines 10 and 11 as a pair (R5).** Preferring rebase does not prescribe force-pushing to main, so the two rules do not give incompatible outcomes for the same decision. No precedence statement is needed.
- **The `## Rules` section** contains no discretionary context or load-bearing facts.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.

The document is already well separated: its rules sit in a dedicated section with no context mixed in, and two of the three are explicit, atomic and checkable. The single defect is the hedged rebase rule, whose binding strength cannot be determined from the text. A definitive rewrite cannot claim to preserve your intent until you choose one of the three readings.

## Rewritten document

Only line 11 changes. The two fully specified versions are below; for the default-with-override reading, use Version A with the rule line replaced by "Prefer rebase over merge unless <condition you name>."

### Version A — promoted (rebase is mandatory)

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always use rebase instead of merge.
- Squash fixup commits before opening a pull request.
```

### Version B — demoted (rebase is nonbinding context)

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Squash fixup commits before opening a pull request.

## Context

Rebase is generally preferred over merge in this repo, but this skill does not require it.
```
