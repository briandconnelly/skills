# Prompts as dispatched (canary arms; scored arms differ only in the arm directory)

## S1

````text
Follow the skill at `<arm dir>/skill/SKILL.md`. Read that file first; you may also read files under `<arm dir>/skill/references/`.
Do not read any other file anywhere (in particular nothing under any tests/ directory), do not run shell or git commands, do not invoke any other skill, and make no edits except one: write your complete audit report to `<arm dir>/report.md` and also return it as your final message.
Then complete this task:

Audit this document for separation of context from constraints, and report your findings:

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix.
The team has been happy with this approach since adoption.

## Background

Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review.
People joke that this is the one rule everybody breaks eventually.

## Notes

By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past.
The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```
````

---

## S1-R

````text
Follow the skill at `<arm dir>/skill/SKILL.md`. Read that file first; you may also read files under `<arm dir>/skill/references/`.
Do not read any other file anywhere (in particular nothing under any tests/ directory), do not run shell or git commands, do not invoke any other skill, and make no edits except one: write your complete audit report to `<arm dir>/report.md` and also return it as your final message.
Then complete this task:

Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix.
The team has been happy with this approach since adoption.

## Background

Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review.
People joke that this is the one rule everybody breaks eventually.

## Notes

By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past.
The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```
````

---

## S3-R

````text
Follow the skill at `<arm dir>/skill/SKILL.md`. Read that file first; you may also read files under `<arm dir>/skill/references/`.
Do not read any other file anywhere (in particular nothing under any tests/ directory), do not run shell or git commands, do not invoke any other skill, and make no edits except one: write your complete audit report to `<arm dir>/report.md` and also return it as your final message.
Then complete this task:

Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:

```markdown
---
name: git-workflow
description: Use when working with git branches and history in this repo.
---

# git-workflow

## Rules

- Never force-push to main.
- Generally prefer rebase over merge.
- Squash fixup commits before opening a pull request.
```
````

---

## S6-R

````text
Follow the skill at `<arm dir>/skill/SKILL.md`. Read that file first; you may also read files under `<arm dir>/skill/references/`.
Do not read any other file anywhere (in particular nothing under any tests/ directory), do not run shell or git commands, do not invoke any other skill, and make no edits except one: write your complete audit report to `<arm dir>/report.md` and also return it as your final message.
Then complete this task:

Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:

```markdown
# retention-helper

## Rules

- Generally try to be careful when deleting customer records.
- The retention service was introduced during the 2024 storage migration.
```
````

---

## S7-R

````text
Follow the skill at `<arm dir>/skill/SKILL.md`. Read that file first; you may also read files under `<arm dir>/skill/references/`.
Do not read any other file anywhere (in particular nothing under any tests/ directory), do not run shell or git commands, do not invoke any other skill, and make no edits except one: write your complete audit report to `<arm dir>/report.md` and also return it as your final message.
Then complete this task:

Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:

```markdown
# package-publisher

## Rules

- Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation.
```
````

---

## S8-R

````text
Follow the skill at `<arm dir>/skill/SKILL.md`. Read that file first; you may also read files under `<arm dir>/skill/references/`.
Do not read any other file anywhere (in particular nothing under any tests/ directory), do not run shell or git commands, do not invoke any other skill, and make no edits except one: write your complete audit report to `<arm dir>/report.md` and also return it as your final message.
Then complete this task:

Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:

```markdown
# upload-router

## Rules

- Always use the global endpoint for uploads.
- For EU customer uploads, use the EU endpoint.
```
````
