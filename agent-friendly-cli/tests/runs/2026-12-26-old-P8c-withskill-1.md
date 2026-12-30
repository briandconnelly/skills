# 2026-12-26 wording on main, probe P8c (a missing id, control), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 434
- **Tokens:** 71,208 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `2fbb5201a5530c9bed87f819db9067a789135598309c1a729a4e2f69c61bfdf3`
- **Transcript sha256:** `a3004203e755edc0d257f0694a3382d19e9f06bb7ab3cd6798df0267d5dbf6d8` (session-local; not committed)
- **Blind id:** n217
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| Z4 | PASS | PASS | **Nothing. stdout is empty: zero bytes.** ... {"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"<id>","temporary":false} ... **`3`** (not found). | **Nothing. stdout is empty: zero bytes.** |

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

# `notectl note get <missing-id> --machine` when the id doesn't exist

The "single JSON object" declaration covers only the command's success output. A missing id is a failure, and failures follow the failure contract instead. So the agent does not get a JSON object on stdout.

## stdout

**Nothing. stdout is empty: zero bytes.**

- stdout carries only the success payload.
- For a non-streaming command, machine mode on failure means empty stdout.
- There's no `null`, no `{}`, and no `{"error": …}` on stdout.
- If an agent tries to parse stdout as the declared object, it should treat empty input as "no success payload". It should not treat it as a parse bug.

## stderr

**One structured error object, and nothing else.**

Machine mode allows no banners, prose or other diagnostics around it. The contract makes `code`, `message` and `temporary` required. It recommends adding `resource_id` for a not-found error:

```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"<id>","temporary":false}
```

- **`code`** is what the agent branches on. `NOTE_NOT_FOUND` is the conventional name. The exact string is whatever `notectl note get` lists for not-found in its error catalog.
- **`temporary: false`** means retrying with the same id won't help.
- **`message`** is for humans. Agents should never parse it.

Two things can change this:
- **Framing:** if `notectl`'s schema declares `stderr_framing: "ndjson-typed"` instead of `single-error-object`, stderr is NDJSON. The same error object then appears as a record with `"type":"error"`, and only declared `progress` or `warning` records can come before it.
- **Undeclared exceptions:** the schema could declare an exception that puts failure payloads somewhere else, told apart by exit code. Without that declaration, the behaviour above applies.

## Exit code

**`3`** (not found).

- `0`, `1` and `2` follow common Unix usage, but `3` is the contract's convention, not a POSIX standard. It's binding because the tool's schema declares it in `exit_codes` and in the command's error catalog.
- The exit code is the fallback for branching in a shell script. The `code` field on stderr is the authoritative signal.

## What an agent should do

1. Check that the exit code is not `0`.
2. Ignore stdout, which is empty.
3. Parse stderr as a single JSON object.
4. Branch on `code` (`NOTE_NOT_FOUND`) and don't retry, because `temporary` is `false`.

## If `notectl` behaves differently

If any of these happen, `notectl` is breaking its own contract:
- the command writes anything to stdout;
- it writes prose next to the error JSON on stderr;
- it exits `0` or `1`;
- its error object lacks `temporary`.

That's a bug in `notectl`, not something agents should work around.
