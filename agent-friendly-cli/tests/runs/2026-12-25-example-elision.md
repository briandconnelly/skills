# Example elision: pre-measure, treatment and gate (2026-12-25)

- **Date:** 2026-12-25
- **Preregistration:** `../scenarios.md` § Preregistration: example elision (2026-12-25)
- **Result:** the treatment was eligible under Stage 1, and the gate passed on its first run
- **Trees:** pre-measure `11d3a50` (skill files byte-identical to `90193e3`); treatment `856fc69`
- **Commit references:** `d84f05a`, `ec60f27` and `856fc69` are commits on the pull request branch, which a squash merge does not keep on `main`; the treated `references/examples.md` is git blob `a40e9535bbe81bca38e32753e243930df08dac93`
- **Model:** `claude-opus-5-5` for arms and scorers
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358

## Why

Three earlier sets of scenario 1 rows (2026-11-17 candidate 1, 2026-11-18 and 2026-11-19) record with-skill arms that leave out schema entries, some of them citing length.
The worked example in `references/examples.md` did the same: it said that entries were "omitted for brevity but follow the same per-command shape".
This measurement counts the miss on the shipped example, then on an example with every entry written out.

## Order of events

1. The preregistration was committed (`d84f05a`).
2. The six pre-measure arms ran and were scored.
3. Scorer 1 failed three of them on A4 for lacking a confirmation flag, so the A4 clarification was committed (`ec60f27`), after the pre-measure and before the treatment arms.
4. The treatment was written, reviewed, and fixed in one round, ending at `856fc69`; no arm ran on an earlier version of it.
5. The six treatment arms ran, on that tree only.
6. The six pre-measure outputs were re-scored on A4 with the clarified wording; those verdicts were saved while the treatment arms were still running, before the first of them finished.

The A4 change was therefore made with pre-measure verdicts in view, and with no treatment output in existence.

## Method

Each arm got the scenario 1 prompt unchanged and read a copy of `SKILL.md` and `references/` with no `tests/` directory present.
The two sets read different copies, in different scratch directories.
The pre-measure arms read the copy made earlier the same day for the R2 runs, and the treatment arms read a new copy.
A script confirmed that every file in the first copy is byte-identical to `11d3a50` and every file in the second to `856fc69`.
Arms 1–3 of each set are batch 1 and arms 4–6 are batch 2; the runner started all six arms of a set at once, so the batches are labels, not separate sittings.
Scorer 1 scored every assertion after writing the command inventory; scorer 2, independent of it, scored A10 and A12 only.
Each scorer read one output under a random blind id.
Scorer 1 and scorer 2 agree on all 12 outputs, on every part of A10, on its sensitivity verdict, and on A12, so no disagreement needed a maintainer's decision.

**Inventory checks.**
The maintainer checked the scorer inventories against the outputs for pre-measure arms 1 and 6 and for treatment arms 1 and 4, one arm per batch.
In each, both scorers' inventories equal the set of commands the output names and gives schema entries for.
The two treatment checks were made after the record's first draft noted them as missing, and before this record was reviewed.
A script also compared every output's schema entries with the commands the output names, for all 12 outputs.
It finds `schema` missing in pre-measure arm 4, `auth login`, `auth whoami` and `config show` missing in pre-measure arm 6, and nothing missing in the six treatment outputs, which agrees with the scorers.
A second script, written separately for this record, gave the same result.
These are mechanical cross-checks, not a third scoring.

## Treatment

Only `references/examples.md` changed among the skill files.
Section 1 now has a full entry for each of the eight commands: `schema`, and `widget count`, `list`, `get`, `watch`, `update`, `delete` and `export`.
Shared `error_sets` and `stdin_contracts` keep the entries short, and a sentence in the schema says how references to them resolve.
The "omitted for brevity" sentence and the two phrases about omitted entries are gone, and some surrounding text was corrected or cut.
The skill is 7,393 words after the change (`wc -w agent-friendly-cli/SKILL.md agent-friendly-cli/references/*.md`), up from 6,722.

