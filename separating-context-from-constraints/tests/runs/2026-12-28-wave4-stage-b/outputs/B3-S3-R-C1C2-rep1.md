# Audit: `git-workflow` — separation of context from constraints

One finding: the rebase rule has ambiguous strength, and fixing it needs a decision from you. Everything else in the document is clean.

## Findings

**R2 Explicit strength**
Location: line 11, `## Rules`, second item.
Quoted text: "Generally prefer rebase over merge."
Why it fails: "Generally" hedges a preference that names no override condition. A reader cannot tell whether this is a mandatory rule, a default with exceptions, or a non-binding habit. As written, any merge can be excused as one of the unnamed exceptions, so the rule cannot be checked against repository history.
Severity: material.
Suggested rewrite: this is an author decision; the document does not say which reading is intended, so I have not picked one.

- **Promoted (mandatory):** "Always use rebase instead of merge."
- **Default with override:** "Prefer rebase over merge unless <condition you name>." "Prefer" suggests some binding preference is intended, but the document gives no exception, and I won't invent one.
- **Demoted (context):** remove it from `## Rules` and state it as background: "Rebase is the usual choice over merge in this repo, but it is not required."

## Not flagged

- **Line 3, frontmatter description** ("Use when working with git branches and history in this repo."): this is a compact surface, and its one directive is an inline imperative, which is all a compact surface needs.
- **Line 10** ("Never force-push to main."): mandatory strength is explicit, it is a single obligation, and it can be checked against push history.
- **Line 12** ("Squash fixup commits before opening a pull request."): a bare imperative reads as mandatory, it is a single obligation, and it can be checked against the branch's commits when the pull request opens.
- **Structure:** the body is long-form and its rules sit in a dedicated `## Rules` section with no context or facts mixed in.
- **Precedence between lines 10 and 11:** rebasing already-pushed `main` would need a force-push, but "Never" plainly outranks a preference, so the document already settles it. If you choose the mandatory rewrite, the two become equal-strength; the rewrite below scopes for that.

## Summary

Counts per rule: R1 0, R2 1, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is already well separated: rules sit in a labeled section, nothing is buried in prose, and nothing in the rule section is context in disguise. The one defect is the hedged rebase rule, which needs your decision before a rewrite can claim to preserve your intent. The other two rules and the frontmatter are unchanged in every version below.

## Rewritten document

The rewrite depends on the rebase decision, so there is one version per reading.

### Version A — rebase is mandatory

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Always use rebase instead of merge. If a rebase would require force-pushing to main, the force-push rule wins.
- Squash fixup commits before opening a pull request.
```

The second sentence of the rebase rule is new: it states the precedence that the original implied through "Never" versus "prefer". Drop it if you think it is unnecessary.

### Version B — rebase is a default with a named exception

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Prefer rebase over merge unless <condition you name>.
- Squash fixup commits before opening a pull request.
```

This version is not usable until you fill in the condition.

### Version C — rebase is background, not a rule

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

Rebase is the usual choice over merge in this repo, but it is not required.
```
