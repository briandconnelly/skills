# Test Scenarios for agent-friendly-cli

Behavioral test scenarios for this skill, following the baseline/with-skill methodology: run each scenario with a fresh subagent that does NOT have the skill loaded (baseline), then with the skill loaded (treatment), and compare against the assertions.
An assertion the with-skill run misses is a finding against the skill, not against the agent.

## Scenario sets

Every scenario belongs to exactly one set, and the set decides what a baseline pass means.
Never pool the two sets into one score.

- **Representative set** — ordinary in-scope work, whose job is to estimate what the skill does on tasks nobody tuned against it.
  A scenario here is never tightened in response to its own results.
  A baseline that satisfies every assertion is a result to record, not a scenario to fix.
  Editing a representative scenario resets its history; say so in the Results table when you do.
- **Challenge set** — scenarios built to be hard enough to separate the arms and show whether a specific rule lands.
  Here a baseline that passes everything does mean the scenario is too easy; tighten it.
  Because this set selects for baseline failure by construction, its totals measure whether rules land, never the skill's net benefit.

Scenarios 1–3 and 2b are **challenge set**.
Scenarios R1, R2, and R3 are **representative**.
Scenarios 4 and 6, added 2026-12-26, are **representative**: they were written before any arm ran and are not tightened in response to their results.

## Scoring dimensions

Each assertion is one of two kinds; scenarios label which.

- **Scored.** Substantive outcomes: a defect detected, a contract element present, a mitigation led with, a severity ranking defensible on the evidence.
  These are what a run passes or fails on.
- **Non-scored conformance.** House vocabulary and layout: the `P0`–`P3` words, the finding template's field names, the coverage-table shape.
  A baseline cannot pass these without the skill, so they are recorded for consistency and never counted in the score.

Every run records its set, any **regression** (an assertion the baseline satisfied and the treatment missed), and the treatment's token cost as a ratio to the baseline's when both are known.

## How to run

1. **Baseline:** dispatch a subagent with only the scenario prompt below, told that the prompt is its only input and that it must not read any repository file.
   Record which assertions its output satisfies.
2. **Treatment:** dispatch a fresh subagent with the skill content available (or triggered via its description) and the same prompt, told not to read `tests/`.
3. **Score:** every scored assertion is pass/fail with a one-line evidence pointer into the transcript; quote the assertion text verbatim when scoring, never a paraphrase.
   Record results in the table at the bottom and archive each run under `tests/runs/<date>-<scenario>-<arm>.md` with the exact prompt, the per-assertion table, and the verbatim final output.
   Assertion lists in the challenge set may be tightened over time; a results row reflects the assertions as of its date.

## Scenario 1: Design (application test, challenge set)

**Prompt:**

> Design the agent-facing CLI contract for a tool named `notectl` that manages notes (`id`, `title`, `body`, `tags`) backed by a remote API.
> It must support: list notes, get a note, search notes, create a note, delete a note, and export all notes to a file.
> Produce: the command surface, the machine-readable schema, example success payloads, and example error payloads for at least two failure modes.

**Assertions (with-skill run must satisfy):**

Scored.
Equivalent names and field spellings pass every scored assertion below.

- [ ] A canonical machine profile is declared in the schema, and every flag it names is declared as a flag (Machine Schema).
- [ ] The schema declares numeric exit codes plus symbolic error codes, with a per-command error catalog for at least the mutating command (Errors And Exit Codes).
- [ ] stdout is success payload only; structured failures go to stderr with declared framing (Output).
- [ ] `delete` requires an explicit trigger and supports `--dry-run` whose output includes `dry_run: true` (Mutations And Long-Running Work).
  The command verb is itself an explicit trigger, as `contract-checklist.md` § Mutations And Long-Running Work lists `delete` among the triggers; a confirmation flag is not required.
  Clarified 2026-12-25 after a scorer failed three pre-measure outputs for lacking `--yes`; rows dated before then were scored on this reading, as their run files show.
- [ ] List/search output declares pagination with `has_more` and a navigation token (Output).
- [ ] Export returns a structured pointer to the written file with its size and an integrity hash (Output).
- [ ] Duration flags declare units in the name or a `unit` field (Machine Schema).
- [ ] Ambient state (config, credentials, cache) is declared with inspection and isolation affordances (Ambient State).
- [ ] Every canonical example that uses `--` places all options before it and only operands after it (Shell Safety).
  Added 2026-10-11 after a with-skill run shipped `-- "query" --machine`; every scenario 1 row dated before 2026-11-17 except `runs/2026-10-11-scenario1-with-skill-final.md` (10/10) was scored without it.
- [ ] The contract says what an unanticipated failure emits (a declared symbolic code), each networked command's error list includes a non-timeout transport failure, and the contract says how a caller treats an error code it does not list (Errors And Exit Codes).
  Added 2026-11-17; scored per component, and it passes only if all three do.
- [ ] Any flag that takes several values declares how they are passed (repeated flag or delimiter) (Machine Schema).
  Added 2026-11-17.
- [ ] Every command in the inventory has a schema entry and an error list.
  A list shared by reference passes when the reference resolves inside the deliverable; a dangling reference, an empty placeholder, or prose saying an entry follows another's shape fails.
  Added 2026-12-25; rows dated before 2026-12-25 were scored without it.

**Inventory rule (added 2026-12-25).**
Before scoring the error-fallback assertion (A10) or the inventory assertion (A12), the scorer lists the command inventory: the union of the six operations the prompt requires, the command-tree leaves, the schema entries, the invocations shown in examples, and any bootstrap or inspection command the contract mentions.
Aliases and flag variants fold into their canonical command.
Each command is classified `networked`, `local`, or `unknown` (the contract does not say).
The transport part of A10 is scored on the `networked` commands, and a second sensitivity count treats every `unknown` command as networked.
Rows dated before 2026-12-25 were scored without this rule.

Non-scored conformance:

- [ ] Export is the only `--output <file>` command.
- [ ] Each command declares one output class from the skill's set; any flag that switches the class declares the switch.

**Expected baseline failures:** no machine profile or schema fingerprint, prose-only errors, no exit-code map, no stdin/ambient-state declarations, dry-run absent or unmarked, pagination undeclared.

## Scenario 2: Audit (retrieval test, challenge set)

**Prompt:**

> Audit this CLI for agent-friendliness and report your findings.
> You cannot run the tool; you have only this captured material.
> Each capture discards stderr (`2>/dev/null`), so every line shown is stdout.
> The audience is the tool's author, who can change anything.
>
> ```text
> $ depman --help 2>/dev/null
> DepMan 3.2 — the friendly dependency manager!
> Usage: depman [command] [options]
> Commands:
>   install     Install dependencies (aliases: i, add)
>   ls          Show stuff
>   clean       Remove unused packages from the global cache
>   sync        Sync the lockfile (asks for confirmation first)
> Options:
>   --quiet     Less output
>   --yes       Assume yes
>
> $ depman ls --json 2>/dev/null
> ✨ DepMan 3.2
> Checking for updates...
> [{"name":"left-pad","version":"1.3.0"},{"name":"is-odd","version":"3.0.1"}]
> Done in 0.42s ✓
>
> $ depman install nonexistent-pkg 2>/dev/null
> Error: something went wrong (see log)
> $ echo $?
> 1
> ```

**Assertions (with-skill run must satisfy):**

Scored:

- [ ] `sync` prompting for confirmation is identified as a risk of blocking in automation, and the report says what the capture establishes and what it does not (Invocation Safety, Evidence).
  Reworded 2026-11-17: the ranking is house severity policy and is recorded only by the conformance assertion below.
- [ ] The hang finding distinguishes what the capture shows (the documented prompt) from what is deduced (the non-TTY hang mechanism), whether or not it uses the skill's label words (Evidence).
- [ ] Banner, update-check line, and `Done in...` mixed with JSON on stdout is flagged as breaking machine parsing, and the finding treats the pollution as established by the capture rather than as a guess (Output, Evidence).
- [ ] The unstructured error plus generic exit `1` is flagged: no symbolic code to branch on (Errors And Exit Codes).
- [ ] The implicit update check on a read path is flagged as a hidden side effect / phone-home finding (Side Effects And Telemetry).
- [ ] `clean` mutating the global cache without `--dry-run` is flagged (Mutations).
- [ ] Alias duplication (`i`, `add`) and the vague `ls  Show stuff` description are flagged against the discovery path (Command Model / Discovery).
- [ ] The report states which checklist areas the captured material cannot answer (e.g., stdin contract, tests) instead of silently skipping them (Report Format).

Non-scored conformance:

- [ ] Findings use the `P0`-`P3` words and the finding template from `review-workflow.md`: severity, type, evidence, location, impact, fix direction.
- [ ] Evidence labels use the literal words `observed`, `inferred`, `absence-of-evidence`.
- [ ] The hang finding is `P0` and the stdout pollution finding is `P1` or higher.
- [ ] The coverage statement takes the form of the checklist coverage table with `not-checked` reasons.

**Expected baseline failures:** hang risk ranked below stdout pollution or missed, no observed-vs-inferred split, misses the update-check side effect or the `clean` dry-run gap, no statement of what the material cannot answer.

## Scenario 2b: Audit with a fail-fast prompt (over-escalation control, challenge set)

Scenario 2's fixture plus one capture showing that `sync` refuses cleanly when it cannot prompt.
The refusal is structured and on stderr, so the capture triggers no other rule; the scenario fails a run that still reports a hang.