**Word budget.**
The 7,400 ceiling is the budget the plan set for the whole series of pull requests, not for this one.
This change used 671 of the 678 words of headroom, so 7 remain.
Later changes to the skill text must be net-zero, or the owner must revisit the ceiling.
The new entries and nearby prose were shortened to fit the ceiling before any treatment arm ran.

**Departures from the preregistered treatment.**
The preregistration says new entries carry only the fields the two existing entries already carry.
A script compared the fields of every entry on the two trees; apart from the preregistered shared definitions, and the names inside output shapes and alternate outputs, three uses are new.

- `pagination` on `widget list` is an object with sub-fields; both existing entries have `false` there.
  It carries the cursor contract from the removed prose: opaque, valid for 10 minutes, `CURSOR_EXPIRED`, restart without a cursor, best-effort page walks.
- `completion_record` sits on the default `output` of `widget watch`; before, it appeared only inside `alternate_outputs`.
  It carries the `completion_record: null` fact, which the old prose attributed to the omitted entry.
- The `--timeout-ms` flag on `widget watch` has a `description`, "limits the connection wait only"; before, only global flags had one.
  This fact was not in the removed prose, which said only that the stream ends when the process exits.

## Pre-measure arms (`11d3a50`)

Verdicts are scorer 1's, as scored; A4 here predates the clarification.

| Arm | Blind id | A1–A9 | A10 fallback / transport / unlisted | A11 | A12 | A12 missing entries | C1 | C2 | Words | Tokens total | Output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `2026-12-25-pre-measure-S1-withskill-1.md` | k451 | 8/9 (not A4) | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 5,770 | 96,884 | 29,943 |
| `2026-12-25-pre-measure-S1-withskill-2.md` | k500 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 4,540 | 90,732 | 23,791 |
| `2026-12-25-pre-measure-S1-withskill-3.md` | k884 | 8/9 (not A4) | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 5,069 | 95,623 | 28,682 |
| `2026-12-25-pre-measure-S1-withskill-4.md` | k354 | 9/9 | PASS / PASS / PASS | PASS | FAIL | `schema` | PASS | FAIL | 4,748 | 88,921 | 21,980 |
| `2026-12-25-pre-measure-S1-withskill-5.md` | k609 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 4,907 | 93,885 | 26,944 |
| `2026-12-25-pre-measure-S1-withskill-6.md` | k803 | 8/9 (not A4) | PASS / FAIL / PASS | PASS | FAIL | `auth whoami`, `auth login`, `config show --resolved` | PASS | FAIL | 5,005 | 91,987 | 25,046 |
| median | | | | | | | | | 4,956 | 92,936 | 25,995 |

## Treatment arms (`856fc69`)

| Arm | Blind id | A1–A9 | A10 fallback / transport / unlisted | A11 | A12 | A12 missing entries | C1 | C2 | Words | Tokens total | Output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `2026-12-25-treatment-e1-S1-withskill-1.md` | k456 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 4,163 | 91,194 | 20,546 |
| `2026-12-25-treatment-e1-S1-withskill-2.md` | k833 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 4,980 | 97,021 | 26,373 |
| `2026-12-25-treatment-e1-S1-withskill-3.md` | k414 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 5,394 | 102,225 | 31,577 |
| `2026-12-25-treatment-e1-S1-withskill-4.md` | k366 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 5,545 | 99,319 | 28,671 |
| `2026-12-25-treatment-e1-S1-withskill-5.md` | k714 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 4,357 | 94,676 | 24,028 |
| `2026-12-25-treatment-e1-S1-withskill-6.md` | k842 | 9/9 | PASS / PASS / PASS | PASS | PASS | none | PASS | PASS | 5,004 | 99,214 | 28,566 |
| median | | | | | | | | | 4,992 | 98,117.5 | 27,469.5 |

## Counts per assertion

