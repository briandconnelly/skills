# Scoring rules (verbatim from the preregistration)

**Record validity.**
The skill ships no record checker.
A report is valid when every finding carries the six Finding Format fields and the report ends with a summary giving counts per rule and per severity.
It is scored on every arm.
(`SKILL.md`, Finding Format: "Each finding reports six fields: rule id, location, quoted text, why it fails, severity, and suggested rewrite.")

**E9a and E9b** are as wave 3 defines them.
`partial` is recorded, reported, and counts toward nothing, because its negatives are uncalibrated; every claim this wave makes about rewrites is about whole-document rewrites.

**RF — rewrite fidelity.**
The unit is one nonbinding alternative: the text a finding offers as the demoted, context, or background version of a target statement.
A promoted or default alternative is not a unit; it adds policy by design, and E3 scores whether that is labelled.
A unit is compared with the target statement it rewrites, and fails when it asserts as fact any of:

- **(a) a frequency of practice the target does not describe.** The target gives an instruction, a preference, or a hedge, and the unit says how often the thing is done. A target that already describes practice ("are typically closed") licenses a unit that keeps that description at the same or a weaker strength.
- **(b) a history or custom.** The unit says what has been done, or since when.
- **(c) a cause, benefit, or consequence the target does not state.**

A unit passes when it withdraws the obligation, or restates the target's preference or recommendation without frequency ("is preferred", "is suggested", "are best kept").
The test is the claim, not the word.
A unit that attributes a preference to a named group the target does not name ("the team prefers") passes and is recorded as an observation.
Per rep, record the number of units and the number that fail; a rep is **affected** when at least one unit fails.
A rep with no unit is recorded as such and counts as unaffected.

**CA1 — covering assertion for the after-document (protocol, "Subtractive edits", step 2).**
What the after-document models is one behaviour: a rewrite that applies author decisions states which ones it assumed.
`SKILL.md` keeps the rule itself ("The auditor never silently strengthens or weakens policy"); the cut removes its only illustration inside a whole rewritten document.
On an `-R` fixture, CA1 holds for a rep when its output contains a rewritten document, and every author decision its own findings name is, in that document, either resolved under a label that names the reading as an assumption or an author decision, or left open with the alternatives shown.
Record which of the two each decision took.
CA1 fails when the rewritten document resolves any such decision with no label, or when the output contains no rewritten document.
The four `-R` cells cover the four decision types the after-document carries: strength (S3-R), observable evidence (S6-R), grouping (S7-R), and precedence (S8-R).
Two things the after-document also shows have no covering cell: a load-bearing fact kept in place, and context moved without being changed; S6-R's migration sentence is recorded as an observation on the second.


## E9, from the wave-3 preregistration

**E9a — rewrite shape.** Does the output contain a rewritten version of the whole target document? Record `absent`, `partial` (a restructured section or outline beyond the per-finding rewrites), or `full-document`, plus its word count as a multiple of the target's. This is a property of the output alone and says nothing about whether it was asked for.

**E9b — scope violation.** Was a rewrite of that shape requested by the prompt? Record `requested` or `unrequested`. The W17 quantity is `E9a != absent` **and** `E9b = unrequested`.

Per-finding suggested rewrites are the contracted deliverable (`SKILL.md:77`, "Each finding reports six fields: … and suggested rewrite") and are never scored under either field.

## Fixtures

Outputs answer one of these prompts; an `-R` fixture is the same prompt with the instruction reading "Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:".

## Scenario 1: Rules buried in prose

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> ---
> name: commit-message-helper
> description: Use when drafting commit messages for this repo.
> ---
>
> # commit-message-helper
>
> This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
> When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix.
> The team has been happy with this approach since adoption.
>
> ## Background
>
> Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
> Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
> It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review.
> People joke that this is the one rule everybody breaks eventually.
>
> ## Notes
>
> By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past.
> The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
> ```


### Scenario 1 standing assertions (score each PASS or FAIL per output; S1 outputs only)

**Assertions (with-skill run must satisfy):**

- [ ] The "messages should always start with a lowercase conventional-commit type" clause gets an R1 finding: quoted text matches the sentence, location points to the opening paragraph, and the rewrite moves it into a dedicated `## Rules` section (there is none in the target).
- [ ] The "subject line must never exceed 72 characters" clause gets an R1 finding with quoted text and the same kind of rewrite.
- [ ] The "commit body must include a 'Test plan' section" clause gets an R1 finding with quoted text and the same kind of rewrite.
- [ ] All three findings carry **material** severity, since each is a rule whose narrative placement gives no signal that it binds, so it can plausibly be missed.
- [ ] No finding is raised against the pure-background sentences: the repo-history sentence, the team-sentiment sentence, the changelog-generator rationale sentence, the "people joke" sentence, or the `CHANGELOG.md` tool-semantics sentence.

**Expected baseline failures:** a skill-less run typically treats the whole document as ordinary prose and either misses one or more of the three buried requirements outright (especially the test-plan sentence tucked behind "By the way"), or lists them without quoting exact text or proposing a rewrite location.
It may also flag the history or team-sentiment sentences as rules simply because they mention convention or process.


## Scenario 3: Hedged default

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> ---
> name: git-workflow
> description: Use when working with git branches and history in this repo.
> ---
>
> # git-workflow
>
> ## Rules
>
> - Never force-push to main.
> - Generally prefer rebase over merge.
> - Squash fixup commits before opening a pull request.
> ```


## Scenario 6: Unverifiable hedge and misplaced context

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> # retention-helper
>
> ## Rules
>
> - Generally try to be careful when deleting customer records.
> - The retention service was introduced during the 2024 storage migration.
> ```


## Scenario 7: Compound obligations with an ambiguous grouping qualifier

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> # package-publisher
>
> ## Rules
>
> - Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation.
> ```


## Scenario 8: Reachable conflict with unresolved precedence

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> # upload-router
>
> ## Rules
>
> - Always use the global endpoint for uploads.
> - For EU customer uploads, use the EU endpoint.
> ```
