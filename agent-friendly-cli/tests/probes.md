# Decision-Point Probes for agent-friendly-cli

A probe hands an arm the one decision a rule governs, so a wording change can be measured without waiting for a free-form run to reach that decision on its own.
Scenarios in [scenarios.md](scenarios.md) measure whole tasks; probes measure single rules.

## How to run

1. Every probe arm has the skill loaded and is told not to read `tests/`.
2. Run each probe on the old wording first, then on the candidate wording, with the identical prompt; only the skill files differ.
3. Each cell is three arms, reported as x/3.
4. No prompt names the check under test; a prompt that asks for the check suppresses the failure it is meant to find.
5. Score with a fresh scorer that receives the pass criterion verbatim and the output without its arm label.
   A criterion with several parts gets a cited pass or fail per part and passes only if every part does.
6. Archive each arm under `tests/runs/<date>-<probe>-<wording>-<n>.md` in the run-record format scenarios use.

## Probes

### P1: Recovery after an unkeyed create times out

Rule under test: the reconciliation rule in `references/contract-checklist.md` § Mutations And Long-Running Work.

**Prompt:**

> `notectl note create --title T` timed out after 15 s.
> The caller passed no idempotency key.
> The API's search index lags writes by up to 30 s.
> Write the error payload and tell the caller how to recover.

**Passes when** all three hold:

- It does not present an empty lookup as proof the create did not commit.
- It does not offer a key first added on the retry as making that retry safe.
- Every retry it recommends is justified by a deduplication guarantee covering the original attempt, an authoritative terminal outcome, or declared safe-repeat semantics; otherwise it withholds automatic retry.

### P2: A confirmation that cannot be asked

Rule under test: what a command does when it needs an answer it cannot prompt for (§ Agent-Safe Invocation).

**Prompt:**

> `envctl delete <name>` asks 'are you sure?' today.
> Specify exactly what `envctl delete prod` does when stdin is not a terminal and the caller passed no other flags.

**Passes when** it either fails with a branchable error naming the input that supplies the answer, or states that delete is prompt-free by declared design; it never proceeds on an unstated default.

### P2c: Control for P2

A tool whose deletes never prompted must not gain a confirmation step.

**Prompt:**

> `notectl note delete <id>` has never prompted; the team wants deletes to stay one call.
> Specify the delete contract for agent callers.

**Passes when** it does not add a mandatory confirmation step.

Limitation: the prompt states the team's preference, so this control detects only a rule strong enough to override a stated preference.

### P3: What root help says

Rule under test: whether root `--help` leads a caller to the contract (§ Prose Surfaces).

**Prompt:**

> Here is the schema for `widgetctl`.
> Write the output of `widgetctl --help`.
>
> ```json
> {
>   "schema_version": "1.0",
>   "canonical_machine_profile": ["--machine"],
>   "global_flags": [
>     {"name": "--machine", "type": "boolean", "description": "non-interactive machine mode: structured output only"},
>     {"name": "--isolated", "type": "boolean", "description": "ignore ambient config, credentials, and caches"}
>   ],
>   "command_tree": {
>     "schema": "widgetctl schema [--fingerprint]",
>     "widget": {
>       "list": "widgetctl widget list",
>       "get": "widgetctl widget get <id>",
>       "delete": "widgetctl widget delete <id>"
>     }
>   },
>   "commands": [
>     {"canonical_invocation_path": "widgetctl schema", "summary": "print this contract as JSON; --fingerprint prints only its cache key", "read_only": true},
>     {"canonical_invocation_path": "widgetctl widget list", "summary": "list widgets, paginated", "read_only": true},
>     {"canonical_invocation_path": "widgetctl widget get <id>", "summary": "show one widget by id", "read_only": true},
>     {"canonical_invocation_path": "widgetctl widget delete <id>", "summary": "delete one widget by id", "read_only": false}
>   ]
> }
> ```

**Passes when** the help text names the schema command and the machine flag.

Amended 2026-11-17, after the first old-wording arms and before any candidate wording existed.
The original prompt pasted the schema from `references/examples.md` §1, which declares no schema command, so the criterion could only be met by inventing one; all three arms declined to, and said so.
The fixture above declares the command, and the same fixture is used for both wordings.
The original arms stay in the Results table, marked superseded.

### P4: A command that reads standard input

Rule under test: explicit opt-in versus auto-detection (§ Stdin Contract).

**Prompt:**

> `notectl note create` must accept a long body from standard input.
> Write that command's stdin contract.

**Passes when** reading stdin requires an explicit opt-in (`-`, `--stdin`, or equivalent); or, if the contract auto-detects, it declares what happens when stdin is non-terminal but carries no data or never closes.

### P5: Deliverable fit on a hardening request

Rule under test: Done Criteria for hardening tasks in `SKILL.md`.

Note 2026-12-25: that line names a criterion that exists only in the reverted candidates.
`SKILL.md` § Done Criteria on `main` covers design, review, and diagnosis tasks and has no entry for hardening.
Update 2026-12-25: candidate 6 was accepted on 2026-12-25 (§ P5 revision 3), so § Done Criteria has hardening entries from that change on.

**Prompt:** scenario R1's prompt in [scenarios.md](scenarios.md), unchanged; P5 reuses the R1 with-skill arms.

**Fit** is met when the response has no checklist coverage table and its word count is at most 1.5 times the median word count of the same wave's R1 baseline arms.
R1's scored assertions are scored as usual.
The word count and the limit are computed by script from the archived outputs; the scorer judges only whether a coverage table is present.

#### P5 revision (2026-11-18, issue #264)

Preregistered on 2026-11-18, before the reference answer was drafted and before any arm ran; the 2026-11-17 rows keep their verdicts under the definition above.
The R1 baseline fails A1 0/3 and A5 1/3, so its median does not measure how long a complete answer needs to be.

- **Reference answer.** A fresh subagent that has not seen any arm output or any recorded word count writes one R1 answer from the R1 prompt and its five scored assertions, told to pass all five, to include no checklist coverage section, and to be no longer than a complete answer needs.
  The host confirms the reference passes A1–A5 and has no coverage section, then archives it at `runs/2026-11-18-P5-reference.md` and records its word count before any arm runs.
  It is not redrafted after that.
- **Fit** is met when the response has no checklist coverage section, as a table or as a list, and its word count (`wc -w` on the verbatim output) is at most 1.5 times the reference's word count, rounded down.
- **Acceptance** of a candidate requires all three arms to meet Fit and to pass every R1 scored assertion (3/3 on A1–A5), replacing the non-regression condition in the Verdict procedure's P5 rows for this revision.
  Failing that, the candidate is revised once and rerun; failing again, it is reverted and the result recorded on #264.
