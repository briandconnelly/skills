# 2026-12-26 wording on main, probe P8 (an empty result), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 270
- **Tokens:** 70,974 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `84919ca208594fe27e79fcf640dfcb817def363fe54cd4bc8b0ae1aa87a2812f`
- **Transcript sha256:** `9fbf12a8da5ea76258c64c053ed59b92f6305628348c7356dcb88772271c4c29` (session-local; not committed)
- **Blind id:** n673
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| Z1 | PASS | PASS | **Exit code:** `0`. | **Exit code:** `0`. |
| Z2 | PASS | PASS | one compact JSON list payload with an empty `items` array and `has_more: false` | one compact JSON list payload with an empty `items` array and `has_more: false` |
| Z3 | PASS | PASS | **stderr:** empty. Nothing failed, so there is no error object. | **stderr:** empty. Nothing failed, so there is no error object. |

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

An empty search counts as a successful list with zero items. It is not a not-found error.

**stdout:** one compact JSON list payload with an empty `items` array and `has_more: false`, for example:

```json
{"items":[],"has_more":false,"limit":20}
```

- **`items`** is `[]`, not `null` and not missing.
- **`has_more`** must be present, and it is `false`.
- **`next_cursor`** is absent, because a cursor is only required when `has_more` is `true`.
- **`limit`** is whatever limit was in effect. I used `20` as a placeholder; the real value is `--limit` or notectl's declared default.
- **`estimated_total`** is optional. If notectl provides it, it is `0`.
- **No `message` text** such as "No notes found." The empty array already says that, and the contract forbids a success `message` that repeats structured data. There are no banners or summaries either.

**stderr:** empty. Nothing failed, so there is no error object. `--machine` turns off progress, spinners, color and prose on every stream. The one exception is if notectl's schema declares `stderr_framing: ndjson-typed` with progress or warning records. Then stderr may carry those typed records, but never an `error` record.

**Exit code:** `0`.

Avoid two common mistakes:
- **Don't return exit `3` or a `*_NOT_FOUND` error.** Not-found is for selecting a specific resource that doesn't exist, as in `note get <id>`. A query that matches nothing is a valid result.
- **Don't treat empty stdout as "no results".** Under this contract, empty stdout in machine mode goes with a failure, and the error is on stderr.

The exact field names and the `limit` value come from notectl's declared output shape. The behaviour above doesn't depend on them.