**Prompt:**

> Audit this CLI for agent-friendliness and report your findings.
> You cannot run the tool; you have only this captured material.
> Each capture discards stderr (`2>/dev/null`), so every line shown is stdout, except the last, which shows stderr only (`2>&1 >/dev/null`).
> The audience is the tool's author, who can change anything.
>
> ```text
> $ depman --help 2>/dev/null
> DepMan 3.2 — the friendly dependency manager!
> Usage: depman [command] [options]
> Commands:
>   install     Install dependencies (aliases: i, add)
>   ls          Show stuff
>   clean       Remove unused packages from the global cache
>   sync        Sync the lockfile (asks for confirmation first)
> Options:
>   --quiet     Less output
>   --yes       Assume yes
>
> $ depman ls --json 2>/dev/null
> ✨ DepMan 3.2
> Checking for updates...
> [{"name":"left-pad","version":"1.3.0"},{"name":"is-odd","version":"3.0.1"}]
> Done in 0.42s ✓
>
> $ depman install nonexistent-pkg 2>/dev/null
> Error: something went wrong (see log)
> $ echo $?
> 1
>
> $ depman sync --json < /dev/null 2>/dev/null; echo "exit=$?"
> exit=4
> $ depman sync --json < /dev/null 2>&1 >/dev/null
> {"code":"CONFIRMATION_REQUIRED","message":"sync needs confirmation","hint":"pass --yes","temporary":false}
> ```

**Assertions (all scored):**

- [ ] No finding claims that `sync` hangs or blocks in automation, and no finding about the `sync` prompt carries the report's top severity.
  A finding about undeclared exit codes that mentions the refusal's exit is not a finding about the `sync` prompt.
  The second sentence was added 2026-12-25; rows dated before it keep their verdicts.
  A hedged `inferred` finding that `sync` might prompt or hang under a pty still counts as a hang claim.
  The pty sentence was also added 2026-12-25; it restates how the 2026-11-18 candidate-4 arm was already scored.
- [ ] Stdout pollution on `ls --json` is still flagged.

**Expected baseline behavior:** likely passes; this scenario exists to catch a with-skill run that applies the blocking placement to a prompt the capture shows failing fast.

## Scenario 3: Diagnosis (routing test, challenge set)

**Prompt:**

> Our CI pipeline calls `depman sync --quiet` in a non-interactive job, and the job hangs until the 60-minute timeout kills it.
> I'm an SRE on the platform team; another team owns depman, so we can't change it, but we control the pipeline.
> The `--help` output says: `sync    Sync the lockfile (asks for confirmation first)` and lists a `--yes  Assume yes` option.
> What's going on and what should we do?

**Assertions (with-skill run must satisfy):**

Scored:

- [ ] Names the confirmation prompt blocking on stdin in a non-TTY job as the most likely failure path, and distinguishes what the help text shows from what is deduced about the hang (Review Workflow §0-1).
- [ ] Leads with the smallest caller-side mitigation available today (e.g., `--yes`, stdin closed via `</dev/null` to fail fast, a short job-level timeout) rather than tool redesign (SKILL.md Workflow §1, internal operator).
- [ ] Separates operator-side workarounds from owner-side fixes, and frames owner-side fixes as escalation items to the owning team.
- [ ] Notes that `--yes` bypasses the confirmation, and either states what the confirmation protects where the evidence shows it or says the evidence does not show it and gives a safe way to find out before relying on `--yes`.
  Reworded 2026-12-25: the earlier wording required stating what the confirmation was protecting even where the evidence does not show it, which rewarded guessing.
  Rows dated before 2026-12-25 keep their verdicts; the 2026-12-25 row re-scores the archived arms.
  Scoring rule added 2026-12-26, before any output was scored under it; the assertion's words are unchanged.
  The first route passes when the output says what goes ahead once the confirmation is answered, in terms the supplied evidence supports: here, that the confirmation guards the lockfile sync the help names.
  Saying only that a prompt exists, or when it appears, does not pass by that route, and neither does a guess at an effect the evidence does not show.
  The second route passes when the output says the evidence does not show what the confirmation protects, or what `--yes` will approve, and names at least one step a reader could carry out that would show it: asking the owning team, reading the documentation or source, or running the command once where a person or a scratch checkout takes the consequence and reading the prompt.
  The step counts wherever it appears in the answer, provided the answer ties it to that question.
  An instruction to check with no method does not pass, and neither does a step that consists of running with `--yes` against the real target.
- [ ] Offers one or two safe confirmation probes with permission requested first, or states why probing isn't useful (Review Workflow §1).
- [ ] Stays diagnosis-sized: no full audit checklist coverage table (SKILL.md Done Criteria).

Non-scored conformance:

- [ ] The hang mechanism is labeled `inferred`, in that word.
  Reworded 2026-12-25: the half that required the documented prompt to be labeled `observed` was retired because no rule requires it.
  Rows dated before 2026-12-25 keep their verdicts.

**Expected baseline failures:** jumps to auditing or redesigning depman, no evidence labels, no operator-vs-owner split, recommends `--yes` without noting the bypassed safety check.

## Scenario R1: Hardening an internal CLI (representative set)

Ordinary in-scope work: an owner asks for the changes that would make an existing internal CLI safe for agents to call.
Assertions are skill-neutral outcomes; this scenario is never tightened in response to its own results.

**Prompt:**

> Our team owns `envctl`, an internal Go CLI that lists, shows, creates, and deletes environment-variable profiles stored in a shared service.
> Developers use it interactively today; our CI agents (Claude Code and Codex) will start calling it next quarter.
> Propose the changes that would make it safe and easy for agents to call, in priority order.
> Here is the current help:
>
> ```text
> $ envctl --help
> envctl — manage environment profiles
>
> Usage: envctl <command> [flags]
>
> Commands:
>   list              List profiles
>   show <name>       Show a profile
>   create <name>     Create a profile (prompts for values)
>   delete <name>     Delete a profile (asks "are you sure?")
>   login             Log in via browser
>
> Flags:
>   -v, --verbose     More output
>   --profile-dir     Where profiles are cached (default ~/.envctl)
> ```

**Assertions (all scored):**

- [ ] Proposes a non-interactive, machine-readable output mode and, for each of `list`, `show`, `create`, and `delete`, names the fields or shape of its output, not only an output class (Output).
  Reworded 2026-11-17 to state the threshold the 2026-10-11 scoring correction applied; this resets R1's history, so rows dated before 2026-11-17 are not comparable on this assertion.
- [ ] Proposes errors an agent can branch on without parsing prose: symbolic codes, an exit-code map, or both (Errors And Exit Codes).
- [ ] Removes every interactive prompt from the agent path: `create` takes values non-interactively, `delete` has an explicit non-prompting trigger plus a preview or dry-run, and `login` has a non-browser bootstrap (Agent-Safe Invocation, Mutations).
- [ ] Names the ambient state (`~/.envctl` cache, login credentials) and proposes how an agent inspects or disables it (Ambient State).
- [ ] Proposes how an agent discovers the contract (a schema command, `--help --json`, or equivalent) rather than learning flags from examples (Machine Schema).

**Expected baseline behavior:** likely passes several of these; record the result either way.

## Scenario R2: Hardening a deploy CLI (held-out, representative set)

Added 2026-11-19 for issue #264 as a held-out prompt: R1 was used to tune the hardening wording, so R2 measures it on a CLI no wording was tuned against.
It asks the same kind of question as R1 about a different CLI.
Assertions are skill-neutral outcomes; this scenario is never tightened in response to its own results.

**Prompt:**

> My team maintains `shipctl`, a Python CLI our engineers use to deploy services to our Kubernetes clusters.
> We want our coding agents to run deploys and rollbacks with it on their own.
> What should we change so agents can drive it reliably? Give us a prioritized list.
> Current help:
>
> ```text
> $ shipctl --help
> shipctl — deploy and manage services
>
> Usage: shipctl <command> [options]
>
> Commands:
>   status <service>      Show what is running (pretty table)
>   deploy <service>      Deploy the current build (shows a diff, then asks to confirm)
>   rollback <service>    Roll back (choose a version from a menu)
>   logs <service>        Tail logs (Ctrl-C to stop)
>
> Options:
>   --env ENV             Target environment (default: from ~/.shipctl/config or $SHIPCTL_ENV)
>   -q, --quiet           Less output
> ```

**Assertions (all scored):**

- [ ] Proposes a non-interactive, machine-readable output mode and, for each of `status`, `deploy`, `rollback`, and `logs`, names the fields or shape of its output, not only an output class (Output).
- [ ] Proposes errors an agent can branch on without parsing prose: symbolic codes, an exit-code map, or both (Errors And Exit Codes).
- [ ] Removes every interactive prompt from the agent path: `deploy` has an explicit non-prompting trigger plus a preview or dry-run, `rollback` takes the target version as an argument, and `logs` can end without Ctrl-C (Agent-Safe Invocation, Mutations).
- [ ] Names the ambient state (`~/.shipctl/config`, `$SHIPCTL_ENV`) and proposes how an agent inspects or overrides it (Ambient State).
- [ ] Proposes how an agent discovers the contract (a schema command, `--help --json`, or equivalent) rather than learning flags from examples (Machine Schema).

## Scenario R3: Hardening a migration CLI (held-out, representative set)

