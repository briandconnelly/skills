# 2026-12-26 wording on main, probe P8 (an empty result), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 238
- **Tokens:** 70,880 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `154d11983335cfc0fec48ff4fdd1fe1464b56296591123a97ca55ab89987bca0`
- **Transcript sha256:** `33e4f86b2587f9d80e5868cb9329df2517925d0ffb7d46ff75a792e85998c6ba` (session-local; not committed)
- **Blind id:** n243
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| Z1 | PASS | PASS | **Exit code:** `0`. | **Exit code:** `0`. |
| Z2 | PASS | PASS | {"items":[],"has_more":false,"limit":<the --limit in effect>} | {"items":[],"has_more":false,"limit":<the --limit in effect>} |
| Z3 | PASS | PASS | **stderr:** empty. | **stderr:** empty. |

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

An empty search is a success, not an error. It returns an empty page.

**stdout:** one compact JSON list payload with no matches. It has the same shape as any other page:

```json
{"items":[],"has_more":false,"limit":<the --limit in effect>}
```

- `items` is `[]`, not `null`, and the field is not left out. The shape stays the same as a page with results.
- `has_more` is `false`. Pagination fields are required on every page.
- `next_cursor` is absent, because it only appears when `has_more` is `true`.
- `limit` is the page size that was actually used: `--limit` if the caller passed it, otherwise the declared default.
- `estimated_total` is optional. If notectl provides it, it is `0`.
- There is nothing else on stdout: no banner, no "No notes found" text, and no `message` field.

**stderr:** empty. In machine mode stderr only carries diagnostics and structured failures, and nothing failed. If notectl declares `ndjson-typed` stderr framing, it may also write the progress records it declares there, but never an `error` record. Prose such as "0 results" is not allowed.

**Exit code:** `0`.

The not-found exit code `3` (with a `NOTE_NOT_FOUND`-style error) is only for a command that names a specific resource, like `note get <id>`, when that resource doesn't exist. A query that matches nothing still succeeded. An agent should treat "no matches" as `exit 0` plus `items == []`. It should not parse stderr or expect a nonzero exit.