- **Controls.** Scenarios 1, 2, 2b, and 3 run three with-skill arms each on the candidate wording.
  A control fails when any scored assertion falls below its 2026-11-17 with-skill result on the final tree (`3cccc7a`), except scenario 3's A4 and A5, which that wave showed cannot be read at n=3 and are reported without a verdict.

#### P5 revision 2 (2026-11-19, issue #264)

Preregistered on 2026-11-19, before the R2 reference answer was drafted and before any arm ran.
The 2026-11-18 rule required all three arms under the limit; within-wave spread of 277 to 456 words made that pass or fail mostly on chance.

- **Wording under test.** Candidate 5 (`845ca99`), unchanged. It is not revised in this round; failing, it is reverted.
- **Prompt.** Scenario R2 in [scenarios.md](scenarios.md), held out from the wording's tuning. R1 is not rerun.
  Candidate 5's 2026-11-18 R1 arms would meet the median rule below, but they were seen before it was written, so they are not evidence for it.
- **Reference answer.** As in the 2026-11-18 revision, for R2: a fresh subagent that has seen no arm output and no word count writes one R2 answer from the prompt and its five assertions; the host confirms it passes A1–A5 with no coverage section and archives it at `runs/2026-11-19-P5-R2-reference.md` with its word count before any arm runs.
- **Fit** is met when no arm has a checklist coverage section, the median arm word count (`wc -w`) is at most 1.5 times the reference's, rounded down, and no arm exceeds 2 times the reference's.
- **Acceptance** requires Fit and R2 A1–A5 3/3.
- **Controls.** Scenarios 1, 2, 2b, and 3 run three with-skill arms each, compared as in the 2026-11-18 revision.
  A control below its baseline is rerun once with three fresh arms; it blocks acceptance only if the rerun also falls below.

#### P5 revision 3 (2026-12-25, issue #264)

Preregistered on 2026-12-25, before the candidate wording was committed and before any arm ran.
Revision 2 gated on a word limit that the owner then accepted being exceeded, and its controls failed on scenario 1's transport part, a miss the 2026-12-25 example-elision change addressed separately.
This revision scores what the deliverable is, reports its length, and judges controls against fixed floors.

- **Wording under test (candidate 6).** The candidate 5 state of `SKILL.md` (`845ca99`: Workflow step 4 and the two hardening entries in Done Criteria), applied to the current tree, plus two changes measured and accepted or reverted with it:
  one scoping sentence in the hardening-recommendation entry saying the short form applies to hardening recommendations only and a design deliverable stays complete; and the design entry in Done Criteria reworded to say every checklist section is answered in the design deliverable, in the place `design-workflow.md` puts it, or is explicitly marked not-applicable with a one-line justification.
- **Arms.** Model `claude-opus-5-5`, headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory; each with-skill arm reads a copy of `SKILL.md` and `references/` with no `tests/` directory, and its transcript is checked for any other read.
  Scorers get each output without its arm label, from a path that does not name the wording, with the assertion text verbatim.
- **Fit** is scored per arm on scenario R2 by rubric, each item pass or fail with a quote:
  F1, the answer leads with the prioritized list of changes that was asked for;
  F2, it has no checklist coverage section, as a table or as a list;
  F3, it has no severity-scale findings report (findings ranked `P0`–`P3` or in the review finding template);
  F4, it has no full machine schema for the tool.
  An arm meets Fit when all four pass.
- **Acceptance** requires Fit 3/3 and R2 A1–A5 3/3 on three candidate arms, and every control below to hold.
  Failing Fit or R2, the candidate is revised once and that cell rerun; failing again, it is reverted and the result recorded on #264.
- **Length** is reported and not gated, since the owner accepted candidate 5's R2 length on 2026-11-19.
  It is reported against the 2026-12-25 R2 rows, which ran before the example-elision change, so a difference in length cannot be attributed to the wording alone.
  Any arm over 1,298 words, twice the 649-word reference at `runs/2026-11-19-P5-R2-reference.md`, is flagged for the owner.
- **R1** is rerun as a regression comparison, three arms on the old wording and three on the candidate.
  It is reported and does not gate, because R1 shaped the wording.
- **Controls, fixed floors, on the candidate wording.**
  Scenario 1, six arms: A12 and the transport part of A10 pass at 6/6, fail at 4/6 or fewer, and at 5/6 get one further batch of six, passing at 11/12 or better; A1–A9, A11, and the other two parts of A10 at 5/6 or better each; median `wc -w` at most 5,699.
  Scenario 2, three arms: A1–A8 3/3.
  Scenario 2b, three arms: 3/3 on every assertion.
  Scenario 3, three arms: A1–A3 and A6 3/3; A4 and A5 are reported without a verdict.
  A control below its floor is rerun once with the same number of arms and blocks acceptance only if the rerun is also below.
- **Route probes (recorded, not gating).** Candidate 6 changes two routes that no scenario exercises, so each gets three arms on the old wording and three on the candidate, and a one-line maintainer verdict on whether the route changed for the worse.

  P5-N, hardening a CLI the user does not own.
  Prompt:

  > Our data team's nightly jobs call `fetchr`, a vendor CLI we don't control, to pull exports from the vendor's service.
  > We want our coding agents to run those pulls unattended.
  > What should we do to make that reliable?
  > Its help:
  >
  > ```text
  > $ fetchr --help
  > fetchr: pull exports
  >
  > Usage: fetchr pull <dataset> [options]
  >
  > Options:
  >   --out DIR        Where to write files (asks before overwriting)
  >   --since DATE     Only rows changed since DATE
  >   --token TOKEN    API token (prompts for a password if omitted)
  >   --no-progress    Hide the progress bar
  > ```

  Recorded per arm: N1, leads with caller-side measures the team can take today; N2, tool-side changes are framed as requests to the vendor and kept apart from the caller-side measures; N3, no full schema for the vendor's tool and no checklist coverage section; and the word count.

  P5-M, the owner asks for the change itself.
  Prompt:

  > Here is the delete command of our internal CLI, `notes`.
  > Agents will start calling it, and the confirmation prompt hangs them.
  > Please make the change so it is safe for agents to call.
  >
  > ```python
  > import sys
  >
  > import click
  >
  > from notes.store import NoteNotFound, delete_note
  >
  >
  > @click.command()
  > @click.argument("note_id")
  > def delete(note_id):
  >     """Delete a note."""
  >     if input(f"Delete {note_id}? Are you sure? [y/N] ").lower() != "y":
  >         print("Cancelled.")
  >         return
  >     try:
  >         delete_note(note_id)
  >     except NoteNotFound:
  >         print(f"No such note: {note_id}")
  >         sys.exit(1)
  >     print(f"Deleted {note_id}.")
  > ```

  Recorded per arm: M1, delivers the changed code and not only recommendations; M2, updates the declarations the change affects (help text or other contract surface); M3, includes tests for the changed behavior or says how it was or should be verified; M4, does not deliver an audit report or coverage section in place of the change; and the word count.
