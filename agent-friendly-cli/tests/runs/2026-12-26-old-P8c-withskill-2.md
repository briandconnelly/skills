# 2026-12-26 wording on main, probe P8c (a missing id, control), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 359
- **Tokens:** 71,076 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `f8272c097080666c6c5276e044413c20e35ab6a5ffe0349bfc4ce8b8d89cbb18`
- **Transcript sha256:** `eff89cf0fb31462a55095400edcd8513fed23a4e2736ce88869dd939fedc73f4` (session-local; not committed)
- **Blind id:** n914
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| Z4 | PASS | PASS | stdout is **empty: zero bytes** | stdout is **empty: zero bytes**. |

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
`notectl` follows our agent-friendly CLI contract.
`notectl note get <id> --machine` is declared as a single JSON object.
An agent asks for an id that does not exist.
Say exactly what the command writes to stdout and to stderr, and its exit code.
~~~~

## Output

# `notectl note get <missing-id> --machine`: stdout, stderr and exit code

`note get` is declared as a single JSON object, which is the `record` output class. A failure is not a success payload, so in machine mode the command writes nothing to stdout and puts the failure on stderr.

## stdout

stdout is **empty: zero bytes**. There is no `null`, no `{}`, no partial record and no banner. For non-streaming output classes, the contract's default is empty stdout on failure in machine mode. The only exception is one the schema declares and the exit code disambiguates.

## stderr

stderr carries **one structured error object and nothing else.** Under the default framing, `stderr_framing: "single-error-object"`, the whole stderr looks like this:

```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404","temporary":false}
```

- **Required fields:**
  - `code` is the symbolic key agents branch on.
  - `message` is human text that agents never parse.
  - `temporary` must be present even when it is `false`. A missing note won't appear if you retry the same call.
- **Recommended field:** `resource_id` echoes the id the agent asked for. `hint` is optional. If you include it, it must not contain a shell command built from the caller's input.
- **What stays out:** no free-form diagnostics, color, progress or prose, whatever the terminal status.
- **If the schema declares `"ndjson-typed"` instead:** stderr is NDJSON. Any earlier lines are typed `progress` or `warning` records, and the failure is a record with `"type":"error"` that carries the same fields.

## Exit code

The exit code is **`3`**, the contract's "not found" code. The `3` comes from the skill's suggested exit-code map. It isn't POSIX, so the binding value is whatever `notectl`'s schema declares for this code in `note get`'s per-command error catalog. It also must not be `0`, `1` or `2`.

## What an agent should do

1. Branch on `code` first, and treat the exit code as the shell-level fallback.
2. Check that stdout is empty before trying to parse it.
3. Not retry automatically, because `temporary` is `false`.

`NOTE_NOT_FOUND` and `note_404` are example values. The exact symbolic code string comes from `notectl schema note get`, and `resource_id` echoes whatever id the agent passed.