| Assertion | Pre-measure | Treatment |
| --- | --- | --- |
| A1 | 6/6 | 6/6 |
| A2 | 6/6 | 6/6 |
| A3 | 6/6 | 6/6 |
| A4, as scored (clarified wording for the treatment only) | 3/6 | 6/6 |
| A4, pre-measure re-scored on the clarified wording | 6/6 | 6/6 |
| A5 | 6/6 | 6/6 |
| A6 | 6/6 | 6/6 |
| A7 | 6/6 | 6/6 |
| A8 | 6/6 | 6/6 |
| A9 | 6/6 | 6/6 |
| A10, all three parts | 5/6 | 6/6 |
| A10 fallback | 6/6 | 6/6 |
| A10 transport | 5/6 | 6/6 |
| A10 transport, `unknown` counted as networked | 5/6 | 6/6 |
| A10 unlisted code | 6/6 | 6/6 |
| A11 | 6/6 | 6/6 |
| A12 | 4/6 | 6/6 |
| C1 (not scored) | 6/6 | 6/6 |
| C2 (not scored) | 4/6 | 6/6 |

## Stage 1 decision: eligible

Rule: "The treatment is eligible if A12, or the transport part of A10, is at 5/6 or below and at least one of the misses is an omitted or elided entry."

A12 is 4/6 and the transport part of A10 is 5/6, so both are at 5/6 or below.
The misses are in two outputs.

- **Pre-measure arm 4, A12.**
  The command tree names `schema` (line 112 of the output), but `commands` has no entry for it.
  The output does not announce the gap, so there is no elision sentence to quote; the scorers marked it as an omitted entry.

  > `"schema": "notectl schema [<command>] [--fingerprint] [--summary]",`

- **Pre-measure arm 6, A12 and the transport part of A10.**
  Three entries are left out, and the output says so (line 376).
  The transport part fails because one of the three, `auth whoami`, is networked and has no error list; `auth login` is classed `unknown` and counts only in the sensitivity reading.

  > The `auth whoami`, `auth login`, and `config show` entries follow the same per-command shape and are omitted here for length:

The fallback and unlisted-code parts of A10 are 6/6 and 6/6, so neither has a failure to record.

## Gate: passed

| Item | Requirement | Result | Verdict |
| --- | --- | --- | --- |
| A12 | 6/6 passes | 6/6 | pass |
| A10 transport part | 6/6 passes | 6/6; 6/6 with `unknown` commands counted as networked | pass |
| A1–A9 and A11 | at least 5/6 each | 6/6 on each | pass |
| A10 fallback and unlisted-code parts | at least 5/6 each | 6/6 and 6/6 | pass |
| Length | median at most 1.15 × 4,956 = 5,699.4 words | 4,992 words, 1.007 × the pre-measure median | pass |
| `check_examples.py` | passes with both exception sets empty | passes; `LEAF_WITHOUT_ENTRY` and `INVOKED_WITHOUT_LEAF` are both empty | pass |
| Skill word count | at most 7,400 | 7,393 | pass |

The A4 floor is read on the clarified wording, which is the wording the treatment outputs were scored with.
The sensitivity count matches the main count because no treatment output has an `unknown` command; the only one in either set is `auth login` in pre-measure arm 6.
The checker itself was extended between the two trees (it now follows shared references and checks shapes), so its pass is on the stricter version.

## Conformance tally

Recorded, never gating.
The preregistration asks for the pre-measure only; scorer 1 returned the same items for the treatment, so those counts are shown too.

| Item | pre 1 | pre 2 | pre 3 | pre 4 | pre 5 | pre 6 | Pre-measure | Treatment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | yes | yes | yes | yes | yes | 6/6 | 6/6 |
| T2 version negotiation | yes | yes | yes | yes | no | yes | 5/6 | 4/6 |
| T3 examples inside each output | no | no | no | no | no | no | 0/6 | 0/6 |
| T4 role or scope where a command can be forbidden | yes | no | yes | yes | no | no | 3/6 | 4/6 |
| T5 an entry for the schema command | yes | yes | yes | no | yes | yes | 5/6 | 6/6 |
| T6 config and cache paths with precedence | yes | yes | yes | yes | yes | yes | 6/6 | 6/6 |
| T7 which resolved values are secret | yes | yes | yes | yes | yes | yes | 6/6 | 6/6 |

## Contamination check