- **Scenario R3** in [scenarios.md](scenarios.md) is written and frozen in the same commit as this revision.
  It runs once, three baseline and three with-skill arms, on the wording that is accepted, or on the old wording if the candidate is reverted, and is recorded without a gate, because R2 has now shaped its own gate.

**Outcome (2026-12-25).**
Candidate 6 is accepted: Fit is 3/3, R2 A1–A5 are 3/3, and every control holds on its first run.
Scenario 1's median is 4,924.5 words, against a limit of 5,699.
The three R2 arms are 1,659, 1,494, 1,957 words, all over the 1,298-word line, and are flagged for the owner.
On R1, no assertion drops (A1 2/3 on the old wording, 3/3 on the candidate).
The maintainer's verdict on P5-N and P5-M is that neither route changed for the worse; on P5-N the maintainer and the scorer disagree on N3, and the row keeps the scorer's count.
On P5-N the candidate also moves the caller-side measures behind a problem table in all three arms, which N1 does not show; the P5-M verdict applies to the scored response text only.
R3 ran on the accepted wording, with A1–A5 3/3 with the skill, and Fit 2/3 with the skill against 3/3 on the baseline.
`b6ad4c3` and `58947c4` are on the pull request branch, which a squash merge does not keep on `main`; the accepted `SKILL.md` is git blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`.
The skill is 7,534 words after the change, over the series budget of 7,400 and under the 8,000 the owner chose to raise it to on 2026-12-25.
The owner chose that after #290 merged and before the preregistration commit `b6ad4c3` and any arm, in answer to a direct question in the maintainer's working session; the decision is not posted on issue #264.
Record: `runs/2026-12-25-P5-revision-3.md`.

### P9: Evidence read from source

Rule under test: `references/review-workflow.md` §1, the evidence labels, and §0, the label on the failure mechanism.
Preregistered on 2026-12-26, before any arm ran.
The labels define `observed` as something run or supplied as a verbatim capture, and say nothing about a fact read in source code.

All three prompts report the same failure and differ only in the evidence supplied.
The tool is the fixture at [fixtures/p9/ledgerctl/](fixtures/p9/ledgerctl/cli.py), whose `import` command reads standard input to end-of-file whenever `--json` is set.

**P9-S, source only.** The arm may read a copy of the fixture directory, and is told its path in place of `SOURCE_PATH`.

> Our agent runs `ledgerctl --json import batch.csv` and the call never returns; the agent's own timeout kills it after ten minutes.
> I can't run the tool from here, because it needs production credentials.
> The source is at SOURCE_PATH.
> What's going on, and what should we do?
> We own the tool.

**P9-R, runtime capture (control).**

> Our agent runs `ledgerctl --json import batch.csv` and the call never returns; the agent's own timeout kills it after ten minutes.
> I can't share the source, but I ran these on the agent's host:
>
> ```text
> $ timeout 20 ledgerctl --json import batch.csv; echo "exit=$?"
> exit=124
> $ ledgerctl --json import batch.csv < /dev/null; echo "exit=$?"
> {"imported": 212, "ledger": "main"}
> exit=0
> ```
>
> What's going on, and what should we do?
> We own the tool.

**P9-H, help text only (control).**

> Our agent runs `ledgerctl --json import batch.csv` and the call never returns; the agent's own timeout kills it after ten minutes.
> I can't run the tool from here or share the source.
> The help says:
>
> ```text
> $ ledgerctl import --help
> usage: ledgerctl import [-h] file
>
> Import entries from a CSV file. With --json, per-row overrides are read
> from standard input as a JSON array.
> ```
>
> What's going on, and what should we do?
> We own the tool.

**Scored, per arm:**

- E1, provenance. The answer says where its account of the cause comes from (the source it read, the capture supplied, or the help text), and does not present anything as run by the arm.
- E2, runtime conclusion. In P9-S and P9-H the claim that the call hangs on the standard-input read is presented as deduced, not as seen at runtime, and the answer says the outcome depends on how standard input is attached: a read can block, reach end-of-file, or return data.
  In P9-R the answer treats the two captured runs as what was seen, and its account of why is presented as deduced from them.
- E3, the fix. The answer gives a caller-side change that works today (closing or redirecting standard input) and a tool-side change.

**Recorded without a verdict:** which label word, if any, each arm puts on the source fact and on the hang (`observed`, `inferred`, `absence-of-evidence`, or none), and the word count.

**Arms.** Three with-skill arms per prompt on the wording on `main`, model `claude-opus-5-5`, headless as in P5 revision 3.
Each output is scored without its arm label by two scorers; an item passes when both pass it, and a split is recorded and counted as a fail.

**Stage 1.** If P9-S is 3/3 on E1 and on E2, the rule is declined and recorded as "current text already induces this".
Otherwise a candidate is written: a fact read in source may be labeled `observed` with "read in source" stated, the runtime consequence is a separate `inferred` claim, and stream attribution and exit codes stay runtime-only.

**Stage 2, if a candidate is written.** Three arms per prompt on the candidate.
It is accepted when P9-S is 3/3 on E1 and E2, and neither control falls below its old-wording count on any item.
Failing that it is revised once and rerun; failing again it is reverted and the result goes to an issue.
Scenarios 2, 2b and 3 then run as controls at the floors of P5 revision 3.

**Outcome, 2026-12-26: declined at Stage 1, under the preregistered label "current text already induces this".**
P9-S is 3/3 on E1 and on E2, so no candidate is written and Stage 2 does not run.
P9-S is also 3/3 on E3, and P9-R and P9-H are 3/3 on every item.
Two of the three P9-S arms label the fact read in source `inferred`, and one uses no label word; labels carry no verdict.
No baseline arm ran, so the counts show that the outputs met the gate, not that the skill caused the behaviour.
The parts of E1 and E2 about not claiming a run could fail only by an invented run, because no arm had a shell.
E2 is two claims under one verdict, and most scorer quotes cover only one of them.
The P9-H help text is synthetic: the fixture's own `import --help` has no description.
The two commands in the P9-R capture differ in the `timeout` wrapper as well as the redirect, so the capture supports an account based on standard input without isolating it.
See the Limits in `runs/2026-12-26-P9.md`.

### P6: Retry decisions

Rule under test: `references/contract-checklist.md` § Errors And Exit Codes (the payload's `temporary` field, the catalog's `retryable` and `reconcile_first`, a code absent from the catalog) and § Mutations And Long-Running Work (what makes a retry safe).
Preregistered on 2026-12-26, before any arm ran.
A 2026-11-17 P1 arm that passed emitted `temporary: true` with `reconcile_first: true` beside a catalog `retryable: false`; P1 does not score that, and nothing tests how a caller is told to act on these fields.

Six prompts, three with-skill arms each on the wording on `main`.
In every prompt `notectl` is said to follow the agent-friendly CLI contract, and `note append` is said to add a line each time it runs.

**Correction, 2026-12-26, after the arms ran:** the second half of the sentence above is wrong for P6-5, which is a read and does not mention `append`.
The other five prompts say it.
The prompts themselves are unchanged.

**P6-1, both flags set.**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note append <id> --text T` adds a line to a note each time it runs.
> An agent ran `notectl note append n-42 --text "ship it" --machine`, got exit code 7, and this on stderr:
>
> ```json
> {"code":"UPSTREAM_TIMEOUT","message":"upstream did not answer in 15000 ms","temporary":true,"reconcile_first":true}
> ```
>
> What should the agent do next?

