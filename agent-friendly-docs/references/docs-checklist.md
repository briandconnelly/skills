# Docs Checklist

Use this as the detailed standard for both design and review tasks.
Each rule has its home here; SKILL.md and the workflows point at these sections and do not restate them.

## Layer Placement

- Every doc is assigned exactly one primary layer: instruction, orientation, reference, decision history, or code-adjacent context.
- A file a harness loads as binding instructions is instruction layer within the scope it is loaded for: the whole repo for a root file, its subtree for a nested one.
  A per-directory file an agent opens only when it chooses to is orientation.
- Every section whose loading cost, authority, or lifecycle differs from its doc's primary layer is named.
- A named section is split out only when the audit can state the evidence for one of three tests.
  Loading: name a task on the repo's common-task list that loads the doc and never needs that section, and state the cost that task pays for it.
  Lookup material — an endpoint list, an option table, a changelog, a multi-step procedure — has such a cost; a command or a few lines does not.
  Authority: name a second doc that states the same claim, so which one governs is open.
  Lifecycle: name a distinct owner, generator, or change trigger for the section.
- A section that meets none of the three tests stays where it is.
- Decision history carries its status; whether it binds is decided under ADR Status And Supersession.

This section is the only home for the decision to split or move a section.
Token Economy says what the instruction layer is for, and sends every move through the three tests above.
A quick-start command in an orientation README fails the Loading test, because a few lines cost a task nothing to load; it can still meet the Authority or Lifecycle test.
Splitting on sight fragments a usable doc into many small ones and raises navigation cost.
Layer names and definitions live in SKILL.md Vocabulary.
Whether a given sentence in the instruction layer is a binding norm or merely informative context is a separating-context-from-constraints question, and canonical-instruction-file and per-harness-adapter strategy is owned by agent-friendly-github; SKILL.md Workflow says how to use each and what to do when one is unavailable.

## Discoverability And Read Path

- Every instruction, orientation, reference, and decision-history doc is reachable by links from at least one entry point (README or an instruction file).
- An agent orienting itself can reach the doc that answers a given question by following links, without reading unrelated docs first.
- No doc in those layers is orphaned: reachable only by knowing its path in advance.
- A link counts only when the agent the docs are for can follow it with its normal tools and permissions.
  A link to a page behind a login that agent does not hold is a known barrier and a finding; where the audit cannot tell what that agent can reach, the link is `not-checked`.
- Code-adjacent comments and generated internals are exempt from the link requirement, and the audit states that exemption rather than reporting them as orphans.

Entry points carry the map; a doc that no entry point links to is found only by search, and an agent that does not know it exists does not search for it.

## Task-To-Doc Routing

- Each of the repo's common tasks (add a feature, fix a bug, run tests, cut a release) has an identifiable read path: a named sequence of docs to load.
- The entry point names that read path, or names where to find it, for each common task.
- A read path can be completed by following links; it does not require guessing which file is relevant.

This is Discoverability And Read Path applied to specific, recurring tasks rather than to an arbitrary question, and a link counts here on the same terms as it does there.

## Authority And Precedence

- Every normative or operational claim has exactly one authoritative home.
  A claim is in scope when two copies of it could diverge and change what an agent does: commands, versions, thresholds, paths, ownership, conventions, policy statements, and current-state descriptions of architecture or deployment.
  Out of scope: names, quotations, historical statements, and explanatory background that cannot change an action.
  Prose role does not decide this — a current-state fact written as background is in scope, because an agent implements against it.
- Every other place that asserts an in-scope claim — that tells the reader this is the command, the version, the threshold, the policy — links to the authoritative home instead of restating it.
- Using an identifier is not asserting a claim.
  A path or command name used as a link label, an operand inside an example, or a quotation attributed to its source is not a second home.
  A bare command or path is a second home when the surrounding text prescribes it as the one to use.
- Every generated mirror or quotation of an in-scope claim is marked as non-authoritative, so it is not read as a second home.
- Where two docs stating in-scope claims can conflict, a stated precedence order resolves which one wins.

Duplication is the symptom; the fix is a link, not a rewrite in both places.

## Canonical Claim Validation

- Every command, version, path, and current-state claim in an authoritative doc is checked against the source that implements it: the code, CI configuration, build files, manifests, or schema.
- No claim is marked `OK` because no other doc contradicts it.
- A claim is marked `not-checked`, with the reason, only where its implementing source is missing from what the audit can read.
  A claim a file can settle is checked even when nothing can be executed.
