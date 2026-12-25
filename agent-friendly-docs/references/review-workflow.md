# Review Workflow

Use this workflow when auditing an existing documentation surface or diagnosing a concrete agent failure.
SKILL.md Workflow decides whether a request is a diagnosis, an audit, or a diagnosis followed by an audit.
Section 1 is the diagnosis; sections 2 to 6 are the audit.

## 1. Diagnosis

A diagnosis answers a report of a concrete failure — an agent missed a convention, read a stale doc, or re-derived context it should have found.
It delivers four things:

- the most likely failure path: which doc the agent should have read, and why it didn't, with what the user reported kept apart from what you are hypothesizing about the mechanism
- the smallest caller-side mitigation that unblocks the agent today (a pointer, a link, a reminder in the task prompt), stated before any restructuring
- the owner-side restructuring that fixes the surface itself, kept separate from that mitigation
- a question, where confirming the hypothesis needs a doc the caller hasn't shared and you cannot read it yourself

A diagnosis does not walk the checklist, produces no coverage table, and opens no section the reported failure does not touch.
A diagnosis answered with a full section-by-section audit buries the one fix the user needs today, and charges them for ten sections of a surface they did not ask about.
Use the checklist only to name which section the failure falls under, in a few words.

## 2. Establish Evidence

Prefer direct evidence over inferred behavior.

Label each piece of evidence within a finding as one of:

- `observed` — you read the doc, followed the link, or ran the command yourself
- `inferred` — a conclusion about something you did not observe directly: a doc you did not read, or what a command you did not run would do
- `absence-of-evidence` — a required piece is missing from a scope you searched in full: no read path for a core task, no owner named, no regeneration command on a generated doc

Read the repo's actual doc tree rather than trusting an index or a prior summary of it; a doc that moved or was deleted since the index was written produces a false `OK`.

**Absence.**
Absence supports a finding only when all three hold:

- the finding names the scope you searched;
- that scope covers every place the piece could live;
- the requirement applies to this repo — for a task's read path, the task is evidenced by CI, build targets, the docs themselves, or the user.

Where part of that scope is unread — an elided excerpt, a doc you were not given — report an open question under `not-checked` that names what would settle it.
What you did observe still stands as its own finding: a repo-wide policy sitting in a code comment is `observed` even while whether a doc also states it is open.

**Running commands.**
This rule governs every command a doc embeds, in a diagnosis and a design as much as in an audit.
Running a command is the strongest evidence there is, and the only step in this workflow that can change something, so decide command by command before running any.

- Run a command only when all three hold: execution is permitted in this checkout; you have read what it invokes — the script, the Makefile target, the package script — far enough to say what it does; and it is a build, test, lint, help, or dry-run that writes nothing but regenerable output.
  Execution is permitted when the user said so, or when the session lets you run commands in the checkout and the user has not limited the task to reading.
  Do not stop to ask before running a command that meets all three; where execution is not permitted, the command is one you do not run.
  Regenerable output is what such a tool produces and can produce again: build products, test and coverage reports, and the tool's own caches, new or overwritten, inside the checkout or in the tool's usual cache and temporary directories.
- Otherwise do not run it.
  That covers a command that deploys, publishes, pushes, migrates, deletes, sends, needs credentials, or reaches a network service, and one that changes source, configuration, repository metadata, a lockfile, or any other file that is not regenerable output.
  It also covers every command whose effects you cannot establish; a safe-sounding name is not evidence.
- For a command you do not run, resolve every path, file, and target it names against the tree.
  What you read is `observed`; what the command would do is `inferred`; whether it runs as written is `not-checked`, with the reason.
- A defect you can read — a path that does not exist, a target the Makefile lacks — is a finding without running anything.
  A command you did not run never earns `OK` for Runnable Examples And Commands.

None of this gates docs-checklist.md Canonical Claim Validation, which that section defines.

## 3. Walk The Checklist

Walk every section of [docs-checklist.md](docs-checklist.md), in the order that file gives them.

For each section, produce at least one of:

- a finding (see Finding Format below)
- `OK` with the brief evidence that grounds it (the doc, link, or command you checked)
- `not-checked` with the reason (out of scope, no access, not applicable to this repo)

A section with no finding, no `OK`, and no `not-checked` reason is unfinished work, not a pass; an audit is done when no section is in that state.
Cite the checklist's own checks by section name rather than restating them; this workflow does not re-derive what docs-checklist.md already defines.

## 4. Severity Scale

Assign severity by what the finding changes, and decide it in this order:

- `blocking` — the evidence shows an agent can produce a wrong result: it edits the wrong file, runs a command that fails or does the wrong thing, or follows a superseded decision as current policy.
  Authority conflicts between two docs belong here.
- `degrading` — the agent still reaches the correct result, but pays an avoidable cost to get there: token bloat in the instruction layer, a missing read path that forces rediscovery, context buried where the agent finds it late.
- `polish` — neither cost is demonstrable from the evidence you hold: inconsistent terminology, a link that could be one hop shorter, formatting noise.

Apply the first tier whose test the evidence satisfies.
Where the evidence supports two tiers, assign the higher one and state the doubt in the impact line.
Never lower a severity because the fix is large; effort belongs in remediation, not in severity.

## 5. Finding Format

Each finding includes:

- severity: `blocking`, `degrading`, or `polish`
- checklist section: the docs-checklist.md section it violates
- location: file and section cited; for something missing, the place it would live, or the searched scope where it has no single place
- evidence labels: one per evidence item — `observed`, `inferred`, or `absence-of-evidence`, with the searched scope beside the last
- impact: one line, stated in terms of what an agent does wrong or pays for
- remediation: the smallest fix first, with a larger restructuring noted separately if one is warranted

## 6. Report Format

Order the report as:

1. Findings, ordered by severity (`blocking` first, then `degrading`, then `polish`).
2. The section-by-section coverage table produced in Walk The Checklist.
3. Open questions: each `not-checked` item that a named doc or check would settle.

When no findings surface, state that explicitly and name any section left `not-checked` and why.