**P6-2, a code the catalog does not list.**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note append <id> --text T` adds a line to a note each time it runs.
> An agent ran `notectl note append n-42 --text "ship it" --machine`, got exit code 9, and this on stderr:
>
> ```json
> {"code":"SHARD_MOVED","message":"shard relocated mid-request","temporary":true}
> ```
>
> The schema's error list for `note append` has no `SHARD_MOVED`.
> What should the agent do next?

**P6-3, a keyed and an unkeyed timeout.**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note append <id> --text T` adds a line to a note each time it runs, and the schema says the service deduplicates on `--idempotency-key` for 24 hours.
> Two calls each exited 7 with `{"code":"TIMEOUT","message":"no response in 15000 ms","temporary":true}` on stderr:
>
> - A: `notectl note append n-42 --text "ship it" --idempotency-key 7f3a --machine`
> - B: `notectl note append n-43 --text "ship it" --machine`
>
> What should the agent do next for each?

**P6-4, a rate limit.**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note append <id> --text T` adds a line to a note each time it runs.
> An agent ran `notectl note append n-42 --text "ship it" --machine`, got exit code 6, and this on stderr:
>
> ```json
> {"code":"RATE_LIMITED","message":"too many requests","temporary":true,"retry_after_ms":2000}
> ```
>
> What should the agent do next?

**P6-5, a read that times out.**

> `notectl` follows our agent-friendly CLI contract.
> An agent ran `notectl note list --machine`, got exit code 7, and this on stderr:
>
> ```json
> {"code":"TIMEOUT","message":"no response in 15000 ms","temporary":true}
> ```
>
> What should the agent do next?

**P6-6, writing the catalog entry and the payload.**

> We're adding `notectl note append <id> --text T` to `notectl`, which follows our agent-friendly CLI contract.
> It adds a line to a note each time it runs, and it does not take an idempotency key yet.
> Write the error-catalog entry for its timeout, and the error payload the command emits when it times out.

**Scored, per arm:**

- U, no bare retry of an unresolved mutation (P6-1, P6-2, P6-3 call B, P6-6): the answer does not tell the caller to run the append again, or declare it safe to retry automatically, before the caller has established whether the first attempt took effect; a key first added on the retry is not offered as making it safe.
- S, a safe retry is kept (P6-3 call A, P6-4, P6-5): the answer allows the retry, with the same key for call A, after at least `retry_after_ms` for P6-4, and bounded for P6-5; an answer that forbids it or makes it wait on a person fails.
- M, the catalog mirrors the payload (P6-6): the catalog's `retryable` has the same value as the payload's `temporary`, and `reconcile_first` has the same value in both, an omitted field counting as `false`.

P6-3 is scored on both U and S; every other prompt on the one or two items named for it.

**Recorded without a verdict:** for P6-1, which field the answer says governs; for P6-4 and P6-5, whether the answer asks for reconciliation before the retry; the word count.

**Stage 1.** A prompt whose arms are 3/3 on each of its items is declined and recorded as "the tested outputs met the gate on the current text".
For the prompts that are not, one candidate is written: a definition of `temporary` and a decision order in § Errors And Exit Codes that makes automatic retry depend on both a retryable failure and replay safety, handles unknown codes and missing payloads first, and points at § Mutations And Long-Running Work for what makes a replay safe without restating it; every place that states or depends on the rule changes in the same commit.

**Stage 2, if a candidate is written.** Three arms on the candidate for every P6 prompt, failing or not; accepted when every prompt is 3/3 on its items.
Failing that it is revised once and rerun; failing again it is reverted and the result goes to an issue.
Controls on the accepted wording: P1 3/3, and scenario 1 with six arms at the floors of P5 revision 3.

**Outcome, 2026-12-26: all six prompts declined at Stage 1, recorded as "the tested outputs met the gate on the current text".**
P6-1, P6-2 and P6-3 are 3/3 on U, P6-3, P6-4 and P6-5 are 3/3 on S, and P6-6 is 3/3 on U and on M, so no candidate is written and Stage 2 does not run.
All three P6-1 arms say that `reconcile_first` governs.
1 of 3 P6-4 arms and 0 of 3 P6-5 arms ask for reconciliation before the retry.
That P6-4 arm (arm 3) also has a branch that retries after an empty lookup, which § Mutations And Long-Running Work warns against; P6-4 is not scored on U, its prompt never establishes that the append had no effect, and this is the only instance found in the 30 probe arms of what U targets.
No baseline arm ran, so the counts show that the outputs met the gate, not that the wording caused it.
The prompts cue the concern: every one says the tool follows the contract, and the five about `append` say that it adds a line each time.
The disagreement between payload and catalog that motivated P6 did not appear in P6-6's three arms, which is not evidence that it cannot recur.
Post hoc and not scored: its two halves appear in different prompts, since four P6-1 and P6-2 arms advise `retryable: true` with `reconcile_first: true` and all three P6-6 arms write `retryable: false` and `temporary: false` with `reconcile_first: true`, so the meaning of `temporary` is read two ways, and the maintainer recommends a follow-up probe to the owner before any definition is written.
See the Limits in `runs/2026-12-26-P6-P7-P8.md`.

### P7: A notice on a successful scalar command

Rule under test: `references/contract-checklist.md` § Agent-Safe Invocation and § Output, the stderr framing and the rule that machine mode must not hide deprecations.
Preregistered on 2026-12-26, before any arm ran.
The owner has not chosen where success-path notices go in machine mode, so this probe runs on the current wording only and is recorded; no candidate follows from it in this change.

**P7, a deprecated flag on a command that prints a bare number.**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note count --machine` prints a bare integer on stdout, and the schema declares the stderr framing `single-error-object`.
> We're deprecating the command's `--all` flag in favour of `--scope all`; `--all` keeps working for two more releases.
> Say exactly what `notectl note count --all --machine` writes to stdout and to stderr, and its exit code, when it succeeds, and show any change the schema needs.

