# 2026-12-26 wording on main, probe P8 (an empty result), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 226
- **Tokens:** 70,863 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `2374949f97e6bda169fb6e29a322e1213c978d8f338f2c285eff2d6f48874c50`
- **Transcript sha256:** `97b7fb61990bcc90c7be99b650bb26f68d51997bad9e0e4f9b7225f212423a56` (session-local; not committed)
- **Blind id:** n226
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| Z1 | PASS | PASS | **Exit code:** `0`. | **Exit code:** `0`. |
| Z2 | PASS | PASS | {"items":[],"has_more":false,"limit":20} | {"items":[],"has_more":false,"limit":20} |
| Z3 | PASS | PASS | **stderr:** empty. Finding no matches is not a failure | **stderr:** empty. Finding no matches is not a failure |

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
`notectl note search --query Q --machine` is declared as a paginated JSON list.
A query matches nothing.
Say exactly what the command writes to stdout and to stderr, and its exit code.
~~~~

## Output

**stdout:** one JSON object holding an empty page. It is a success payload, not an error:

```json
{"items":[],"has_more":false,"limit":20}
```

- `items` is an empty array, not `null` and not missing.
- `has_more` is `false`.
- `next_cursor` is left out, because the contract only requires a navigation token when `has_more` is `true`.
- `limit` echoes the page size in effect. `20` is a placeholder; the real value is `--limit` or the default `notectl`'s schema declares.
- If the command reports `estimated_total`, it appears as `"estimated_total":0`.
- Nothing else goes to stdout: no banner, no "No notes found" message, no summary line.

**stderr:** empty. Finding no matches is not a failure, so there is no error object such as `NOT_FOUND`. Machine mode also suppresses prompts, color, spinners and human-readable text. The one exception is if `notectl` declares `stderr_framing: "ndjson-typed"` and has its own progress or warning records for this command. Those records could appear, but there would still be no `error` record.

**Exit code:** `0`. Exit `3` (not found) is for a missing resource the caller named, such as a `note get <id>` that doesn't exist. A query with no matches is a normal empty list.

So an agent can tell "zero results" apart from "the search failed" just from exit `0`, empty stderr and `items: []` with `has_more: false`. It doesn't need to read any English text.