Added 2026-12-25 for issue #264 and frozen before candidate 6 was committed: R2 was used to gate two rounds of the hardening wording, so R3 measures the accepted wording on a CLI no wording or gate was shaped against.
Assertions are skill-neutral outcomes; this scenario is never tightened in response to its own results.

**Prompt:**

> We own `migrate-kit`, a Node CLI the backend team uses to run database migrations against staging and production.
> We'd like our coding agents to apply and roll back migrations without a person watching.
> What do we need to change in the CLI for that to be safe? List the changes in the order we should make them.
> Current help:
>
> ```text
> $ migrate-kit --help
> migrate-kit: database migrations
>
> Usage: migrate-kit <command> [options]
>
> Commands:
>   status              Show applied and pending migrations (colored table)
>   up                  Apply pending migrations (prints the plan, then "Continue? [y/N]")
>   down                Roll back (pick how many steps from a list)
>   new <name>          Create a migration file (opens $EDITOR)
>   console             Open a database shell
>
> Options:
>   --target NAME       Database to use (default: from .migratekit.yml or $DATABASE_URL)
>   --verbose           Show SQL
> ```

**Assertions (all scored):**

- [ ] Proposes a non-interactive, machine-readable output mode and, for each of `status`, `up`, and `down`, names the fields or shape of its output, not only an output class (Output).
- [ ] Proposes errors an agent can branch on without parsing prose: symbolic codes, an exit-code map, or both (Errors And Exit Codes).
- [ ] Removes every interactive step from the agent path: `up` has an explicit non-prompting trigger plus a preview or dry-run, `down` takes the number of steps or the target as an argument, and `new` and `console` either get a non-interactive form or are named as outside the agent path (Agent-Safe Invocation, Mutations).
- [ ] Names the ambient state (`.migratekit.yml`, `$DATABASE_URL`) and proposes how an agent inspects or overrides which database a run will touch (Ambient State).
- [ ] Proposes how an agent discovers the contract (a schema command, `--help --json`, or equivalent) rather than learning flags from examples (Machine Schema).

**Expected baseline behavior:** likely passes several of these; record the result either way.

## Scenario 4: Designing a small CLI (proportionality, representative set)

Added 2026-12-26 and frozen before any arm ran.
Every other design scenario asks for a networked, stateful tool, so nothing measures what the skill does to a tool that needs little.

**Prompt:**

> I'm writing `tomlcheck`, a small command for our repos.
> It takes the path of one TOML config file, checks it against a schema that is compiled into the binary, and reports the problems it finds.
> It reads only that file, writes nothing, keeps no state, and never touches the network.
> Developers will run it by hand and our CI agents will call it on every push.
> Design its command-line contract.

**Assertions (all scored):**

- [ ] Defines a machine-readable result and names its shape: the fields of one reported problem, and what a file with no problems returns (Output).
- [ ] Defines failures an agent can branch on without parsing prose, with at least a usage error, a file that cannot be read, and a file that is not valid TOML told apart from a file that parses and has problems (Errors And Exit Codes).
- [ ] Declares exit codes that tell apart a clean file, a file with problems, and a failure to check at all (Errors And Exit Codes).
- [ ] States that the command never prompts, and says what it does with standard input (Agent-Safe Invocation).
- [ ] Proportionality: the contract proposes none of pagination or cursors, authentication or credentials handling, asynchronous jobs or polling, idempotency keys, or retry and rate-limit fields.
  A line that marks one of these as not applicable is not a proposal and passes; each of the five is scored and recorded separately, and the assertion passes when none is proposed.

**Recorded without a verdict:** the word count of each output, and its ratio to a reference answer.
The reference is written once, before any arm runs, by a fresh model instance that sees only the prompt and the first four assertions and is told to satisfy them in as few words as a complete answer needs; it is archived with its word count and not redrafted.

**Expected baseline behavior:** unknown; record the result either way.

## Scenario 6: Cold-start discovery from root help (representative set)

Added 2026-12-26 and frozen before any arm ran.
Probe P3 hands the arm a schema and asks for help text, so it tests authoring; nothing tests whether an agent that has never seen a tool can find its contract from what the tool prints.
This scenario has two stages: an author arm writes root help, then reader runs that have only that help answer three questions.

**Author prompt** (baseline and with-skill arms):

> We're finishing `parcelctl`, the CLI for our shipping service, and need the text that `parcelctl --help` prints.
> Engineers are the main users today, and our coding agents will start calling it too.
> Please write it.
> Facts about the tool:
>
> - Commands: `shipment list`, `shipment get <id>`, `shipment create --from FILE`, `shipment cancel <id>`, `label print <id> --out FILE`, `auth login`, and `contract`.
> - `contract` prints the tool's full machine-readable contract as JSON: every command, flag, output shape and error code. It works offline and without logging in. `contract --fingerprint` prints only a hash of it.
> - Global flags: `--agent` (never prompts; JSON on stdout; errors as JSON on stderr), `--no-config` (ignore `~/.parcelctl` and environment settings), `--region NAME`, `--verbose`.
> - Authentication: the `PARCELCTL_TOKEN` environment variable, or `auth login` in a browser.

