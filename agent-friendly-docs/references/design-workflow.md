# Design Workflow

Use this workflow when creating a new documentation surface, redesigning an existing one, or bringing an under-documented repo up to standard for agents to navigate.

## 1. Inventory

List the tracked docs that can change what an agent does on a task.

- Instruction files, wherever the harness in use looks for them.
- README and any docs/ directory content.
- Contribution, testing, and release guides.
- ADRs and other decision-history material.
- Per-directory context files, if the repo uses that pattern.
- Doc-comments and docstrings that carry repo-wide claims, not just code-adjacent ones.

Record what you excluded and why: vendored trees, generated internals, dependency docs, and code comments that carry only file-local constraints.
An inventory with no stated boundary reads as complete when it is not.
Walk the repo tree rather than trusting memory or a stale index.
A doc that isn't in the inventory can't be assigned a layer, linked from an entry point, or checked for staleness later.

## 2. Assign Layers

Give each inventoried doc one primary layer: instruction, orientation, reference, decision history, or code-adjacent context.
Layer definitions live in SKILL.md Vocabulary; this stage only places docs, it doesn't redefine the layers.

- A doc that reads as two layers at once — most often an instruction file carrying reference-depth material — gets its straddling section named here.
  Whether that section moves is decided by docs-checklist.md Layer Placement, and by nothing in this workflow.
- A repo-wide claim sitting only in a code comment is recorded here and resolved under docs-checklist.md Comment-Vs-Doc Placement.

Record every straddling or misplaced doc as you go; this stage only finds them.

## 3. Define Read Paths

For the repo's three to five most common tasks, write the ordered list of docs an agent should load to complete each one.

Derive the task list from the repo rather than assuming it: CI job names, Makefile or justfile targets, the section headings in a contribution guide, and the titles of recent pull requests.
Where none of those sources gives a task list, state the three tasks you assumed and mark them as an assumption the repo owner should confirm.

- Name each read path explicitly; "the agent will find it" is not a read path.
- Wire entry points until docs-checklist.md Discoverability And Read Path and Task-To-Doc Routing both pass.
  Those sections say how many entry points must carry a route and what counts as a followable link; a thin adapter that inherits the canonical file's map needs no routes of its own.

## 4. Consolidate Authority

For each claim that appears in more than one doc, apply docs-checklist.md Authority And Precedence, which says which claims are in scope, what counts as a second copy, and what replaces one.

Find the copies rather than recalling them: search the doc set for the distinctive strings that carry claims — command names, version numbers, thresholds, directory paths — instead of comparing docs sentence by sentence.
State the scope you searched; mark docs you did not search `not-checked` with the reason.

Before choosing a home for a decision an ADR records, apply docs-checklist.md ADR Status And Supersession: the repo's own declaration decides whether the ADR is that home.

## 5. Set Maintenance Mechanisms

Apply the checks in docs-checklist.md Freshness Mechanisms, Generated-Doc Provenance, and ADR Status And Supersession, and record the result for each doc.
This stage adds no rules of its own; read them from the checklist so that a later change to the standard reaches this stage as well.

## 6. Checklist Walk

Walk every section of docs-checklist.md against the structure you designed, in the order that file gives them.

A design is done when every section is answered in the produced structure, or is explicitly marked not applicable with a one-line justification.
A section with no answer and no justification is unfinished work, not a pass.

Two sections deserve a fresh look here even where earlier stages already touched them: Token Economy and Runnable Examples And Commands.
Re-run their checks from docs-checklist.md against the finished structure rather than trusting earlier-stage answers; a design pass tends to accumulate exactly the convenience additions and unstated preconditions those two sections check for.
Before running any command to check it, apply review-workflow.md Establish Evidence, Running commands.

## Sibling Skills

Which questions go to agent-friendly-github and separating-context-from-constraints, and what to do when one cannot be supplied, is stated once, in SKILL.md Workflow.
