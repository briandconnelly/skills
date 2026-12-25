---
name: agent-friendly-docs
description: Use when designing, structuring, auditing, or reviewing the documentation surface of a repository that AI coding agents read while working — instruction files, README, docs/, ADRs, per-directory context files, and code-adjacent comments. Symptoms include agents re-deriving project context every session, reading stale or wrong docs, instruction files bloated with reference material, README token bloat, ADRs mistaken for current policy, embedded commands that fail as written, duplicated content drifting apart, and repo-wide context trapped in code comments. Covers layering and placement, discoverability and read paths, one authoritative home per fact, token economy, freshness mechanisms, and runnable examples. Not for publishing, presentation, or reader-facing prose of a docs site, llms.txt, generic prose quality, instruction-file strategy and per-harness adapter mechanics, GitHub repo safety configuration, or rules-vs-context audits of instruction-file content.
---

# Agent-Friendly Docs

Use this skill to make a repo's documentation surface cheap for agents to navigate and trust.

## Core Standard

The checks that decide a pass or a finding live in [docs-checklist.md](references/docs-checklist.md), one per section.
This list names what each section is about so you can pick one; it is a map, not a second copy of the rules.
Read the section before you apply it, and where this list and the checklist read differently, the checklist wins.

- **Layer Placement** — which layer each doc belongs to, and when a straddling section is split out.
- **Discoverability And Read Path**, **Task-To-Doc Routing** — whether an agent reaches the right doc by following links, per task.
- **Authority And Precedence** — one home per claim that could diverge, and what resolves a conflict.
- **Canonical Claim Validation** — whether the authoritative doc is true, checked against the code rather than against another doc.
- **Token Economy** — what earns a place in the always-loaded layer.
- **Freshness Mechanisms**, **Generated-Doc Provenance**, **ADR Status And Supersession** — what keeps a doc correct, marks a generated one, and separates a live decision from a superseded one.
- **Runnable Examples And Commands** — whether an embedded command runs as written.
- **Comment-Vs-Doc Placement** — which constraints travel with the code and which need a doc.

## When To Use

- Designing or restructuring a repo's documentation surface.
- Auditing an existing documentation surface for agent-friendliness.
- Diagnosing a concrete agent failure: missing project conventions, reading stale docs, re-deriving context every session.

## When Not To Use

- Publishing, presenting, or editing the reader-facing prose of a documentation site, and llms.txt.
  Docs-site source that coding agents read in the repo is in scope for placement, routing, and validation like any other doc.
- Generic prose quality or writing style with no agent-consumption angle.
- Instruction-file strategy, per-harness adapter mechanics, and repo safety configuration — use agent-friendly-github.
- Rules-vs-context content audits of instruction-file prose — use separating-context-from-constraints.
- Trivial edits to a doc surface that is already well-layered; just make the edit.

A request that falls here is outside this skill, not outside your job: do the task without this skill's standard, or with the skill named above.

## Vocabulary

- **Instruction layer** — binding norms a harness loads without being asked: the canonical instruction file, thin per-harness adapters, and nested instruction files within their subtree.
  Adapter strategy itself is owned by agent-friendly-github, not this skill.
- **Orientation layer** — read-on-demand maps: README, architecture overviews, CONTEXT.md, per-directory context files an agent opens by choice.
  Loaded when an agent orients itself, not on every turn.
- **Reference layer** — detailed how-to and API material, loaded only when a task demands it.
  Kept out of the instruction layer precisely because it is heavy.
- **Decision history** — ADRs and postmortems that explain why a choice was made.
  Whether an accepted ADR binds is decided per repo, under docs-checklist.md ADR Status And Supersession.
- **Code-adjacent context** — comments and docstrings carrying constraints that must travel with the code.
  Repo-wide context does not belong here even when it is convenient to write.
- **Canonical instruction file** — the one instruction file a harness reads directly.
  Other harnesses point at it through a thin adapter instead of duplicating it.
- **Per-harness adapter** — a thin, harness-specific file that points at the canonical instruction file instead of restating it.
- **Read path** — the sequence of docs an agent loads, in order, to complete a given task.
- **Authoritative vs historical** — whether a doc states current policy or merely records a past decision.
- **Generated-doc provenance** — a marker on a generated file naming its source and regeneration command.
- These layers are a routing lens for "what does an agent read first, what is authoritative, what is historical, what is ignorable" — not a filing system every repo must adopt.

## Workflow

1. Identify the audience: repo owner, who can restructure, versus contributor or agent operator, who works within what exists.
   Audience decides what to lead with.
   Where the user does not say and the repo gives no ownership signal, assume the repo owner, state that assumption, and mark each owner-only remediation as such.
2. Classify the task by the deliverable the user asked for, and follow the matching part of the workflows:
   - a new or restructured surface — [design-workflow.md](references/design-workflow.md);
   - an audit of an existing surface — [review-workflow.md](references/review-workflow.md), sections 2 to 6;
   - an explanation of one concrete agent failure — review-workflow.md section 1, and nothing after it;
   - a concrete failure together with an explicit request for an audit — section 1 first, then sections 2 to 6.
3. Design tasks and audits apply [docs-checklist.md](references/docs-checklist.md) as the shared standard, section by section.
4. Hand two questions to sibling skills: instruction-file strategy and adapter mechanics to agent-friendly-github, and rules-vs-context audits of instruction-layer prose to separating-context-from-constraints.
   Use a sibling whenever the harness can supply it — already loaded, or loadable on demand — and load it rather than answering from memory.
   When agent-friendly-github cannot be supplied, state only what this skill owns — one canonical instruction file, per-harness files as adapters that point at it, and where those sit in the layer model — give no harness-specific syntax, and name that skill as the source for the rest.
   When separating-context-from-constraints cannot be supplied, apply one screening question — does this sentence bind behavior or just inform it? — label the result provisional, and recommend a full audit with that skill.
5. Before running any command a doc embeds, whatever the task type, apply review-workflow.md Establish Evidence, Running commands.
6. Use [examples.md](references/examples.md) for concrete shapes.

## Done Criteria

Done is defined by the part of the workflow you followed; read it before declaring done.

- **Design** — design-workflow.md, Checklist Walk.
- **Audit** — review-workflow.md, Walk The Checklist and Report Format.
- **Diagnosis** — review-workflow.md, Diagnosis.