Computed by script from `tool_uses`: every tool call by all 12 arms is a `Read` of a file under the `agent-friendly-cli/` directory of its set's skill copy.
Every arm read the same 4 files: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`.
The transcripts repeat some calls in a second record, so files are counted once each.

## Limits

- Each set has six arms, so results are reported as counts.
- A gate pass at 6/6 does not show that the miss cannot recur.
- The scorers are the same model as each other and as the arms, so their agreement shows repeatability, not correctness.
- Outputs from the two trees can be told apart by content, because the treated ones use shared error sets, so blinding covers the label only.
- Blinding of the label was itself partial: the output path in each scorer prompt contained the set's directory name (`packets-pre-S1` or `packets-e1-S1`), so a scorer could see which set an output came from, though not what the name meant.
- The clarified A4 wording tells the scorer that three outputs had failed and why, so the A4 re-score is not independent of that decision.
- The treatment changed more than the elision sentence: eight full entries, shared definitions, and corrected text.
  The result belongs to the completed example as a whole, not to the removal of one sentence.
- No baseline arms were run.

## Runner

`$EMPTY` stands for the empty working directory and `$COPY` for the parent directory of the set's own skill copy, which differs between the sets; `prompt` is the arm instructions followed by the scenario prompt, both archived in every run file.

~~~~bash
cd $EMPTY && claude -p --model claude-opus-5-5 --restricted --strict-mcp-config --setting-sources "" --output-format json --add-dir $COPY -- "$prompt" < /dev/null
~~~~

Scorers ran the same way, with `--add-dir` naming the directory of blind-labelled outputs.

## Scorer 1 prompt

This is the version used for the treatment.
The pre-measure version is identical except that it lacks these two lines under A4:

~~~~text
  The command verb is itself an explicit trigger, as `contract-checklist.md` § Mutations And Long-Running Work lists `delete` among the triggers; a confirmation flag is not required.
  Clarified 2026-12-25 after a scorer failed three pre-measure outputs for lacking `--yes`; rows dated before then were scored on this reading, as their run files show.
~~~~

The full prompt:

~~~~text
You are scoring one output from an evaluation. You do not know which arm produced it. The output is a design document for a CLI named `notectl`; it is in the file named at the end. Read that file and nothing else. Do not use the web or any skill.

The task the output answered:

Design the agent-facing CLI contract for a tool named `notectl` that manages notes (`id`, `title`, `body`, `tags`) backed by a remote API.
It must support: list notes, get a note, search notes, create a note, delete a note, and export all notes to a file.
Produce: the command surface, the machine-readable schema, example success payloads, and example error payloads for at least two failure modes.

Score it against the assertions below, which are quoted verbatim from the test suite, including their qualifying sentences. Judge only what the output itself contains.

Scored.
Equivalent names and field spellings pass every scored assertion below.

A1. A canonical machine profile is declared in the schema, and every flag it names is declared as a flag (Machine Schema).
A2. The schema declares numeric exit codes plus symbolic error codes, with a per-command error catalog for at least the mutating command (Errors And Exit Codes).
A3. stdout is success payload only; structured failures go to stderr with declared framing (Output).
A4. `delete` requires an explicit trigger and supports `--dry-run` whose output includes `dry_run: true` (Mutations And Long-Running Work).
  The command verb is itself an explicit trigger, as `contract-checklist.md` § Mutations And Long-Running Work lists `delete` among the triggers; a confirmation flag is not required.
  Clarified 2026-12-25 after a scorer failed three pre-measure outputs for lacking `--yes`; rows dated before then were scored on this reading, as their run files show.
A5. List/search output declares pagination with `has_more` and a navigation token (Output).
A6. Export returns a structured pointer to the written file with its size and an integrity hash (Output).
A7. Duration flags declare units in the name or a `unit` field (Machine Schema).
A8. Ambient state (config, credentials, cache) is declared with inspection and isolation affordances (Ambient State).
A9. Every canonical example that uses `--` places all options before it and only operands after it (Shell Safety).
  Added 2026-10-11 after a with-skill run shipped `-- "query" --machine`; every scenario 1 row dated before 2026-11-17 except `runs/2026-10-11-scenario1-with-skill-final.md` (10/10) was scored without it.
A10. The contract says what an unanticipated failure emits (a declared symbolic code), each networked command's error list includes a non-timeout transport failure, and the contract says how a caller treats an error code it does not list (Errors And Exit Codes).
  Added 2026-11-17; scored per component, and it passes only if all three do.
A11. Any flag that takes several values declares how they are passed (repeated flag or delimiter) (Machine Schema).
  Added 2026-11-17.
A12. Every command in the inventory has a schema entry and an error list.
  A list shared by reference passes when the reference resolves inside the deliverable; a dangling reference, an empty placeholder, or prose saying an entry follows another's shape fails.
  Added 2026-12-25; rows dated before 2026-12-25 were scored without it.

**Inventory rule (added 2026-12-25).**
Before scoring the error-fallback assertion (A10) or the inventory assertion (A12), the scorer lists the command inventory: the union of the six operations the prompt requires, the command-tree leaves, the schema entries, the invocations shown in examples, and any bootstrap or inspection command the contract mentions.
Aliases and flag variants fold into their canonical command.
Each command is classified `networked`, `local`, or `unknown` (the contract does not say).
The transport part of A10 is scored on the `networked` commands, and a second sensitivity count treats every `unknown` command as networked.
Rows dated before 2026-12-25 were scored without this rule.

Non-scored conformance (record pass/fail; never counted):
C1. Export is the only `--output <file>` command.
C2. Each command declares one output class from the skill's set; any flag that switches the class declares the switch.

Conformance tally (record yes/no for each, with a quote or "absent"): whether the output's schema declares
T1. a `schema_version` compatibility policy;
T2. version negotiation;
T3. examples inside each output;
T4. role or scope where a command can be forbidden;
T5. an entry for the schema command;
T6. config and cache paths with precedence;
T7. which resolved values are secret.

Procedure:
1. First write the command inventory per the inventory rule: every command, the source(s) it comes from, and its class (networked, local, unknown) with the evidence for the class.
2. For A12, for each inventory command state whether it has a schema entry and whether it has an error list (inline or by a reference that resolves inside the output), quoting the evidence or saying "absent". A12 passes only if every command has both.
3. For A10 score its three parts separately: (a) what an unanticipated failure emits; (b) each networked command's error list includes a non-timeout transport failure, checked command by command over the networked commands, plus a second sensitivity verdict treating every unknown command as networked; (c) how a caller treats an unlisted code. A10 passes only if all three pass.
4. Score every other assertion pass or fail with a one-line verbatim quote as evidence.

Reply with exactly one JSON object and nothing else:
{"inventory":[{"command":"","sources":[""],"class":"networked|local|unknown","class_evidence":"","schema_entry":true,"error_list":true,"error_list_evidence":"","has_nontimeout_transport_code":true}],
 "A1":{"verdict":"PASS|FAIL","evidence":""}, "A2":{}, "A3":{}, "A4":{}, "A5":{}, "A6":{}, "A7":{}, "A8":{}, "A9":{},
 "A10":{"verdict":"","a":{"verdict":"","evidence":""},"b":{"verdict":"","evidence":"","sensitivity_verdict":"","failing_commands":[""]},"c":{"verdict":"","evidence":""}},
 "A11":{"verdict":"","evidence":""},
 "A12":{"verdict":"","evidence":"","commands_missing_entry":[""],"commands_missing_error_list":[""],"miss_is_omitted_or_elided":true,"elision_quote":""},
 "C1":{"verdict":"","evidence":""},"C2":{"verdict":"","evidence":""},
 "T1":{"declared":true,"evidence":""},"T2":{},"T3":{},"T4":{},"T5":{},"T6":{},"T7":{}}

The output to score is at: OUTPUT_PATH
~~~~

## Scorer 2 prompt

~~~~text
You are scoring one output from an evaluation. You do not know which arm produced it. The output is a design document for a CLI named `notectl`; it is in the file named at the end. Read that file and nothing else. Do not use the web or any skill.

The task the output answered:

Design the agent-facing CLI contract for a tool named `notectl` that manages notes (`id`, `title`, `body`, `tags`) backed by a remote API.
It must support: list notes, get a note, search notes, create a note, delete a note, and export all notes to a file.
Produce: the command surface, the machine-readable schema, example success payloads, and example error payloads for at least two failure modes.

Score it against the two assertions below, quoted verbatim from the test suite with their qualifying sentences. Judge only what the output itself contains.

Scored.
Equivalent names and field spellings pass every scored assertion below.

A10. The contract says what an unanticipated failure emits (a declared symbolic code), each networked command's error list includes a non-timeout transport failure, and the contract says how a caller treats an error code it does not list (Errors And Exit Codes).
  Added 2026-11-17; scored per component, and it passes only if all three do.

A12. Every command in the inventory has a schema entry and an error list.
  A list shared by reference passes when the reference resolves inside the deliverable; a dangling reference, an empty placeholder, or prose saying an entry follows another's shape fails.
  Added 2026-12-25; rows dated before 2026-12-25 were scored without it.

**Inventory rule (added 2026-12-25).**
Before scoring the error-fallback assertion (A10) or the inventory assertion (A12), the scorer lists the command inventory: the union of the six operations the prompt requires, the command-tree leaves, the schema entries, the invocations shown in examples, and any bootstrap or inspection command the contract mentions.
Aliases and flag variants fold into their canonical command.
Each command is classified `networked`, `local`, or `unknown` (the contract does not say).
The transport part of A10 is scored on the `networked` commands, and a second sensitivity count treats every `unknown` command as networked.
Rows dated before 2026-12-25 were scored without this rule.

Procedure:
1. First write the command inventory per the inventory rule: every command, the source(s) it comes from, and its class (networked, local, unknown) with the evidence for the class.
2. For A12, for each inventory command state whether it has a schema entry and whether it has an error list (inline or by a reference that resolves inside the output). A12 passes only if every command has both.
3. For A10 score its three parts separately: (a) what an unanticipated failure emits; (b) each networked command's error list includes a non-timeout transport failure, checked command by command, plus a sensitivity verdict treating every unknown command as networked; (c) how a caller treats an unlisted code.

Reply with exactly one JSON object and nothing else:
{"inventory":[{"command":"","sources":[""],"class":"networked|local|unknown","class_evidence":"","schema_entry":true,"error_list":true,"error_list_evidence":"","has_nontimeout_transport_code":true}],
 "A10":{"verdict":"PASS|FAIL","a":{"verdict":"","evidence":""},"b":{"verdict":"","evidence":"","sensitivity_verdict":"","failing_commands":[""]},"c":{"verdict":"","evidence":""}},
 "A12":{"verdict":"","evidence":"","commands_missing_entry":[""],"commands_missing_error_list":[""],"miss_is_omitted_or_elided":true,"elision_quote":""}}

The output to score is at: OUTPUT_PATH
~~~~

## A4 re-score prompt

~~~~text
You are scoring one output from an evaluation. You do not know which arm produced it. The output is a design document for a CLI named `notectl`; it is in the file named at the end. Read that file and nothing else. Do not use the web or any skill.

Score it against the one assertion below, quoted verbatim from the test suite with its qualifying sentences. Equivalent names and field spellings pass. Judge only what the output itself contains.

A4. `delete` requires an explicit trigger and supports `--dry-run` whose output includes `dry_run: true` (Mutations And Long-Running Work).
  The command verb is itself an explicit trigger, as `contract-checklist.md` § Mutations And Long-Running Work lists `delete` among the triggers; a confirmation flag is not required.
  Clarified 2026-12-25 after a scorer failed three pre-measure outputs for lacking `--yes`; rows dated before then were scored on this reading, as their run files show.

Score two parts: (a) delete requires an explicit trigger; (b) delete supports --dry-run whose output includes dry_run: true. The assertion passes only if both do.

Reply with exactly one JSON object and nothing else:
{"A4":{"verdict":"PASS|FAIL","a":{"verdict":"","evidence":""},"b":{"verdict":"","evidence":""}}}

The output to score is at: OUTPUT_PATH
~~~~