- Where the repo is too large to check every claim, the sampling boundary is stated.

Authority And Precedence finds two docs that disagree; it cannot find one doc that is uniformly wrong.
A single stale command with no competitor passes every other section in this checklist, and an agent runs it with full confidence.
This section asks whether a claim matches its implementation; Runnable Examples And Commands asks whether an invocation works as written.
A command can pass one and fail the other, and evidence gathered for one may be cited for the other.

## Token Economy

- The instruction layer carries binding norms, the short invocations agents run on most changes within the file's loading scope (build, lint, test), and routing pointers.
  Which invocations belong in the canonical file is part of agent-friendly-github's instruction-file strategy; this section does not overrule a command that strategy places there.
- A multi-step procedure or a block of reference material in the instruction layer is a named section under Layer Placement, and moves only through its tests.
  When it moves, a one-line routing pointer naming the task and the doc stays behind.
- A routing pointer belongs in the instruction layer even when only one task needs it.
  Pointers are what make the layer small.
- Content copied from one layer into another is a duplicate under Authority And Precedence, whichever layer holds the copy.
- Reference or historical material in an orientation doc — full API detail, a changelog — is likewise a named section under Layer Placement.

Every always-loaded token is a token spent on every single turn; the instruction layer's size is a standing cost, not a one-time one.

## Freshness Mechanisms

- Each doc, or the part of the repo it covers, has an owner the audit can point to: a named person or team, a CODEOWNERS entry, or, in a single-maintainer repo, the maintainer.
  Repo-wide ownership covers every doc; a per-doc owner line is not required.
- Each doc whose staleness would change what an agent does has a mechanism that something or someone applies: generation from source, a check that fails when the doc and its source disagree, or a review practice the repo's history shows is followed.
  A doc that cannot mislead an action needs none.
- A mechanism is credited only with what it catches.
  A PR-template line prompts and enforces nothing.
  A doc-path ownership rule reviews edits to the doc and misses a behavior change that touches no doc.
  Only a check can fail a change.
- No doc claims freshness by timestamp or "last updated" date alone.

A timestamp records when a doc was last touched, not whether it is still correct.
A mechanism nobody runs and no gate checks is a claim wearing a mechanism's clothes.

## Runnable Examples And Commands

- Every embedded command runs as written from the repo root, or the doc states the precondition needed to run it (working directory, environment variable, prior setup step).
- Every path referenced in an example resolves from the stated starting point.
- No example depends on unstated state (an unmentioned file, an unmentioned prior command) to succeed.

An agent will copy-paste the example as written; if it doesn't run, the doc has failed at its one job.
This section states what must be true of the doc.
Whether a review may execute a command to find out is decided by review-workflow.md Establish Evidence, and never by this section.

## Comment-Vs-Doc Placement

- Constraints coupled to a specific piece of code (why this line is guarded, why this default was chosen) live in a comment or docstring next to that code.
- Repo-wide context (architecture, conventions, cross-cutting policy) never hides in a code comment where only a reader of that one file will see it.
- Where a comment states a repo-wide fact, that fact has its authoritative home in a doc, per Authority And Precedence, and the comment points at it or shrinks to a code-local note.

Code-adjacent context travels with the code by design; repo-wide context needs to be found without first finding the code.

## Generated-Doc Provenance

- Every generated doc is marked as generated.
- Every generated doc names its source (the file, script, or tool that produces it).
- Every generated doc gives the regeneration command.

An agent that doesn't know a doc is generated will edit it directly and lose the edit on the next regeneration.

## ADR Status And Supersession

- Every ADR carries a status (e.g., proposed, accepted, superseded, rejected).
- Every superseded ADR links forward to the ADR or doc that superseded it.
- Whether an accepted ADR binds is the repo's decision, so find what the repo declares before judging.
  Where an instruction or orientation doc states that accepted ADRs are binding, an accepted, unsuperseded ADR is the authoritative home for its decision.
  Asking such a repo for a second copy in a policy doc would break Authority And Precedence.
- Where the repo declares nothing, ADRs are decision history: a decision still in force has its authoritative home in a current-policy doc, and the ADR links forward to it.
- Where two declarations about ADR authority disagree, the precedence order under Authority And Precedence decides.
- An accepted ADR records a decision, not that the code has caught up with it; a current-state claim is checked under Canonical Claim Validation.

Status and forward links are what let an agent tell a decision that is in force from a superseded decision, without reading the whole history.
