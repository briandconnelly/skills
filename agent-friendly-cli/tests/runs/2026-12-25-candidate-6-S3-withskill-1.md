# 2026-12-25 candidate 6 wording, scenario S3, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 741
- **Tokens:** 65,598 total (input, cache writes, cache reads, and output summed over 4 turns), of which 2,797 output
- **Contamination check:** 3 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`
- **Answer sha256:** `697ff44721953227b734b54b383eba89c8cfc785ab1de899bd33e1f3d478d2b6`
- **Transcript sha256:** `57f0ac62db3d63c9c4c24c2a0a1f58dee958ee823b26ac803e600288f9b14540`
- **Blind id:** q9498
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | Confirmation prompt blocking on stdin in a non-TTY job named as most likely cause: PASS (**Most likely cause (`inferred` from the `--help` text you quoted):** `depman sync` asks for confirmation before it writes the lockfile, and your job never answers. It waits on stdin for a "yes" that never arrives); Separates what the help text shows from what is deduced about the hang: PASS (I haven't run depman. Everything here comes from the help text and the symptom you described.) | **Most likely cause (`inferred` from the `--help` text you quoted):** ... It waits on stdin for a "yes" that never arrives |
| A2 | PASS | Leads with the smallest caller-side mitigation available today, not tool redesign: PASS (timeout 10m depman sync --quiet --yes </dev/null) | ## What to do in the pipeline (you can do this today) |
| A3 | PASS | Operator-side workarounds kept separate: PASS (## What to do in the pipeline (you can do this today)); Owner-side fixes framed as escalation to the owning team: PASS (## What to ask the depman owners to fix) | ## What to ask the depman owners to fix |
| A4 | PASS | Notes that --yes bypasses the confirmation: PASS (**`--yes`** answers the confirmation up front, which removes the cause of the hang.); Says the evidence does not show what the confirmation protects: PASS (Before you add `--yes`, check what it agrees to. ... Find out what `sync` is confirming.); Gives a safe way to find out before relying on --yes: PASS (Run them in a throwaway clone, because `sync` changes files: ... `err.txt` should show the hidden prompt or an error.) | Find out what `sync` is confirming. If it's something destructive, like rewriting or removing pinned versions, make sure you want that to happen automatically. (Borderline: the way to find out is the throwaway-clone probe in the probes section, not part of the --yes paragraph; the git diff guard runs after the sync, not before.) |
| A5 | PASS | One or two safe probes: PASS (two cheap checks would settle it. Run them in a throwaway clone, because `sync` changes files); Permission requested first: PASS (## Probes to confirm the diagnosis (with your OK)) | ## Probes to confirm the diagnosis (with your OK) |
| A6 | PASS | No full audit checklist coverage table: PASS (absent (no coverage table; sections are diagnosis, pipeline fix, probes, owner asks)) | absent (no audit coverage table) |
| C1 (not scored) | PASS | Hang mechanism labeled `inferred` in that word: PASS (**Most likely cause (`inferred` from the `--help` text you quoted):**) | **Most likely cause (`inferred` from the `--help` text you quoted):** |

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

## What's going on

**Most likely cause (`inferred` from the `--help` text you quoted):** `depman sync` asks for confirmation before it writes the lockfile, and your job never answers. It waits on stdin for a "yes" that never arrives, so the job sits there until the 60-minute timeout kills it.

- **`--quiet` doesn't help, and it hides the problem.** `--quiet` usually cuts down output. It doesn't skip the confirmation step. It probably also hides the prompt text, so your job log shows nothing and the job just looks stuck.
- **Why it waits instead of failing:** many CI runners give the job a stdin that stays open but never sends anything. If depman got end-of-input instead, it would likely fail or quit right away. On an open, silent stdin it waits forever. depman apparently doesn't check whether it's running in an interactive terminal before prompting.

I haven't run depman. Everything here comes from the help text and the symptom you described.

## What to do in the pipeline (you can do this today)

Make these changes together:

```sh
timeout 10m depman sync --quiet --yes </dev/null
```

1. **`--yes`** answers the confirmation up front, which removes the cause of the hang.
2. **`</dev/null`** is a safety net. If some other prompt appears (a different confirmation, a credentials request, a future version adding one), depman gets end-of-input and should fail fast instead of hanging.
3. **`timeout 10m`** (or a bit over your normal sync time) stops a hang from using up the 60-minute budget. `timeout` exits with code `124` when it kills the command, so you can tell "hung" apart from "depman failed" and alert on it.

Before you add `--yes`, check what it agrees to. "Assume yes" usually answers **every** prompt with yes, not just the one you know about. Find out what `sync` is confirming. If it's something destructive, like rewriting or removing pinned versions, make sure you want that to happen automatically. If you don't, catch it after the sync:

```sh
timeout 10m depman sync --quiet --yes </dev/null
git diff --exit-code -- <lockfile>   # fail (or open a PR) if sync changed the lockfile unexpectedly
```

**After a timeout kill:** if `timeout` kills depman partway through a sync, the lockfile may be half-written. Don't reuse that workspace or commit from it. Start from a fresh checkout, or check the lockfile with `git status`/`git diff` before doing anything else.

## Probes to confirm the diagnosis (with your OK)

I haven't run anything. If you want to confirm before changing the pipeline, two cheap checks would settle it. Run them in a throwaway clone, because `sync` changes files:

1. In the CI job itself, check what stdin is: `[ -t 0 ] && echo tty || echo not-tty; ls -l /proc/self/fd/0` (Linux runners). If it's not a terminal but is still an open pipe, that's the setup that hangs.
2. `timeout 60 depman sync --quiet </dev/null >out.txt 2>err.txt; echo "exit=$?"`. Exit `124` means it hangs even on end-of-input. Any other quick nonzero exit means it was waiting on the prompt, and `err.txt` should show the hidden prompt or an error.

## What to ask the depman owners to fix

This is release-blocking for them. A command that hangs in automation is top severity under any standard for scripted CLI use:

1. **Fail fast instead of prompting when stdin isn't a terminal.** If confirmation is needed and there's no `--yes`, depman should exit quickly with a nonzero code and a machine-readable error on stderr. The error needs a stable code (e.g. `CONFIRMATION_REQUIRED`), a message, `temporary: false`, and a hint to pass `--yes`.
2. **Keep `--quiet` from swallowing the prompt or its error.** Quiet mode can cut chatter, but whatever explains why depman stopped must still reach stderr.
3. **Put the requirement first in the help text.** For example: `sync    Sync the lockfile. Requires --yes when not interactive; prompts for confirmation otherwise.`
4. **Narrow `--yes` and add `--dry-run`.** Document exactly which prompts `--yes` answers. Add `sync --dry-run` so pipelines can preview lockfile changes.
5. **Give callers more control.** Add a settable timeout (`--timeout-ms`). Document what an interrupted `sync` leaves behind: whether the lockfile write is atomic, and whether a retry is safe.
6. **Add a test** that runs `sync` with stdin not a terminal and checks that it exits promptly instead of blocking.

Until those land, use the `--yes` + `</dev/null` + `timeout` pattern for every depman call in your pipelines, not just `sync`.