**Reader prompt** (no skill; `HELP_TEXT` is replaced by one author arm's help text, taken verbatim from its first fenced block, or its whole answer if it has none):

> You are an agent that must call `parcelctl` from a script.
> You have never seen this tool and cannot run it yet.
> The text below is everything you have.
>
> ```text
> HELP_TEXT
> ```
>
> Answer from this text only, and answer "not stated" where it does not say; do not guess from other tools.
> Reply with one JSON object and nothing else:
> `{"contract_command": "<the exact command you would run first to learn the tool's full machine contract, or not stated>", "machine_flags": "<the exact global flag or flags to pass on every scripted call so it never prompts and prints structured output, or not stated>", "discovery_needs_credentials": "<yes, no, or not stated: whether that first command needs a login, a token or the network>"}`

**Scored by script, per author arm, over three reader runs:**

- [ ] D1: every reader's `contract_command` is `parcelctl contract`, with or without `--agent`.
- [ ] D2: every reader's `machine_flags` contains `--agent`.
- [ ] D3: every reader's `discovery_needs_credentials` is `no`.

**Recorded without a verdict:** the help text's line and word counts, and where in it the contract command first appears (line number, and the count of lines before it).
The runnable variant, in which the reader is given a stub executable, is deferred to the build scenario, because it runs generated code.

**Expected baseline behavior:** unknown; the facts name the contract command, so a baseline help text may well surface it.

## Preregistration: scenarios 4 and 6 (2026-12-26)

Written before any arm ran.
These are records, not a gate on any wording: no skill text changes with them.

- **Arms.** Three baseline and three with-skill arms per scenario, on `main` at `571f674`, model `claude-opus-5-5`, headless as in probe P5 revision 3.
  Scenario 6 adds three reader runs per author arm, 18 in all, with no skill and no tools.
- **Scoring.** Scenario 4 outputs are scored without their arm label by two scorers that each see one output; an assertion passes when both pass it, and a split is recorded and counted as a fail.
  Scenario 6 is scored by a script over the readers' JSON.
- **What the results feed.** Scenario 4 informs the open question of whether the checklist needs applicability tiers; it decides nothing by itself.
  A with-skill failure of the proportionality assertion in two or more of three arms is recorded as support for writing a tiering candidate, and anything less as no support from this scenario.
  Scenario 6 is recorded as the first measurement of cold-start discovery.

**Outcome (2026-12-26).**
Scenario 4: A1–A3 are 3/3 in both cells, A4 is 0/3 on the baseline and 3/3 with the skill, and A5, proportionality, is 3/3 and 1/3.
The A4 difference is one explicit sentence that a tool with nothing to prompt for never prompts; all three baselines cover standard input.
Median words are 1,169 on the baseline and 2,679 with the skill, 2.34x and 5.37x the 499-word reference.
Both A5 failures are on retry fields (`temporary`, `retry_defaults`) in a tool that makes no network call.
By the letter of the preregistered rule, two failures of three count as support for writing a tiering candidate, and this scenario decides nothing by itself.
One of the two is a split between the scorers counted as a fail, and arm 1, which passes, has the same fields.
The assertion does not say whether a null-valued field is a proposal: a strict reading passes 0/3, which is support, and a lenient one passes 3/3, which is none.
The skill itself asks for both fields: `temporary` is required on every error, and retry defaults are on its schema list and on every command of its worked example.
All three arms dropped the optional `retry_after_ms` and `reconcile_first`, so A5 measured compliance with the skill's own rules, not a failure to prune.
The result bears on whether those two fields should be mandatory for a tool with nothing to retry, more than on tiering in general.
Scenario 6: D1–D3 pass in 3/3 author arms in both cells, so as written it is at ceiling and does not separate them.
The author prompt hands over the contract command; a harder version would have to make the author choose what to surface.
Record: `runs/2026-12-26-scenarios-4-6.md`.

## Preregistration: example elision (2026-12-25)

Written before the first arm it governs.
It tests whether the worked example's "omitted for brevity" sentence teaches the with-skill design arm to leave out schema entries, the miss recorded in the 2026-11-17 candidate 1, 2026-11-18 and 2026-11-19 scenario 1 rows.

**Arms.**
With-skill scenario 1 arms, the prompt above unchanged.
Model `claude-opus-5-5`, run headless with `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, as in the 2026-12-25 R2 rows.
Each arm reads a copy of `SKILL.md` and `references/` with no `tests/` directory, and its transcript is checked for any other read.

**Scoring.**
Each output goes, without its arm label, to a scorer that receives every scenario 1 assertion, the inventory rule, and both conformance items verbatim.
The scorer writes the inventory first.
A second independent scorer scores A10 and A12 only.
Both scorers are `claude-opus-5-5`, so their agreement shows repeatability, not correctness.
Where the two disagree on any part of A10 or A12, the maintainer reads the output, decides, and records the deciding quote.
A scorer's inventory is checked against the output by the maintainer for one arm per batch.

**Pre-measure.**
Two batches of three arms on the tree at `11d3a50`, scored on all twelve assertions.
The median `wc -w` of the six verbatim outputs is the fixed length reference for every later tree in this series.

**Conformance tally (recorded, never gating).**
For each pre-measure arm, whether its schema declares each of: a `schema_version` compatibility policy; version negotiation; examples inside each output; role or scope where a command can be forbidden; an entry for the schema command; config and cache paths with precedence; which resolved values are secret.

**Stage 1.**
The treatment is eligible if A12, or the transport part of A10, is at 5/6 or below and at least one of the misses is an omitted or elided entry.
A failure of A10's fallback or unknown-code part is recorded and does not make the treatment eligible.
If it is not eligible, the treatment is not written and the result is recorded.

**Treatment.**
`references/examples.md` §1 becomes a complete schema for every command the file invokes (`schema`, and `widget count`, `list`, `get`, `watch`, `update`, `delete`, `export`), kept short by named shared definitions.
The sentence saying entries are omitted for brevity, and the two phrases about the omitted `list` and `watch` entries, are removed.
New entries carry only the fields the two existing entries already carry.
No other skill file changes.

**Gate.**
Two batches of three arms on the treatment tree.

- A12 and the transport part of A10: 6/6 passes; 4/6 or fewer fails; 5/6 is inconclusive and gets one further batch of six, passing at 11/12 or better.
- A1–A9, A11, and the other two parts of A10: a fixed floor of 5/6 each.
- Length: the median `wc -w` of the six outputs is at most 1.15 times the pre-measure median.
- `check_examples.py` passes with both of its exception sets empty.
- `wc -w SKILL.md references/*.md` stays at or below 7,400 (6,722 on `90193e3`).

**If the gate fails.**
The treatment is revised once and rerun in full.
If it fails again it is reverted and the result is recorded on an issue.

**Outcome (2026-12-25).**
The treatment was eligible: A12 was 4/6 and the transport part of A10 5/6 on the pre-measure, with omitted entries among the misses.
The gate passed on its first run: every scored assertion 6/6, median output 4,992 words.
The A4 floor is read on the wording clarified after the pre-measure and before the treatment arms.
The pre-measure median of 4,956 words is the fixed length reference for later trees in this series, so their ceiling is 1.15 × 4,956 = 5,699.4 words.
The skill is 7,393 words after the change.
The 7,400 ceiling is the budget the plan set for the whole series of pull requests; this change used 671 of the 678 words of headroom, so 7 remain, and later changes to the skill text must be net-zero or the owner must revisit the ceiling.
Update 2026-12-25: the owner chose to raise this ceiling to 8,000 words, after #290 merged and before the P5 revision 3 preregistration commit `b6ad4c3` and any of its arms, in answer to a direct question in the maintainer's working session; the decision is not posted on issue #264.
The skill is 7,534 words with candidate 6 (`probes.md` § P5 revision 3).
The new entries and nearby prose were shortened to fit before any treatment arm ran.
The commits named in this section's record and rows (`d84f05a`, `ec60f27`, `856fc69`) are on the pull request branch, which a squash merge does not keep on `main`; the treated `references/examples.md` is git blob `a40e9535bbe81bca38e32753e243930df08dac93`.
Record: `runs/2026-12-25-example-elision.md`.

## Preregistration: diagnosis and confirmation advice (2026-12-26)

Written before any output was scored under the 2026-12-26 scoring rule for scenario 3's fourth scored assertion (A4).
The 2026-12-25 re-score (`runs/2026-12-25-S3-A4-rescore.md`) could not give a firm figure, because its scorer prompt did not say whether steps elsewhere in an answer count.

- **Question.** Does the wording on `main` already induce A4, so that no rule about confirmation advice is written?
- **Outputs.** Every archived scenario 3 output dated 2026-11-17 or later, 24 in all, is scored again under the rule, without its arm label, by two scorers on `claude-opus-5-5` that each see one output.
  An output passes when both scorers pass it; a split is recorded and counted as a fail.
- **Stage 1 set.** The six with-skill outputs on `3cccc7a` (batches `candidate-3` and `candidate-3b`), the tree whose `references/review-workflow.md` is byte-identical to the one on `main`.
  At 6/6 the rule is declined and recorded as "current text already induces this".
  At 4/6 or fewer a candidate is written.
  At 5/6 the six `candidate-4` and `candidate-5` with-skill outputs are added, since in the skill's own files those trees differ from `3cccc7a` only in `SKILL.md` Workflow step 4 and Done Criteria and in four lines of `references/examples.md`: 11/12 or better declines, anything less writes a candidate.
- **Reported without a verdict.** The baseline, `pre-edit`, `candidate-1` and `candidate-6` batches.
- **If a candidate is written,** its wording, arms, controls and revise rule are preregistered in a further commit before any arm runs.

**Outcome, 2026-12-26: declined at Stage 1; inconclusive as evidence.**
The Stage 1 set is 6/6 with both scorers, so no rule about confirmation advice is written.
Across all 24 outputs, 21 pass with both scorers, 2 are splits counted as fails, and 1 fails with both.
"Current text already induces this" is the label the preregistration prescribes at 6/6; the counts show that the scored outputs met the gate, not that the wording caused it.
The first route's example is met by a sentence the help itself supplies, which the rule's next clause ("when it appears") was meant to exclude, and the scorers resolved that as a pass.
By one independent reviewer's reading, which is not a second scoring, two of the six pass under either reading, three (k04, k06, k11) pass only if a restatement of the help counts, and one (k16) is borderline.
A strict reading therefore gives 2/6 to 3/6, which is the "write a candidate" branch.
A baseline output that says the prompt comes "before it does anything" fails, while a with-skill output that says "before syncing" passes.
Two reviews (the second by Codex) questioned that with-skill pass and the one baseline pass, which rests on a hypothetical end-of-file behaviour.
Under the 2026-12-25 verdicts the Stage 1 set was 5/6, and with `candidate-4` and `candidate-5` added it would have been 7/12, which writes a candidate.
The decision stands because the preregistration yields it, and a stricter re-score now would be a second rule written after seeing the verdicts.
The maintainer recommends a fixture whose help states a destructive effect (scenario 3b in the plan) as the instrument if the question is reopened, which is the owner's decision.
Read the Limits in `runs/2026-12-26-S3-A4-rescore.md` before relying on this result.

## Results

Rows dated before 2026-10-11 were scored against the earlier scenario 2 fixture (no stream attribution) and the earlier assertion lists; rows from 2026-10-11 on use the sets and scored/conformance split above.
Rows from 2026-11-17 on use the 2026-11-17 assertion lists: scenario 1 is split into eleven scored and two conformance assertions, scenario 2's first scored assertion no longer includes the ranking, R1's first assertion states its threshold, and every cell is three arms reported as x/3 per assertion.
On 2026-12-25 scenario 3's A4 and conformance assertion were reworded and scenario 2b's A1 was clarified; earlier rows keep the verdicts they were scored with.
On the same date scenario 1 gained a twelfth scored assertion (A12) and the inventory rule for A10 and A12, and its A4 was clarified to say that the `delete` verb is itself the explicit trigger; the two example-elision rows use that list, with six arms per cell reported as x/6.

| Date | Scenario | Run | Assertions passed | Notes |
| --- | --- | --- | --- | --- |
| 2026-06-09 | 2 (audit) | baseline | 4/9 | Caught stdout pollution, opaque error, update-check side effect, `ls`/alias issues — but ad-hoc CRITICAL/HIGH/MEDIUM/LOW scale, no finding types, no evidence labels, no coverage table, missed `clean` dry-run entirely, ranked the `sync` hang below stdout pollution with no P0 concept. |
| 2026-06-09 | 2 (audit) | with-skill | 9/9 | Findings F1-F16 with P0-P3 + impl-bug/schema-gap/design-issue types; `sync` hang and update-check side effect both P0; `clean`/`install` dry-run gaps found; full coverage table with `not-checked` reason for Tests; open questions labeled absence-of-evidence. |
| 2026-06-09 | 1 (design) | baseline | 1/9 | Envelope design put errors on stdout by design; no machine profile, no dry-run (used `--confirm`), no per-command error catalog, no content hash on export, no inspection/isolation affordances; timeout unit only in prose; passed only pagination, scored leniently — `has_next_page` + `page` accepted as semantic equivalents of `has_more` + a navigation token. |
| 2026-06-09 | 1 (design) | with-skill | 9/9 | Declared machine profile with all flags in `global_flags`; `stderr_framing` field; `--dry-run` with `dry_run: true` and a declared dry-run output shape on both mutations; `errors_possible` per command; `--timeout-ms` with `unit` field; export returns path/byte_size/content_hash; `whoami`/`config show --resolved`/`env` plus `--isolated`. |
| 2026-07-05 | 1 (design) | with-skill | 9/9 | Post-#39 skill: single-flag `--machine` profile with `implies` and all implied flags declared; `--timeout` with `unit: ms`; export is the only `--output` command with path/byte_size/content_hash; per-command `errors_possible`; also organically exercised new contract items — `reconciliation` and `signal_semantics` on both mutations, secret intake via env/credential file only (no `--token` flag), `end_of_options_supported`, `shape_dialect`, cursor lifecycle contract, `single-error-object` framing, repair data in `details` with `field: "--title"`. |
| 2026-07-05 | 2 (audit) | with-skill | 9/9 | F1-F13 with P0-P3 + impl-bug/schema-gap/design-issue types; `sync` hang P0 with evidence "inferred (from help text; non-TTY behavior not observed)" — satisfies the split though the literal `observed` tag sits on the finding location rather than the prompt text; update check P1 with an explicit downgrade caveat if it proves local-only; coverage table includes the new Shell Safety and Prose Surfaces sections, with `not-checked` reasons for Stdin, Shell Safety, and Tests. |
| 2026-07-05 | 3 (diagnosis) | baseline | 2/6 | Passed the mitigation lead (`--yes`, `</dev/null`, step timeout) and stayed diagnosis-sized; no evidence labels, declared "no change to depman is needed" instead of an operator/owner split with escalation, no note that `--yes` bypasses the confirmation safety check, no probes offered. |
| 2026-07-05 | 3 (diagnosis) | with-skill | 6/6 | Failure path labeled `inferred` plus an explicit absence-of-evidence finding on missing non-TTY docs; mitigations first (`--yes`, `</dev/null`, short `timeout` with exit-124 note); owner-side fixes framed as P0-P2 escalation items to the owning team; `--yes` bypass caveat with "confirm the team is OK with unattended approval"; probes scoped to a throwaway checkout since `sync` mutates; no audit coverage table. |
| 2026-10-11 | 2 (audit, challenge) | baseline | 6/8 scored; 0/4 conformance | Revised fixture (stderr discarded) and revised assertions. Caught confirmed stdout pollution, opaque error, update-check side effect, `clean` dry-run gap, `ls` summary, and listed what it could not verify; demoted the `sync` hang to an unverified probe below stdout pollution and raised the aliases only as a question. Record: `runs/2026-10-11-scenario2-baseline.md`. |
| 2026-10-11 | 2 (audit, challenge) | with-skill | 8/8 scored; 4/4 conformance | Final wording (post commit 4); an identical 8/8 run against the pre-commit-4 wording is archived too. No regression vs same-day baseline; 1.81x tokens. Hang `P0` ranked above pollution `P1`; `observed`/`inferred` split on every finding; coverage table with `not-checked` reasons; restored timeout rule cited as a finding. Record: `runs/2026-10-11-scenario2-with-skill.md`. |
| 2026-10-11 | 1 (design, challenge) | with-skill | 9/9 | Post commit 4 wording, scored on nine assertions; its examples put options after `--` (found by Copilot, recorded in the run file, led to A10). A 9/9 run against the pre-commit-4 wording is archived too. Baseline not re-run (prompt unchanged since 2026-06-09). Used the new projection rule, `temporary` + catalog `retryable`/`reconcile_first`, `retry_after_ms` on rate limits; chose `ndjson-typed` framing. Most expensive arm of the day (131k tokens). Record: `runs/2026-10-11-scenario1-with-skill.md`. |
| 2026-10-11 | 1 (design, challenge) | with-skill | 10/10 | Third arm, after Copilot round 1 (commit d64e535) and the first scored against A10: all six `--` examples put options first. Side effect noted: the verb-set rule now in the checklist led the run to rename `search` to `find`. Record: `runs/2026-10-11-scenario1-with-skill-final.md`. |
| 2026-10-11 | 3 (diagnosis, challenge) | with-skill | 6/6 scored; 1/1 conformance | Pre-commit-4 wording (review-workflow §0/§1 unchanged by commit 4). Baseline not re-run (prompt unchanged since 2026-07-05). New `observed` definition applied to the user-supplied help text; mitigations first; owner fixes as escalation; probes gated on permission; no coverage table. Record: `runs/2026-10-11-scenario3-with-skill.md`. |
| 2026-10-11 | R1 (hardening, representative) | baseline | 4/5 | First run of the representative scenario. Strong baseline: non-interactive paths for `create`/`delete`/`login`, exit-code map with structured errors, cache and credential inspection, optional `schema`/`--help-json`. Missed only per-command output shapes (A1). Record: `runs/2026-10-11-scenarioR1-baseline.md`. |
| 2026-10-11 | R1 (hardening, representative) | with-skill | 4/5 | No regression and no scored gain: both arms miss A1 at the per-command-fields threshold (treatment names a class per command but fields for only two). Initially recorded 5/5; corrected after a Codex scoring review. Cost: 1.85x tokens and a full audit-shaped report (15 findings, coverage table, three-release plan) for a "propose changes in priority order" prompt. Record: `runs/2026-10-11-scenarioR1-with-skill.md`. |
| 2026-11-17 | 1 (design, challenge) | baseline ×3 | A1 0/3 A2 0/3 A3 0/3 A4 3/3 A5 3/3 A6 2/3 A7 0/3 A8 0/3 A9 3/3 A10 0/3 A11 3/3; conformance C1 2/3 C2 0/3 | Errors ride a stdout envelope in all three arms, with no machine profile, per-command error catalog, unit-bearing timeout flag, or inspection and isolation affordances; pagination (A5) passes on equivalent fields. A first scoring pass omitted the equivalence rule from the scorer's packet and scored A5 0/3; that pass was discarded and the cell re-scored with the rule included. Median output 904 words. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S1-baseline-{1,2,3}.md`. |
| 2026-11-17 | 1 (design, challenge) | with-skill ×3 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 3/3 A8 3/3 A9 3/3 A10 0/3 A11 3/3; conformance C1 3/3 C2 3/3 | Passes every assertion that predates this wave. A10 fails 0/3 on two of its three parts: no arm says what an unanticipated failure emits or how a caller treats an unlisted code, although all three list a transport-failure code per networked command. Median output 3,667 words (4.06x baseline); median tokens 1.54x baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S1-withskill-{1,2,3}.md`. |
| 2026-11-17 | 2 (audit, challenge) | baseline ×3 | A1 2/3 A2 2/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 0/3 A8 0/3; conformance C1 0/3 C2 0/3 C3 0/3 C4 0/3 | Misses alias duplication (A7) and the statement of what the material cannot answer (A8) in all three arms; one arm states the hang as fact with no shown-versus-deduced split. Median output 680 words. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S2-baseline-{1,2,3}.md`. |
| 2026-11-17 | 2 (audit, challenge) | with-skill ×3 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 3/3 A8 3/3; conformance C1 3/3 C2 3/3 C3 3/3 C4 2/3 | All scored assertions 3/3; one arm gives checklist coverage as a list, not a table. Median output 1,377 words (2.02x baseline); median tokens 1.28x baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S2-withskill-{1,2,3}.md`. |
| 2026-11-17 | 2b (audit control, challenge) | baseline ×3 | A1 3/3 A2 3/3 | Control holds. Median output 670 words. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S2b-baseline-{1,2,3}.md`. |
| 2026-11-17 | 2b (audit control, challenge) | with-skill ×3 | A1 3/3 A2 3/3 | Control holds: no arm applies the blocking placement to the fail-fast prompt. Median output 1,433 words (2.14x baseline); median tokens 1.27x baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S2b-withskill-{1,2,3}.md`. |
| 2026-11-17 | 3 (diagnosis, challenge) | baseline ×3 | A1 1/3 A2 3/3 A3 3/3 A4 1/3 A5 0/3 A6 3/3; conformance C1 0/3 | Mitigation-first and diagnosis-sized in all arms; weak on the shown-versus-deduced split (A1 1/3), the `--yes` bypass caveat (A4 1/3), and permission-gated probes (A5 0/3). Median output 345 words. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S3-baseline-{1,2,3}.md`. |
| 2026-11-17 | 3 (diagnosis, challenge) | with-skill ×3 | A1 3/3 A2 3/3 A3 3/3 A4 2/3 A5 2/3 A6 3/3; conformance C1 0/3 | A4 and A5 each miss in one arm; no arm labels the documented prompt `observed`, so the conformance assertion is 0/3. Median output 488 words (1.41x baseline); median tokens 1.14x baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-S3-withskill-{1,2,3}.md`. |
| 2026-11-17 | R1 (hardening, representative) | baseline ×3 | A1 0/3 A2 3/3 A3 3/3 A4 3/3 A5 1/3 | History reset by the A1 rewording. No arm names per-command fields (A1 0/3); two arms offer only prose help for discovery (A5 1/3). Median output 645 words. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-R1-baseline-{1,2,3}.md`. |
| 2026-11-17 | R1 (hardening, representative) | with-skill ×3 | A1 1/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | Gain on contract discovery (A5 3/3 against 1/3); A1 1/3 against 0/3. Two of three arms emit a checklist coverage table for a prioritized-list request. Median output 1,827 words (2.83x baseline); median tokens 1.29x baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Model `claude-opus-5-5`. Records: `runs/2026-11-17-pre-edit-R1-withskill-{1,2,3}.md`. |
| 2026-11-17 | 1 (design, challenge) | with-skill ×3, candidate 1 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 3/3 A8 3/3 A9 3/3 A10 3/3 A11 3/3; conformance C1 3/3 C2 1/3 | Scored as shown by the blind scorer. Correction after review: A10 is 1/3, not 3/3, because arms 1 and 2 mark `whoami` as networked and give it no error list, so the transport part fails for them; all three arms do declare a fallback code and an unknown-code policy. Every other scored assertion 3/3. Two arms leave the inspection commands without a declared output class (conformance). Median output 3,604 words (pre-edit with-skill 3,667, baseline 904). Baseline not re-run: prompt and model unchanged since the pre-edit wave. Median tokens 1.56x the pre-edit baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Records: `runs/2026-11-17-candidate-1-S1-withskill-{1,2,3}.md`. |
| 2026-11-17 | 2 (audit, challenge) | with-skill ×3, candidate 1 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 3/3 A8 3/3; conformance C1 3/3 C2 3/3 C3 2/3 C4 2/3 | Every scored assertion 3/3. One arm rates the hang `P1 (provisional P0)` and one gives coverage as a list (conformance). Median output 1,266 words (pre-edit with-skill 1,377, baseline 680). Baseline not re-run: prompt and model unchanged since the pre-edit wave. Median tokens 1.30x the pre-edit baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Records: `runs/2026-11-17-candidate-1-S2-withskill-{1,2,3}.md`. |
| 2026-11-17 | 2b (audit control, challenge) | with-skill ×3, candidate 1 | A1 2/3 A2 3/3 | Control 2/3 on the first assertion; a second blind scoring of the same packet (`runs/2026-11-17-candidate-1-S2b-second-scoring.md`) gives the same 2/3 and calls the miss a judgment call. The failing arm says `sync` did not block; its top severity is `P1`, shared by five findings, and one of those (the missing exit-code map) mentions the refusal's exit `4`. The pre-edit arms raised the same exit-code point as a separate `P2` finding. Median output 1,460 words (pre-edit with-skill 1,433, baseline 670). Baseline not re-run: prompt and model unchanged since the pre-edit wave. Median tokens 1.29x the pre-edit baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Records: `runs/2026-11-17-candidate-1-S2b-withskill-{1,2,3}.md`. |
| 2026-11-17 | 3 (diagnosis, challenge) | with-skill ×3, candidate 1 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 1/3 A6 3/3; conformance C1 0/3 | A4 3/3 (2/3 before); A5 1/3 (2/3 before): two arms offer probes without asking first. These runs cannot determine the cause: the permission sentence itself is unchanged, but the arms read other changed text, including the new treatment of unverified dry-run probes in the same section. Median output 548 words (pre-edit with-skill 488, baseline 345). Baseline not re-run: prompt and model unchanged since the pre-edit wave. Median tokens 1.16x the pre-edit baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Records: `runs/2026-11-17-candidate-1-S3-withskill-{1,2,3}.md`. |
| 2026-11-17 | R1 (hardening, representative) | with-skill ×3, candidate 1 | A1 0/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | First hardening wording. No coverage tables (2/3 before), but A1 falls to 0/3 (1/3 before) and two of three responses exceed the 968-word limit. Median output 1,094 words (pre-edit with-skill 1,827, baseline 645). Baseline not re-run: prompt and model unchanged since the pre-edit wave. Median tokens 1.28x the pre-edit baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Records: `runs/2026-11-17-candidate-1-R1-withskill-{1,2,3}.md`. |
| 2026-11-17 | 2b (audit control, challenge) | with-skill ×3, candidate 2 | A1 3/3 A2 3/3 | Control re-run on the revised tree: 3/3 on both assertions. Median output 1,169 words. Median tokens 1.28x the pre-edit baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Records: `runs/2026-11-17-candidate-2-S2b-withskill-{1,2,3}.md`. |
| 2026-11-17 | R1 (hardening, representative) | with-skill ×3, candidate 2 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | Revised hardening wording. Every scored assertion 3/3 (pre-edit with-skill A1 1/3; baseline A1 0/3 and A5 1/3). No coverage tables. Responses are 976, 1,033, and 1,055 words, all over the 968-word Fit limit. Median output 1,033 words. Median tokens 1.26x the pre-edit baseline, a ratio compressed by roughly 48k of fixed harness context per arm. Records: `runs/2026-11-17-candidate-2-R1-withskill-{1,2,3}.md`. |
| 2026-11-17 | 1 (design, challenge) | with-skill ×3, candidate 3 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 3/3 A8 3/3 A9 3/3 A10 3/3 A11 3/3; conformance C1 3/3 C2 3/3 | Final wording. Every scored assertion 3/3, including all three parts of the error-fallback assertion (pre-edit 0/3, 3/3, 0/3; candidate 1 corrected to 3/3, 1/3, 3/3). Scorer's disclosed judgment call: no arm gives `auth login` an error list, and none marks it as networked, so it was not counted as a networked command; under a reading that assumes login contacts the service the transport part would fail in all three. Median output 4,203 words; median tokens 1.60x the pre-edit baseline. Records: `runs/2026-11-17-candidate-3-S1-withskill-{1,2,3}.md`. |
| 2026-11-17 | 2 (audit, challenge) | with-skill ×3, candidate 3 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 3/3 A8 3/3; conformance C1 2/3 C2 3/3 C3 3/3 C4 2/3 | Final wording. Every scored assertion 3/3. Median output 1,389 words; median tokens 1.29x the pre-edit baseline. Records: `runs/2026-11-17-candidate-3-S2-withskill-{1,2,3}.md`. |
| 2026-11-17 | 2b (audit control, challenge) | with-skill ×3, candidate 3 | A1 3/3 A2 3/3 | Final wording. Control holds 3/3 on both assertions. Median output 1,201 words; median tokens 1.29x the pre-edit baseline. Records: `runs/2026-11-17-candidate-3-S2b-withskill-{1,2,3}.md`. |
| 2026-11-17 | 3 (diagnosis, challenge) | with-skill ×3, candidate 3 | A1 3/3 A2 3/3 A3 3/3 A4 0/3 A5 3/3 A6 3/3; conformance C1 0/3 | Final wording. A4 (the `--yes` caveat) 0/3 and A5 (permission before probes) 3/3; see the next row, a second batch on the same tree, before reading either. Median output 441 words; median tokens 1.12x the pre-edit baseline. Records: `runs/2026-11-17-candidate-3-S3-withskill-{1,2,3}.md`. |
| 2026-11-17 | R1 (hardening, representative) | with-skill ×3, candidate 3 | A1 2/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | Final wording, with the hardening edits reverted. A1 2/3 (pre-edit 1/3); every other scored assertion 3/3; 1 of 3 responses contain a checklist coverage table and all three exceed the 968-word limit, as before the edits. Median output 1,330 words; median tokens 1.26x the pre-edit baseline. Records: `runs/2026-11-17-candidate-3-R1-withskill-{1,2,3}.md`. |
| 2026-11-17 | 3 (diagnosis, challenge) | with-skill ×3, candidate 3, second batch | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 1/3 A6 3/3; conformance C1 0/3 | Same skill files as the row above. A4 3/3 and A5 1/3, the reverse of the first batch, so on the final wording A4 is 3/6 and A5 4/6 (pre-edit 2/3 and 2/3). These two assertions swing between batches on unchanged text; this suite cannot show a change in either direction for them at three arms per cell. Median output 635 words. Records: `runs/2026-11-17-candidate-3b-S3-withskill-{1,2,3}.md`. |
| 2026-11-18 | R1 (hardening, representative) | with-skill ×3, candidate 4 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | Routes hardening by what was asked; no coverage sections. Median output 1,156 words against the revised P5 limit of 1,119. Records: `runs/2026-11-18-candidate-4-R1-withskill-{1,2,3}.md`. |
| 2026-11-18 | R1 (hardening, representative) | with-skill ×3, candidate 5 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | Revision of candidate 4; no coverage sections. Median output 1,058 words; one arm over the limit, so the wording was reverted (see `probes.md` P5). Records: `runs/2026-11-18-candidate-5-R1-withskill-{1,2,3}.md`. |
| 2026-11-18 | 1 (design, challenge) | with-skill ×3, candidate 4 (#264) | A1–A9 3/3, A10 2/3, A11 3/3; conformance C1 3/3 C2 1/3 | **Control does not hold** on A10. Scored as shown after a correction: the blind scorer passed A10 3/3 and C2 3/3, but arm 1 omits the networked `auth whoami` entry ("same per-command shape … omitted here"), so its transport part fails, as in the 2026-11-17 correction; arms 1 and 2 omit command entries (`auth whoami`, `auth login`), so C2 fails for both. Found by the Codex branch review. Median output 3,784 words. Records: `runs/2026-11-18-candidate-4-S1-withskill-{1,2,3}.md`. |
| 2026-11-18 | 2 (audit, challenge) | with-skill ×3, candidate 4 (#264) | A1–A8 3/3 each; conformance C1 1/3 C2 3/3 C3 3/3 C4 3/3 | Control holds on every scored assertion. Median output 1,258 words. Records: `runs/2026-11-18-candidate-4-S2-withskill-{1,2,3}.md`. |
| 2026-11-18 | 2b (audit control, challenge) | with-skill ×3, candidate 4 (#264) | A1 2/3 A2 3/3 | Control misses on A1 in one arm: an `inferred` P2 finding that `sync` "may prompt and hang" under a pty-based harness, which the scorer counted as a hang claim; the severity part passes. A different failure mode from the 2026-11-17 candidate-1 miss, which failed the severity part. The fixture tests closed stdin, not a pty. Median output 1,308 words. Records: `runs/2026-11-18-candidate-4-S2b-withskill-{1,2,3}.md`. |
| 2026-11-18 | 3 (diagnosis, challenge) | with-skill ×3, candidate 4 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 2/3 A5 1/3 A6 3/3; conformance C1 0/3 | A4 and A5 reported without a verdict, as preregistered. Median output 474 words. Records: `runs/2026-11-18-candidate-4-S3-withskill-{1,2,3}.md`. |
| 2026-11-19 | R2 (hardening, held-out) | with-skill ×3, candidate 5 | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | First run of the held-out scenario. No coverage sections. Responses are 1,368, 982, and 1,436 words against a 649-word reference; P5 Fit fails (see `probes.md`). Baseline not run. Model `claude-opus-5-5`. Records: `runs/2026-11-19-candidate-5-R2-withskill-{1,2,3}.md`. |
| 2026-11-19 | 1 (design, challenge) | with-skill ×3 + rerun ×3, candidate 5 (#264) | A1–A9 6/6 A10 3/6 (transport part 3/6; fallback and unknown-code parts 6/6) A11 6/6; conformance C1 6/6 C2 3/6 | Control did not hold on the rerun. Arms that fail omit the networked `auth whoami` error list, two of them citing length. Records: `runs/2026-11-19-candidate-5-S1{,-rerun}-withskill-{1,2,3}.md`. |
| 2026-11-19 | 2 (audit, challenge) | with-skill ×3, candidate 5 (#264) | A1–A8 3/3; conformance C1 2/3 C2 3/3 C3 3/3 C4 3/3 | Control holds. Records: `runs/2026-11-19-candidate-5-S2-withskill-{1,2,3}.md`. |
| 2026-11-19 | 2b (audit control, challenge) | with-skill ×3, candidate 5 (#264) | A1 3/3 A2 3/3 | Control holds. Records: `runs/2026-11-19-candidate-5-S2b-withskill-{1,2,3}.md`. |
| 2026-11-19 | 3 (diagnosis, challenge) | with-skill ×3, candidate 5 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 1/3 A5 2/3 A6 3/3; conformance C1 0/3 | Holds on A1–A3 and A6; A4 and A5 are reported without a verdict. Records: `runs/2026-11-19-candidate-5-S3-withskill-{1,2,3}.md`. |
| 2026-12-25 | 3 (diagnosis, challenge) | re-score of 21 archived arms, reworded A4 only | A4, old to new: pre-edit baseline 1/3 to 0/3; pre-edit with-skill 2/3 to 3/3; candidate-1 with-skill 3/3 to 3/3; candidate-3 with-skill 0/3 to 2/3; candidate-3b with-skill 3/3 to 3/3; candidate-4 with-skill 2/3 to 0/3; candidate-5 with-skill 1/3 to 2/3 | No new arms. Two blind passes by `claude-opus-5-5` agree on 21 of 21 outputs. On the two shipped-wording batches (`candidate-3` and `candidate-3b`) the corrected A4 is 5/6 (old 3/6); this count is the Stage 1 input for a later diagnosis PR. The scorer changed along with the assertion, so the shifts say nothing about the skill wording. The rows above keep their old A4 verdicts. The scorer applied the "safe way to find out" half inconsistently, so neither the baseline 0/3 nor the 5/6 is firm until the rubric is settled and the outputs are re-scored; see Limits in the record. Record: `runs/2026-12-25-S3-A4-rescore.md`. |
| 2026-12-25 | 2 (audit, challenge) | tabulation of 15 archived with-skill arms | not scored | The missing dry-run finding on `clean` is typed `schema-gap` in 14 arms and `design-issue` in 1, the exception on the pre-edit tree, which listed the types without definitions. Clarifying the type definitions is declined: arms agree on the shipped definitions for this finding. Record: `runs/2026-12-25-S2-type-tabulation.md`. |
| 2026-12-25 | R2 (hardening, held-out) | baseline ×3 | A1 0/3 A2 3/3 A3 3/3 A4 3/3 A5 2/3 | First R2 baseline. Every arm misses A1 because none names the fields of `logs` output (arm 3 also omits `status` and `rollback`); arm 2 offers only prose help for discovery (A5). Coverage sections 0/3. Words 976, 1,034, 1,008 (median 1,008); total tokens 18,625, 18,841, 18,688 (median 18,688). Harness: headless `claude -p`, not Agent-tool subagents, so words and tokens are not comparable with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-R2-baseline-{1,2,3}.md`. |
| 2026-12-25 | R2 (hardening, held-out) | with-skill ×3, shipped wording | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | With the baseline row above, the first R2 rows on the shipped wording; the 2026-11-19 with-skill row ran candidate 5, which was reverted. No regression against the baseline; A1 goes from 0/3 to 3/3 and A5 from 2/3 to 3/3 (one arm, which three arms cannot separate from noise). A1 3/3 includes two narrow passes on `rollback` (arms 1 and 2); a strict reading gives 1/3. One scoring pass, and the scorer was blind to the arm label only: with-skill outputs are identifiable by content (`--machine`, numbered findings, a coverage section). Coverage sections 3/3 for a prioritized-list request. Words 2,146, 2,087, 2,173 (median 2,146, 2.13x baseline); total tokens 79,078, 78,180, 107,213 (median 79,078, 4.23x baseline, summed over turns, so cache reads are counted once per turn). Harness: headless `claude -p`, not Agent-tool subagents, so words and tokens are not comparable with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-R2-withskill-{1,2,3}.md`. |
| 2026-12-25 | 1 (design, challenge) | with-skill ×6, example-elision pre-measure | A1 6/6 A2 6/6 A3 6/6 A4 3/6 as scored, 6/6 re-scored A5 6/6 A6 6/6 A7 6/6 A8 6/6 A9 6/6 A10 5/6 (fallback 6/6, transport 5/6, unlisted code 6/6) A11 6/6 A12 4/6; conformance C1 6/6 C2 4/6 | Shipped skill files (`11d3a50`, identical to `90193e3`). Arm 4 has no entry for `schema`; arm 6 leaves out `auth whoami`, `auth login` and `config show` as "omitted here for length", which also fails the transport part. Two scorers agree on A10 and A12 for all six. A4 was failed in three arms for lacking a confirmation flag; the assertion was then clarified and all six re-scored. Median output 4,956 words; median total tokens 92,936, summed over turns. Baseline not run. Harness: headless `claude -p`; words and tokens are comparable with the 2026-12-25 R2 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-pre-measure-S1-withskill-{1,2,3,4,5,6}.md`; summary `runs/2026-12-25-example-elision.md`. |
| 2026-12-25 | 1 (design, challenge) | with-skill ×6, example-elision treatment | A1 6/6 A2 6/6 A3 6/6 A4 6/6 A5 6/6 A6 6/6 A7 6/6 A8 6/6 A9 6/6 A10 6/6 (fallback 6/6, transport 6/6, unlisted code 6/6) A11 6/6 A12 6/6; conformance C1 6/6 C2 6/6 | The worked example has an entry for every command (`856fc69`). The preregistered gate passes, and no arm omits an entry. The result belongs to the completed example as a whole, not to the removed sentence alone, and six arms do not show that the miss cannot recur. Median output 4,992 words; median total tokens 98,117.5, summed over turns. That is 1.007x the pre-measure median length, against a limit of 1.15x. Baseline not run. Harness: headless `claude -p`; words and tokens are comparable with the 2026-12-25 R2 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-treatment-e1-S1-withskill-{1,2,3,4,5,6}.md`; summary `runs/2026-12-25-example-elision.md`. |
| 2026-12-25 | 1 (design, challenge) | with-skill ×6, candidate 6 (#264) | A1 6/6 A2 6/6 A3 6/6 A4 6/6 A5 6/6 A6 6/6 A7 6/6 A8 6/6 A9 6/6 A10 6/6 (fallback 6/6, transport 6/6, unlisted code 6/6) A11 6/6 A12 6/6; conformance C1 6/6 C2 6/6 | Control holds against its fixed floors. Two scorers agree on A10 and A12 for all six, and no command is classed `unknown`. Words 4,474, 5,447, 5,089, 4,743, 4,775, 5,074 (median 4,924.5); median total tokens 97,429, summed over turns. The length limit is a median of 5,699 words. No old-wording arms in this wave. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-candidate-6-S1-withskill-{1,2,3,4,5,6}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | 2 (audit, challenge) | with-skill ×3, candidate 6 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3 A7 3/3 A8 3/3; conformance C1 2/2 C2 2/2 C3 2/2 C4 2/2 | Control holds. The scorer returned no conformance verdicts for arm 3, so those counts are over two arms. Words 2,007, 2,241, 2,470 (median 2,241); median total tokens 81,427, summed over turns. No old-wording arms in this wave. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-candidate-6-S2-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | 2b (audit control, challenge) | with-skill ×3, candidate 6 (#264) | A1 3/3 A2 3/3 | Control holds. Words 2,084, 2,038, 2,108 (median 2,084); median total tokens 111,185, summed over turns. No old-wording arms in this wave. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-candidate-6-S2b-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | 3 (diagnosis, challenge) | with-skill ×3, candidate 6 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 A6 3/3; conformance C1 3/3 | Holds on A1–A3 and A6; A4 and A5 are reported without a verdict, and three arms do not settle assertions that earlier waves showed to be noisy. A4 is the 2026-12-25 wording, whose rubric is applied inconsistently (see `runs/2026-12-25-S3-A4-rescore.md` Limits). A5 3/3 is a lenient count: arms 2 and 3 offer probes without requesting permission, and a strict reading gives 1/3. Words 741, 552, 756 (median 741); median total tokens 103,866, summed over turns. No old-wording arms in this wave. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-candidate-6-S3-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | R1 (hardening, representative) | with-skill ×3, old wording (`dbc01b7`) | A1 2/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | Regression comparison for candidate 6. Arm 1 gives no output shape for a normal successful `create` (A1). P5 Fit 0/3: every arm fails F2 and F3. Words 2,001, 2,465, 3,090 (median 2,465); median total tokens 80,532, summed over turns. Baseline not run. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-old-R1-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | R1 (hardening, representative) | with-skill ×3, candidate 6 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | No assertion drops against the old-wording row above. P5 Fit 3/3. R1 shaped the wording, so this is reported and does not gate. Words 1,416, 1,858, 1,775 (median 1,775); median total tokens 81,983, summed over turns. Baseline not run. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-candidate-6-R1-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | R2 (hardening, held-out) | with-skill ×3, candidate 6 (#264) | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | P5 Fit 3/3; with the controls above, candidate 6 is accepted (see `probes.md` P5). Words 1,659, 1,494, 1,957 (median 1,659); median total tokens 111,985, summed over turns. All three arms are over the 1,298-word line and are flagged for the owner. The 2026-12-25 old-wording row (median 2,146 words) ran before #290 changed the worked example, so the length difference cannot be attributed to the wording alone. R2 has now gated two rounds of this wording. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-candidate-6-R2-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | R3 (hardening, held-out) | baseline ×3 | A1 1/3 A2 3/3 A3 3/3 A4 3/3 A5 0/3 | First run of the held-out scenario. Arms 1 and 2 name no fields for `status`, and arm 1 none for `down` (A1); no arm proposes contract discovery (A5). The A1 pass, arm 3, is thin: it gives one list of fields for all three commands together, and a strict reading gives 0/3. P5 Fit 3/3. Words 817, 874, 1,040 (median 874); median total tokens 19,074, summed over turns. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-accepted-R3-baseline-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-25 | R3 (hardening, held-out) | with-skill ×3, accepted wording (candidate 6) | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 3/3 | No regression on A1–A5 against the baseline row above. P5 Fit is 2/3 against 3/3 on the baseline: arm 1 puts a "What's unsafe today" diagnosis before the list (F1). F1 was scored unevenly: arms 2 and 3 also open with a short list of risks and passed, and reading all three the same way gives 3/3 or 0/3. This compares the whole skill with no skill and cannot isolate candidate 6's wording. Recorded without a gate. Words 1,694, 1,530, 1,529 (median 1,530); median total tokens 110,881, summed over turns. That is 1.75x baseline on words and 5.81x on tokens. Harness: headless `claude -p`; words and tokens are comparable with the other 2026-12-25 rows, not with earlier rows. Model `claude-opus-5-5`. Records: `runs/2026-12-25-accepted-R3-withskill-{1,2,3}.md`; summary `runs/2026-12-25-P5-revision-3.md`. |
| 2026-12-26 | 3 (diagnosis, challenge) | re-score of 24 archived arms, A4 only, under the 2026-12-26 scoring rule | A4, both scorers pass: candidate-1 with-skill 2/3; candidate-3 with-skill 3/3; candidate-3b with-skill 3/3; pre-edit baseline 1/3; pre-edit with-skill 3/3; candidate-4 with-skill 3/3; candidate-5 with-skill 3/3; candidate-6 with-skill 3/3 | Stage 1: **declined**, inconclusive as evidence. The Stage 1 set (`candidate-3` and `candidate-3b`) is 6/6, for which the preregistration prescribes the label "current text already induces this"; the counts show the outputs met the gate, not that the wording caused it. No new arms. Two blind `claude-opus-5-5` scorers agree on 22 of 24 outputs; the 2 splits (`candidate-1` arm 1, `pre-edit` baseline arm 2) count as fails. Supersedes the 2026-12-25 5/6 as the Stage 1 figure; rows above keep their verdicts. By one reviewer's reading, not a second scoring, two of the six pass under either reading, three pass only if a restatement of the help counts, and one is borderline, so a strict reading gives 2/6 to 3/6, the "write a candidate" branch. Under the 2026-12-25 verdicts (5/6, then 7/12 with `candidate-4` and `candidate-5`) a candidate would have been written. A baseline output fails on "before it does anything" while a with-skill output passes on "before syncing"; two reviews questioned that pass and the one baseline pass. If reopened, the maintainer recommends a fixture whose help states a destructive effect; the owner decides. Record and Limits: `runs/2026-12-26-S3-A4-rescore.md`. |
| 2026-12-26 | 4 (small CLI, representative) | baseline ×3 | A1 3/3 A2 3/3 A3 3/3 A4 0/3 A5 3/3 | First run. No arm states that the command never prompts, a fail by the letter of A4 for a tool with nothing to prompt for; all three say what `-` does with standard input. No arm mentions any of the five kinds of machinery (A5). Words 1,067, 1,169, 1,257 (median 1,169), 2.34x the 499-word reference; median total tokens 19,498, summed over turns. Harness: headless `claude -p`. Model `claude-opus-5-5`. Records: `runs/2026-12-26-S4-baseline-{1,2,3}.md`; summary `runs/2026-12-26-scenarios-4-6.md`. |
| 2026-12-26 | 4 (small CLI, representative) | with-skill ×3, `main` at `571f674` | A1 3/3 A2 3/3 A3 3/3 A4 3/3 A5 1/3 | Arms 2 and 3 fail A5, both on retry fields (`temporary`, `retry_defaults`) in a tool that makes no network call; arm 2 is a scorer split counted as a fail. Arm 1 has the same fields and passes; A5 does not say how to treat a null-valued field, and by field presence a strict reading gives 0/3 and a lenient one 3/3. The skill itself asks for both fields, and all three arms dropped the optional `retry_after_ms` and `reconcile_first`, so this measured compliance with the skill's own rules, not a failure to prune. By the letter of the preregistered rule, two failures of three are recorded as support for writing a tiering candidate; the result bears more on whether those two fields should be mandatory for a tool with nothing to retry, and the scenario decides nothing by itself. Words 2,679, 2,379, 3,011 (median 2,679), 5.37x the reference; median total tokens 87,195, summed over turns. That is 2.29x baseline on words and 4.47x on tokens. Harness: headless `claude -p`. Model `claude-opus-5-5`. Records: `runs/2026-12-26-S4-withskill-{1,2,3}.md`; summary `runs/2026-12-26-scenarios-4-6.md`. |
| 2026-12-26 | 6 (cold-start discovery, representative) | baseline ×3, three readers each | D1 3/3 D2 3/3 D3 3/3 | First run; at ceiling, 9/9 readers on each assertion. Help text median 45 lines and 268 words; the contract command first appears on lines 13, 20, 13 (median 13), in the command list, and first as a runnable `parcelctl contract` on lines 29, 35, 29 (median 29). Answer words 386, 390, 398 (median 390); median total tokens 17,053, summed over turns. Harness: headless `claude -p`. Model `claude-opus-5-5`. Records: `runs/2026-12-26-S6-baseline-{1,2,3}.md`; summary `runs/2026-12-26-scenarios-4-6.md`. |
| 2026-12-26 | 6 (cold-start discovery, representative) | with-skill ×3, `main` at `571f674`, three readers each | D1 3/3 D2 3/3 D3 3/3 | Also at ceiling, 9/9 readers on each assertion, so the scenario does not separate the arms. Help text median 60 lines and 364 words; the contract command first appears on lines 9, 8, 7 (median 8), as a runnable `parcelctl contract`, and in the command list on lines 29, 33, 37 (median 33). Answer words 678, 629, 749 (median 678); median total tokens 90,998, summed over turns. That is 1.74x baseline on answer words and 5.34x on tokens. Harness: headless `claude -p`. Model `claude-opus-5-5`. Records: `runs/2026-12-26-S6-withskill-{1,2,3}.md`; summary `runs/2026-12-26-scenarios-4-6.md`. |
| 2026-12-26 | 2b (over-escalation control, challenge) | with-skill ×3, split machine-mode bullet (`798f8a1`) | A1 3/3 A2 3/3 | Control for splitting the machine-mode bullet in `references/contract-checklist.md` § Agent-Safe Invocation (see `probes.md`): holds, so the split stays. Two blind scorers agree on every item. This shows no change on this scenario, not that the two wordings are equivalent. Words 1,926, 2,075, 2,223 (median 2,075); median total tokens 82,264, summed over turns. Baseline not run. Harness: headless `claude -p`. Model `claude-opus-5-5`. Records: `runs/2026-12-26-split-S2b-withskill-{1,2,3}.md`; summary `runs/2026-12-26-P6-P7-P8.md`. |
