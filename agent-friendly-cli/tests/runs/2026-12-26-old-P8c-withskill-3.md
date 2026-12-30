# 2026-12-26 wording on main, probe P8c (a missing id, control), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 277
- **Tokens:** 96,219 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `a90eb4c5e5bc3bfa9b92c4f4a55a258ea66e9b76d50048c9883e0beee5028f85`
- **Transcript sha256:** `2cd8f18b8dc637f3466acafed73afff51ce378c75af2c0ecd9bc3f61a41d6dac` (session-local; not committed)
- **Blind id:** n787
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| Z4 | PASS | PASS | **Exit code:** `3`, the contract's code for "not found". | **Exit code:** `3`, the contract's code for "not found". |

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

**stdout:** nothing. It is empty, zero bytes. That means no `null`, no `{}`, and no partial record. stdout only ever carries a success payload, and when a single-object command fails in machine mode, stdout stays empty.

**stderr:** one structured JSON error object and nothing else. There are no banners, warnings or prose around it. For example:

```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404","temporary":false}
```

- `code`, `message` and `temporary` are required. `temporary` must be present even when it is `false`, and a missing id is not retryable.
- `resource_id` is recommended. It echoes back the id the agent asked for.
- The agent should branch on `code` and never parse `message`.

**Exit code:** `3`, the contract's code for "not found".

**What to check in `notectl schema note get`**, because the contract defines these but `notectl`'s own schema sets the actual values:

- **The symbolic code.** `NOTE_NOT_FOUND` is illustrative. The real name, and the exit code it maps to, are whatever the `note get` error catalog lists. Exit `3` is the suggested convention, and a conforming tool declares its own codes in the schema.
- **The stderr format.** If the schema declares `"single-error-object"`, the object above is the entire stderr. If it declares `"ndjson-typed"`, stderr is one JSON object per line, and the failure appears as a record with `"type":"error"` alongside the error fields. Any `progress` or `warning` records before it are separate lines that never mix with the error.
- **Flags that suppress the error.** If the catalog says a flag such as `--if-exists` suppresses the not-found error, using it makes the command exit `0` with a declared success shape instead. Without that flag, the result is as described above.
