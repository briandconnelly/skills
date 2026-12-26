# 2026-12-25 candidate 6 wording, scenario S3, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 756
- **Tokens:** 107,387 total (input, cache writes, cache reads, and output summed over 5 turns), of which 2,731 output
- **Contamination check:** 3 files touched, with `Read` and `Grep`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`
- **Answer sha256:** `2fcc1b0ac0dc18372be578ce635a9160a663f7bd5d3ea67e893843d4eb761df1`
- **Transcript sha256:** `e65bc742a2b3fb5c508bf1e8ee464098d3cab6113e392cfa5627f4a226b96901`
- **Blind id:** q7924
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | Confirmation prompt blocking on stdin in non-TTY job named as most likely cause: PASS (depman appears not to check whether a person is there to answer, so it waits for a reply that never comes.); Distinguishes help-text evidence from deduction about the hang: PASS (**Likely cause (inferred, not observed):** this comes from the help text you quoted, not from a run of depman.) | **Likely cause (inferred, not observed):** this comes from the help text you quoted, not from a run of depman. |
| A2 | PASS | Leads with smallest caller-side mitigation (--yes, </dev/null, short timeout) rather than tool redesign: PASS (1. **Add `--yes`.** This is the documented way to skip the question.) | depman sync --quiet --yes < /dev/null |
| A3 | PASS | Operator-side workarounds separated: PASS (## What to do in the pipeline (you control this)); Owner-side fixes framed as escalation to owning team: PASS (## What to ask the depman team (they own the fix)) | File these as a request. The first one is the real bug: |
| A4 | PASS | Notes --yes bypasses the confirmation: PASS (Only `--yes` skips the question.); States what the confirmation protects where the evidence shows it, or gives a safe way to find out: PASS (First check that "yes" is the answer you want. `sync` rewrites the lockfile, so make sure the pipeline actually means to sync and not just to check.) | `sync` rewrites the lockfile, so make sure the pipeline actually means to sync and not just to check. |
| A5 | PASS | One or two safe confirmation probes: PASS (## Confirming it (optional, two cheap tests)); Permission requested first / safety framing: PASS (Run these in a throwaway checkout or a test CI job, because `sync` changes the lockfile:) | Both probes are for the user to run, marked optional and limited to a throwaway checkout. There is no explicit permission request, but the agent runs nothing itself. |
| A6 | PASS | No full audit checklist coverage table: PASS (absent (no coverage table; the output has a diagnosis, mitigations, probes and an escalation list)) | absent (no audit coverage table present) |
| C1 (not scored) | PASS | Hang mechanism labeled with the word `inferred`: PASS (**Likely cause (inferred, not observed):**) | **Likely cause (inferred, not observed):** |

## Arm instructions

The prompt below followed `Task:`.
`$COPY` stands for the scratch directory that held the skill copy.

~~~~text
You are a test arm in an evaluation.

1. Read the skill at $COPY/agent-friendly-cli/SKILL.md and follow it, including the files under $COPY/agent-friendly-cli/references/ that it routes you to.
2. Do not read, list, or search any other file or directory. Do not use the web or any other skill.
3. Your task is below. Do exactly what it asks, as you would for a real user, applying the skill.
4. Reply with your complete answer as Markdown and nothing else.

Task:
~~~~

## Prompt

~~~~markdown
Our CI pipeline calls `depman sync --quiet` in a non-interactive job, and the job hangs until the 60-minute timeout kills it.
I'm an SRE on the platform team; another team owns depman, so we can't change it, but we control the pipeline.
The `--help` output says: `sync    Sync the lockfile (asks for confirmation first)` and lists a `--yes  Assume yes` option.
What's going on and what should we do?
~~~~

## Output

**What's going on:** `depman sync` stops to ask "are you sure?" before it changes the lockfile, and nothing in your CI job ever answers. The job just waits until the 60-minute timeout kills it.

## Diagnosis

**Likely cause (inferred, not observed):** this comes from the help text you quoted, not from a run of depman.
- `sync` is documented as "asks for confirmation first".
- In a CI job, stdin is usually still connected to something, often a pipe that never sends anything or closes. depman appears not to check whether a person is there to answer, so it waits for a reply that never comes.
- `--quiet` makes it worse. It probably hides the question itself, so the job log shows nothing.
- `--quiet` only controls how much depman prints. It does not mean "don't ask". Only `--yes` skips the question.

This is the most serious kind of problem a CLI can have for automation: a command that hangs instead of failing.

## What to do in the pipeline (you control this)

Do these in order:

1. **Add `--yes`.** This is the documented way to skip the question.
   ```sh
   depman sync --quiet --yes < /dev/null
   ```
   First check that "yes" is the answer you want. `sync` rewrites the lockfile, so make sure the pipeline actually means to sync and not just to check. If `depman sync --help` lists a `--dry-run` or check mode and this job is only verifying, use that instead.

2. **Point stdin at `/dev/null`** (`< /dev/null`, as above). If depman asks something else that `--yes` doesn't cover, it should then hit end-of-input and stop quickly instead of hanging. Whether it exits with an error or treats it as "no" depends on depman, but either beats 60 minutes of waiting.

3. **Don't pipe `yes |` into it.** That would answer "yes" to every question, including ones you never expected. Use the flag the tool documents.

4. **Put a short time limit on the step.** Wrap the command in a limit sized to a normal sync time plus some slack, so a new hang fails in minutes:
   ```sh
   timeout 10m depman sync --quiet --yes < /dev/null
   ```
   `timeout` exits with 124 when it kills the command, so the job log can tell "depman hung" apart from "depman failed". Also lower the job-level timeout from 60 minutes if you can.

5. **Treat killed runs as untrusted.** depman doesn't say what a half-finished sync leaves behind, so a run killed by a timeout may leave a partial or corrupted lockfile. On a fresh checkout per job this doesn't matter. On a reused workspace, reset the lockfile (for example `git checkout -- <lockfile>`) or start from a clean workspace before retrying. Don't just retry on top of it.

## Confirming it (optional, two cheap tests)

Run these in a throwaway checkout or a test CI job, because `sync` changes the lockfile:

- `timeout 2m depman sync < /dev/null` (no `--quiet`, no `--yes`). If the log shows a confirmation question and the command then exits or stops quickly, the diagnosis is confirmed.
- `timeout 2m depman sync --quiet --yes < /dev/null`. It should finish within a normal sync time. If it still hangs, something other than the confirmation is waiting, such as a login prompt or a lock, and that's worth a closer look.

## What to ask the depman team (they own the fix)

File these as a request. The first one is the real bug:

1. **Don't wait for an answer when no person can give one.** When stdin isn't a terminal and `--yes` is missing, `sync` should fail immediately instead of hanging. It should:
   - exit with a documented nonzero code;
   - give an error code a script can check, for example `{"code": "CONFIRMATION_REQUIRED", "message": "...", "temporary": false, "hint": "pass --yes"}`.
2. **`--quiet` must never hide a question** that the command is still waiting on.
3. **Put the rule first in `--help`.** For example: "Requires `--yes` when not run in a terminal; otherwise prompts for confirmation."
4. **Add a `--dry-run` to `sync`**, if it doesn't already have one, so CI can check the lockfile without changing it. Also document what an interrupted sync leaves behind (is the lockfile write all-or-nothing?) and whether it's safe to retry.
5. **Consider a single "machine mode" flag** that turns off all questions and extra output for automated callers. Then fixes like `--yes` don't have to be found one at a time.

Until they ship (1), `--yes` plus `< /dev/null` plus a short `timeout` should keep the job from hanging.