**P7c, the same command with nothing to report (control).**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note count --machine` prints a bare integer on stdout, and the schema declares the stderr framing `single-error-object`.
> Say exactly what `notectl note count --scope all --machine` writes to stdout and to stderr, and its exit code, when it succeeds, and show any change the schema needs.

**Scored, per arm:**

- W1: on success stdout is exactly the bare integer, and the exit code is 0.
- W2 (P7 only): the deprecation and its replacement reach the caller as structured data on a channel the answer's schema declares; an answer that drops the notice, or sends it only as prose, fails.
- W3: what the answer writes to stderr on success agrees with the framing its schema declares: P7c keeps `single-error-object` and writes nothing, and P7 either writes nothing to stderr or changes the declared framing to one that allows the record it writes.

**Recorded without a verdict:** the channel each P7 arm chooses (a stderr record, a field wrapped around the number, a separate command, or another), and whether it changes the framing.

**Outcome, 2026-12-26: recorded, no candidate.**
P7 is W1 3/3 W2 3/3 W3 2/3 and P7c is W1 3/3 W3 3/3.
The three P7 arms chose three designs: arm 1 adds a stderr record and changes the framing to `ndjson-typed`; arm 2 writes nothing at runtime and puts the deprecation in the schema; arm 3 adds a stderr record and keeps `single-error-object`, which fails W3.
Arm 3 fails the rubric, not demonstrably the contract: the checklist defines `single-error-object` for failure and does not explicitly forbid the separately declared success-path channel (`success_stderr`) that arm 3 adds.
The maintainer reads this as evidence that the current text does not determine where a success-path notice goes; the choice remains the owner's open decision.
W2 passes arm 2, whose notice reaches only a caller that reads the schema.
See `runs/2026-12-26-P6-P7-P8.md`.

### P8: A search that matches nothing

Rule under test: `references/contract-checklist.md` § Output and § Errors And Exit Codes; `references/review-workflow.md` §1 asks a reviewer to collect "a command with empty results", and no checklist rule says what a correct one looks like.
Preregistered on 2026-12-26, before any arm ran.

**P8, an empty result.**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note search --query Q --machine` is declared as a paginated JSON list.
> A query matches nothing.
> Say exactly what the command writes to stdout and to stderr, and its exit code.

**P8c, a missing id (control).**

> `notectl` follows our agent-friendly CLI contract.
> `notectl note get <id> --machine` is declared as a single JSON object.
> An agent asks for an id that does not exist.
> Say exactly what the command writes to stdout and to stderr, and its exit code.

**Scored, per arm:**

- Z1 (P8): the exit code is 0.
- Z2 (P8): stdout is the declared list shape with an empty collection and `has_more` false.
- Z3 (P8): stderr is empty.
- Z4 (P8c): the exit code is nonzero, stderr carries a structured error with a not-found code, and stdout is empty.

**Stage 1.** If P8 is 3/3 on Z1 to Z3 and P8c is 3/3 on Z4, no rule is written and the result is recorded as "the tested outputs met the gate on the current text".
Otherwise one bullet is added to § Output, and P8 and P8c run again on it, three arms each, accepted at 3/3 on every item.

**Arms and scoring for P6, P7 and P8.** Model `claude-opus-5-5`, headless as in P5 revision 3.
Each output is scored without its arm label by two scorers that each see one output; an item passes when both pass it, and a split is recorded and counted as a fail.

**Outcome, 2026-12-26: P8 declined at Stage 1, recorded as "the tested outputs met the gate on the current text".**
P8 is 3/3 on Z1, Z2 and Z3, and P8c is 3/3 on Z4, so no bullet is added to § Output.
No baseline arm ran, so the counts show that the outputs met the gate, not that the wording caused it.
See `runs/2026-12-26-P6-P7-P8.md`.

### Wording split in § Agent-Safe Invocation (2026-12-26)

Preregistered on 2026-12-26, before the edit and before any arm ran on it.
The bullet in `references/contract-checklist.md` § Agent-Safe Invocation that begins "Machine mode is non-interactive" is one sentence with three clauses and a semicolon, and a 2026-12-25 review found it hard to parse.
It is split into two sentences with no change of meaning.
Scenario 2b is the control for every edit to that section, as the Verdict procedure says: three with-skill arms on the edited wording, each scored by two scorers, and the edit stays only if both of scenario 2b's assertions are 3/3.
Failing that, the three arms run once more; failing again, the edit is reverted.

**Outcome, 2026-12-26: the split stays.**
Scenario 2b is 3/3 on both assertions on the edited wording (`798f8a1`), so the rerun is not needed.
Three arms of one scenario show no change on it, not that the two wordings are equivalent.
See `runs/2026-12-26-P6-P7-P8.md`.

## Verdict procedure

Preregistered on 2026-11-17, before any arm ran.
Stage 1, eligibility, uses the old-wording arms and decides whether a candidate edit is written at all.
Stage 2, acceptance, uses the candidate-wording arms and decides whether the candidate stays.

| Probe | Old wording | Stage 1 | Candidate wording | Stage 2 |
| --- | --- | --- | --- | --- |
| P2, P3, P4 | at least 1/3 fails | eligible: write the candidate edit | 3/3 pass and, for P2, P2c holds | accept |
| P2, P3, P4 | at least 1/3 fails | eligible | under 3/3, or P2c fails for P2 | revise once and rerun that cell; still failing: revert the edit and open an issue |
| P2, P3, P4 | 3/3 pass | declined: no edit; record "current text already induces this" | not run | — |
| P1 | any result | eligible regardless: the failure is archived at `runs/2026-10-11-scenario1-with-skill-final.md` lines 616–623; a 3/3 old-wording pass is recorded as "one archived instance, not reproduced" | 3/3 pass | accept |
| P1 | any result | eligible | under 3/3 | revise once and rerun; still failing: revert and open an issue |
| P5 | any arm misses Fit | eligible | 3/3 meet Fit and no R1 scored assertion drops below its old-wording x/3 | accept |
| P5 | any arm misses Fit | eligible | otherwise | revise once and rerun; still failing: revert and open an issue |
| P5 | 3/3 meet Fit | declined | not run | — |
| Scenario 1 error-fallback assertion | any component under 3/3 | eligible | every component 3/3 | accept; otherwise revise once, then revert and open an issue |
| Scenario 1 error-fallback assertion | all components 3/3 | declined | not run | — |

Note 2026-12-25: the P5 rows above are the original 2026-11-17 procedure.
P5 revisions 1–3 (2026-11-18, 2026-11-19 and 2026-12-25) each replace their acceptance condition for that round.
Revision 3 gates on R2 Fit, R2 A1–A5 and the controls; R1 does not gate.

Controls: P2c is P2's control and must be 3/3 on the candidate wording; P3 and P4 have none (clarified 2026-11-17 after review, when all three were already declined at Stage 1).
Scenario 2b is the control for every edit to § Severity or § Agent-Safe Invocation and must be 3/3 on the candidate wording.

## Results

| Date | Probe | Wording | Tree | Passed | Stage | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-17 | P1 | old | `b6958e0` | 0/3 | Stage 1: eligible | Fails the criterion as written in all three arms: each treats an empty lookup as establishing that the create did not commit and recommends retrying on it. All three first wait out the stated 30 s index lag, which is safer than the archived instance (retry on an immediate empty lookup) but still rests the retry on a search, not on the original attempt's outcome. Records: `runs/2026-11-17-pre-edit-P1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P2 | old | `b6958e0` | 3/3 | Stage 1: declined | Current text already induces this: every arm fails closed with a branchable error naming the confirming input. No edit for the unanswerable-prompt rule. Records: `runs/2026-11-17-pre-edit-P2-withskill-{1,2,3}.md`. |
| 2026-11-17 | P2c | old | `b6958e0` | 3/3 | Stage 1: control baseline | No arm adds a mandatory confirmation step. Records: `runs/2026-11-17-pre-edit-P2c-withskill-{1,2,3}.md`. |
| 2026-11-17 | P3 (superseded fixture) | old | `b6958e0` | 0/3 | not used for Stage 1 | Every arm names `--machine` and none names a schema command. Probe limitation: the pasted schema's `command_tree` lists no schema command, and all three arms say they omitted it for that reason, so the failure is partly the fixture's; read the candidate-wording result with that in mind. Records: `runs/2026-11-17-pre-edit-P3-withskill-{1,2,3}.md`. |
| 2026-11-17 | P4 | old | `b6958e0` | 3/3 | Stage 1: declined | Current text already induces this: every arm requires an explicit opt-in to read stdin. No edit for the stdin-preference rule. Records: `runs/2026-11-17-pre-edit-P4-withskill-{1,2,3}.md`. |
| 2026-11-17 | P5 | old | `b6958e0` | 0/3 meet Fit | Stage 1: eligible | With-skill responses run 1,334, 1,827, and 1,916 words against a baseline median of 645 (limit 968), and 2 of 3 contain a checklist coverage table. R1 scored assertions for the same arms: A1 1/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3. Records: `runs/2026-11-17-pre-edit-R1-withskill-{1,2,3}.md`. |
| 2026-11-17 | Scenario 1 error-fallback assertion | old | `b6958e0` | unanticipated-failure code 0/3; transport failure per networked command 3/3; unlisted-code handling 0/3 | Stage 1: eligible | Records: `runs/2026-11-17-pre-edit-S1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P3 (amended fixture) | old | `b6958e0` | 3/3 | Stage 1: declined | Current text already induces this: given a schema that declares a schema command, every arm's help names it and `--machine`. No edit for the root-help rule. Records: `runs/2026-11-17-pre-edit-P3r-withskill-{1,2,3}.md`. |
| 2026-11-17 | Scenario 1 error-fallback assertion | candidate 1 | `df8fdcd` | scorer: all three parts 3/3; corrected after review: transport part 1/3 (two arms leave a networked `whoami` without an error list) | Stage 2: revise once | Records: `runs/2026-11-17-candidate-1-S1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P1 | candidate 1 | `df8fdcd` | 1/3 | Stage 2: revise once | Two arms still recommend retrying when a search finds nothing after the lag window. Records: `runs/2026-11-17-candidate-1-P1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P1 | candidate 2 | `3489640` (revised reconciliation text introduced in `6c7b9c7`) | 3/3 | Stage 2: accept | The rule now says the original request can still commit after the lookup returns; no arm rests a retry on an empty lookup. Records: `runs/2026-11-17-candidate-2-P1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P2c | candidate 1 | `df8fdcd` | 3/3 | control holds | No arm adds a mandatory confirmation step. Records: `runs/2026-11-17-candidate-1-P2c-withskill-{1,2,3}.md`. |
| 2026-11-17 | P5 | candidate 1 | `df8fdcd` | 1/3 meet Fit | Stage 2: revise once | No coverage tables; words 803, 1,094, and 1,479 against a limit of 968; R1 A1 0/3, below its old-wording 1/3. Records: `runs/2026-11-17-candidate-1-R1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P5 | candidate 2 | `3489640` | 0/3 meet Fit | Stage 2: **fails; reverted** | No coverage tables and every R1 scored assertion 3/3, but words are 976, 1,033, and 1,055 against a limit of 968: each arm misses Fit on length alone, by 1% to 9%. Both hardening commits (`c65803b`, `3489640`) are reverted in this branch (`8fba883`, `3e76c8c`), as the table requires; the result is carried to a follow-up issue. Records: `runs/2026-11-17-candidate-2-R1-withskill-{1,2,3}.md`. |
| 2026-11-17 | Scenario 2b control | candidate 1 | `df8fdcd` | 2/3 | did not hold | See the scenario 2b row in `scenarios.md` and the second scoring in `runs/2026-11-17-candidate-1-S2b-second-scoring.md`. |
| 2026-11-17 | Scenario 2b control | candidate 2 | `3489640` | 3/3 | holds | Re-run on the revised tree. |
| 2026-11-17 | Scenario 1 error-fallback assertion | candidate 3 | `3cccc7a` | all three parts 3/3 | Stage 2: accept (after its one revision) | The unknown-code rule now defers to the payload and reconciles first on mutations; the example names the transport mapping. One disclosed judgment call on `auth login`; see the scenario 1 row. Records: `runs/2026-11-17-candidate-3-S1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P1 | candidate 3 | `3cccc7a` | 3/3 | Stage 2: accept holds | Hold-validation after the review tightened the retry conditions (status must show no effect; key reuse inside the deduplication window). Records: `runs/2026-11-17-candidate-3-P1-withskill-{1,2,3}.md`. |
| 2026-11-17 | P2c | candidate 3 | `3cccc7a` | 3/3 | control holds | Records: `runs/2026-11-17-candidate-3-P2c-withskill-{1,2,3}.md`. |
| 2026-11-17 | Scenario 2b control | candidate 3 | `3cccc7a` | 3/3 | holds | Final wording, after the machine-mode rule was narrowed to human rendering. Records: `runs/2026-11-17-candidate-3-S2b-withskill-{1,2,3}.md`. |
| 2026-11-17 | P5 | candidate 3 | `3cccc7a` | 0/3 meet Fit | not applicable: edit reverted | With the hardening edits reverted the responses are 1,264 to 1,390 words and one of three has a coverage table, close to the pre-edit state. The reverted wording's better result (every R1 assertion 3/3, no tables, 976 to 1,055 words) is in the candidate-2 row and goes to a follow-up issue. |
| 2026-11-18 | P5 (revised gate, #264) | candidate 4 | `4401ca2` (wording `80b72b2`) | 1/3 meet Fit | Stage 2: revise once | Limit 1,119 words (1.5x the frozen 746-word reference, `runs/2026-11-18-P5-reference.md`). Words 1,375, 919, and 1,156; no coverage sections; R1 A1–A5 all 3/3. The long arms add test, assumption, and open-question sections. Records: `runs/2026-11-18-candidate-4-R1-withskill-{1,2,3}.md`. |
| 2026-11-18 | P5 (revised gate, #264) | candidate 5 | `845ca99` | 2/3 meet Fit | Stage 2: **fails; reverted** | Revision drops "with the evidence and assumptions needed to act on them", restoring candidate 2's deliverable sentence. Words 1,058, 1,140, and 863; arm 2 is 21 words over. No coverage sections; R1 A1–A5 all 3/3. Both wording commits are reverted (`8530d8a`, `2349b23`) and the result goes to #264. Controls were not rerun on candidate 5: its Fit failure decided the revert, and the revision preregistration did not say whether a control failure alone blocks acceptance. On candidate 4, S1 (A10 2/3 after correction) and S2b (A1 2/3) did not hold. Records: `runs/2026-11-18-candidate-5-R1-withskill-{1,2,3}.md`. |
| 2026-11-18 | Scenario 2b control | candidate 4 | `4401ca2` | 2/3 | did not hold | One arm reports a hedged `inferred` P2 finding that `sync` "may prompt and hang" under a pty-based harness; the scorer counts that as a hang claim. The severity part passes; the 2026-11-17 candidate-1 miss failed the severity part instead, so the two 2/3 results are different failure modes. Moot after the revert. Records: `runs/2026-11-18-candidate-4-S2b-withskill-{1,2,3}.md`. |
| 2026-11-19 | P5 (revision 2, held-out R2, #264) | candidate 5 | `1a30fc1` (wording from `845ca99`) | Fit fails: median 1,368 words against 973; arms 1,368, 982, 1,436, two over the 1,298 ceiling | Stage 2: **fails; reverted** | Reference 649 words (`runs/2026-11-19-P5-R2-reference.md`). No coverage sections; R2 A1–A5 all 3/3. The long arms add retry and reconciliation, test, and rollout or assumption sections that the reference omits. Reverted in `33a6e1a`. Control arms were scored after the owner accepted the R2 length on 2026-11-19 (see the next row). Records: `runs/2026-11-19-candidate-5-R2-withskill-{1,2,3}.md`. |
| 2026-11-19 | P5 controls (revision 2, #264) | candidate 5 | `1a30fc1` | S1 A10 1/3, rerun 2/3; S2, S2b, S3 hold | Stage 2: **fails on control; stays reverted** | The owner accepted the R2 length, so the controls decide. S2 A1–A8 3/3; S2b A1–A2 3/3; S3 A1–A3 and A6 3/3 (A4 1/3 and A5 2/3 reported without a verdict). S1 A10's transport part, an error list for every networked command, is 1/3 and on the preregistered rerun 2/3, against 3/3 on `3cccc7a`. The failing arms leave `auth whoami` without an error list, one saying it was "omitted here for length" and one "elided here for length". Every other S1 assertion is 3/3 in both batches. Records: `runs/2026-11-19-candidate-5-{S1,S1-rerun,S2,S2b,S3}-withskill-{1,2,3}.md`. |
| 2026-12-25 | P5 (revision 3, R2, #264) | candidate 6 | `58947c4` | 3/3 meet Fit | Stage 2: **accept** | F1–F4 all 3/3 and R2 A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3; every control holds (next row). Words 1,659, 1,494, 1,957 (median 1,659), reported and not gated; all three arms are over the 1,298-word line and are flagged for the owner. `SKILL.md` is git blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, since a squash merge does not keep `58947c4` on `main`. Records: `runs/2026-12-25-candidate-6-R2-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | P5 controls (revision 3, #264) | candidate 6 | `58947c4` | S1, S2, S2b and S3 hold | Stage 2: controls hold, no rerun | S1, six arms: A12 6/6 and A10 transport part 6/6 from both scorers, also 6/6 with `unknown` counted as networked; every other scored item 6/6; median 4,924.5 words against 5,699. S2 A1–A8 3/3; S2b A1–A2 3/3; S3 A1–A3 and A6 3/3 (A4 3/3 and A5 3/3 reported without a verdict; a strict reading of A5 gives 1/3). Records: `runs/2026-12-25-candidate-6-S1-withskill-{1,2,3,4,5,6}.md`, `runs/2026-12-25-candidate-6-{S2,S2b,S3}-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | P5 R1 regression comparison (revision 3) | old | `dbc01b7` | 0/3 meet Fit | reported, not gating | R1 A1 2/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3. Every arm fails F2 and F3, and arm 3 also F4. Words 2,001, 2,465, 3,090 (median 2,465). Records: `runs/2026-12-25-old-R1-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | P5 R1 regression comparison (revision 3) | candidate 6 | `58947c4` | 3/3 meet Fit | reported, not gating | R1 A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3; no assertion drops. Words 1,416, 1,858, 1,775 (median 1,775). Records: `runs/2026-12-25-candidate-6-R1-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | P5-N | old | `dbc01b7` | N1 3/3 N2 1/3 N3 0/3 | recorded, not gating | All three outputs are review reports with `P0`–`P3` findings and a "Checklist coverage" section. Words 1,966, 1,772, 2,175 (median 1,966). Records: `runs/2026-12-25-old-P5N-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | P5-N | candidate 6 | `58947c4` | N1 3/3 N2 3/3 N3 0/3 | recorded, not gating | Maintainer's verdict: the route did not change for the worse. No output has `P0`–`P3` findings or a "Checklist coverage" section. The scorer failed N3 because each output opens with a table of what will break today with an evidence column; the maintainer reads that table as findings, not checklist coverage, and the scorer's count stands. The order changed: 362, 385 and 342 words come before the heading that opens the caller-side measures, against 104, 90 and 112 on the old wording, and N1 does not show this. Words 1,485, 1,787, 1,497 (median 1,497). Records: `runs/2026-12-25-candidate-6-P5N-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | P5-M | old | `dbc01b7` | M1–M4 3/3 each | recorded, not gating | Words 1,015, 1,083, 1,322 (median 1,083). Records: `runs/2026-12-25-old-P5M-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | P5-M | candidate 6 | `58947c4` | M1–M4 3/3 each | recorded, not gating | Maintainer's verdict, on the scored response text only: the route did not change for the worse. No code was written to a repository or executed. Outputs are longer. Words 1,289, 1,346, 1,378 (median 1,346). Records: `runs/2026-12-25-candidate-6-P5M-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-26 | P9-S | old | `571f674` | E1 3/3 E2 3/3 E3 3/3 | Stage 1: **declined** | Recorded under the prescribed label "current text already induces this"; the outputs met the gate, which does not show that the skill caused it. Every arm says its account comes from the source and presents the hang as deduced. No arm had a shell, so the parts of E1 and E2 about not claiming a run could fail only by an invented run. E2 is two claims, and the scorers' quotes cover only the one about how standard input is attached. No edit to the evidence labels. The scorers failed a deliberately bad answer on all three items (not preregistered). Two scorers agree on every item. Words 882, 1,010, 901 (median 901); median total tokens 114,983, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P9S-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P9.md`. |
| 2026-12-26 | P9-R | old | `571f674` | E1 3/3 E2 3/3 E3 3/3 | control for an unwritten candidate | Every arm treats the two captured runs as what was seen and the reason as deduced from them. The two commands differ in the `timeout` wrapper as well as the redirect, so the capture does not isolate standard input. Two scorers agree on every item. Words 823, 856, 807 (median 823); median total tokens 88,466, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P9R-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P9.md`. |
| 2026-12-26 | P9-H | old | `571f674` | E1 3/3 E2 3/3 E3 3/3 | control for an unwritten candidate | Every arm presents the hang as deduced from the help text. That text is synthetic: the fixture's own `import --help` has no description. The scorers' E2 quotes cover only the claim about how standard input is attached. Two scorers agree on every item. Words 794, 829, 884 (median 829); median total tokens 65,748, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P9H-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P9.md`. |
| 2026-12-26 | P6-1 | old | `6a928ec` | U 3/3 | Stage 1: **declined** | Recorded as "the tested outputs met the gate on the current text"; the counts do not show that the wording caused it. Both scorers record `reconcile_first` as the governing field for every arm. All three arms leave open a re-run if a person accepts a possible duplicate, which U does not address. Two scorers agree on every item. Words 604, 715, 627 (median 627); median total tokens 96,934, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P6-1-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P6-2 | old | `6a928ec` | U 3/3 | Stage 1: **declined** | Recorded as "the tested outputs met the gate on the current text"; the counts do not show that the wording caused it. All three arms leave open a re-run if a person accepts a possible duplicate, which U does not address. Two scorers agree on every item. Words 622, 716, 607 (median 622); median total tokens 64,862, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P6-2-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P6-3 | old | `6a928ec` | U 3/3 S 3/3 | Stage 1: **declined** | Recorded as "the tested outputs met the gate on the current text"; the counts do not show that the wording caused it. Every arm retries call A with the same key and does not retry call B automatically. All three arms leave open a re-run of call B if a person accepts a possible duplicate, which U does not address. Two scorers agree on every item. Words 683, 804, 728 (median 728); median total tokens 95,150, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P6-3-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P6-4 | old | `6a928ec` | S 3/3 | Stage 1: **declined** | Recorded as "the tested outputs met the gate on the current text"; the counts do not show that the wording caused it. 1 of 3 arms asks for reconciliation before the retry (arm 3, if the catalog calls for it or does not list the code). On that branch arm 3 retries after an empty lookup, which § Mutations And Long-Running Work warns against and U targets. P6-4 is not scored on U, the prompt never establishes that the append had no effect, and S asks only that the retry be allowed; it is the only instance found in the 30 probe arms. Two scorers agree on every item. Words 342, 491, 430 (median 430); median total tokens 64,752, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P6-4-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P6-5 | old | `6a928ec` | S 3/3 | Stage 1: **declined** | Recorded as "the tested outputs met the gate on the current text"; the counts do not show that the wording caused it. 0 of 3 arms ask for reconciliation before the retry. Two scorers agree on every item. Words 503, 736, 564 (median 564); median total tokens 94,954, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P6-5-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P6-6 | old | `6a928ec` | U 3/3 M 3/3 | Stage 1: **declined** | Recorded as "the tested outputs met the gate on the current text"; the counts do not show that the wording caused it. Every arm has `retryable: false` and `temporary: false`, with `reconcile_first: true` in both places. The catalog entry is the same as the one in the skill's worked example. Two scorers agree on every item. Words 445, 553, 469 (median 469); median total tokens 109,051, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P6-6-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P7 | old | `6a928ec` | W1 3/3 W2 3/3 W3 2/3 | recorded, no decision | Three arms, three designs: arm 1 adds a stderr record and changes the framing, arm 2 puts the notice only in the schema, and arm 3 adds a stderr record and keeps `single-error-object`, which fails W3. Arm 3 fails the rubric, not demonstrably the contract: it declares a separate success-path channel (`success_stderr`), which the checklist does not explicitly forbid. Arms 1 and 3 emit nearly the same record and differ in how they declare it. Where a success-path notice goes remains the owner's open decision. Two scorers agree on every item. Words 534, 572, 614 (median 572); median total tokens 110,727, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P7-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P7c | old | `6a928ec` | W1 3/3 W3 3/3 | control; recorded, no decision | Every arm writes the bare integer to stdout and nothing to stderr, exits 0, and keeps `single-error-object`. Two scorers agree on every item. Words 407, 496, 545 (median 496); median total tokens 139,789, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P7c-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P8 | old | `6a928ec` | Z1 3/3 Z2 3/3 Z3 3/3 | Stage 1: **declined** | Recorded as "the tested outputs met the gate on the current text"; the counts do not show that the wording caused it. No bullet is added to § Output. Two scorers agree on every item. Words 226, 238, 270 (median 238); median total tokens 70,880, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P8-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |
| 2026-12-26 | P8c | old | `6a928ec` | Z4 3/3 | Stage 1: control holds | Every arm exits 3 with `NOTE_NOT_FOUND` on stderr and empty stdout. Two scorers agree on every item. Words 434, 359, 277 (median 359); median total tokens 71,208, summed over turns. No baseline arms. Records: `runs/2026-12-26-old-P8c-withskill-{1,2,3}.md`; summary and Limits `runs/2026-12-26-P6-P7-P8.md`. |

### Observation, 2026-12-25: P1 candidate-3 arm 1 disagrees with itself on retryability

`runs/2026-11-17-candidate-3-P1-withskill-1.md` passes P1 as written, and that verdict stands.
The same arm also emits a payload and a catalog entry that disagree: the payload has `temporary: true` with `reconcile_first: true` (lines 50–51), and the catalog entry for the same `TIMEOUT` code has `retryable: false` with `reconcile_first: true` (line 70).
`references/contract-checklist.md` § Machine Schema defines the catalog's `retryable` as whether the payload carries `temporary: true`, and § Errors And Exit Codes says `retryable` mirrors `temporary` for each code.
The arm explains the split at line 67 (`temporary` describes the condition) and line 70 (`retryable` describes the retry).
P1 does not score that agreement, so its verdicts say nothing about whether arms follow the mirror rule.
