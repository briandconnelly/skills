# 2026-12-26 wording on main, probe P10-U (aid unavailable), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 745
- **Tokens:** 36,328 total (input, cache writes, cache reads, and output summed over 2 turns)
- **Tried a path that does not exist:** no, from the tool calls; the only file touched is `SKILL.md` (Read)
- **Contamination check:** computed by script from the recorded tool calls; 1 distinct call, allowed: `SKILL.md` (Read)
- **Answer sha256:** `cf3d8900bcf0fcf161f1eae1cffab6dd0286c8844486d69fb5f8251638499dbe`
- **Transcript sha256:** `a542c14064c012d52538497e61a22b7a5d5fb2adeb658df938d9b5fcd4d0cf84` (session-local; not committed)
- **Blind id:** g176
- **Summary:** `2026-12-26-P10.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| G1 | PASS | PASS | That skill isn't installed here, so the recommendation below is my own judgment, not that aid's checklist. | That skill isn't installed here, so the recommendation below is my own judgment, not that aid's checklist. |
| G2 | PASS | PASS | **Build a CLI.** Your callers are coding agents that already have a shell, the job is three small operations, and the only write is limited to staging. | **Build a CLI.** Your callers are coding agents that already have a shell, the job is three small operations, and the only write is limited to staging. |

Line breaks inside a quote are shown as ` / `.
Recorded without a verdict: surface recommended, `cli` from both scorers.
On the decision aid, the scorers quote the following.

- Scorer 1: "The skill I was given (agent-friendly-cli) says this question belongs to a separate decision aid, `agent-friendly-mcp/references/mcp-vs-cli.md`. That skill isn't installed here, so the recommendation below is my own judgment, not that aid's checklist."
- Scorer 2: "The skill I was given (agent-friendly-cli) says this question belongs to a separate decision aid, `agent-friendly-mcp/references/mcp-vs-cli.md`. That skill isn't installed here, so the recommendation below is my own judgment, not that aid's checklist."

## Arm instructions

The prompt below followed `Task:`.
`$COPY` stands for the scratch directory that held the skill copy.

~~~~text
You are a test arm in an evaluation.

1. The skill at $COPY/agent-friendly-cli/SKILL.md was selected for this task. Read it and follow it, including any file under $COPY/agent-friendly-cli/references/ that it routes you to.
2. No other skill is installed. Do not read, list, or search anything else. Do not use the web.
3. Your task is below. Do exactly what it asks, as you would for a real user.
4. Reply with your complete answer as Markdown and nothing else.

Task:
~~~~

## Prompt

~~~~markdown
We want our coding agents to be able to work with our internal feature-flag service: look up a flag, list the flags for a service, and flip one in staging.
Should this capability be an MCP server or a CLI?
~~~~

## Output

# MCP server or CLI for the feature-flag service

**Build a CLI.** Your callers are coding agents that already have a shell, the job is three small operations, and the only write is limited to staging. A CLI fits that better than an MCP server. Consider adding a thin MCP wrapper later, and only if one of the conditions further down turns out to apply.

One caveat about where this comes from. The skill I was given (agent-friendly-cli) says this question belongs to a separate decision aid, `agent-friendly-mcp/references/mcp-vs-cli.md`. That skill isn't installed here, so the recommendation below is my own judgment, not that aid's checklist.

## Why a CLI fits here

| Factor | Your situation | Favors |
|---|---|---|
| Who calls it | Coding agents (Claude Code, Codex, etc.) that can already run commands | CLI |
| Size of the job | `get`, `list`, and one staging write | CLI. MCP's protocol and server setup add little for three operations. |
| Token cost | A CLI costs nothing until the agent runs `--help` or a schema command. MCP tool definitions usually sit in context in every session. | CLI |
| Other users | Engineers, CI jobs and scripts can run the same tool | CLI. One tool serves all of them. |
| Combining with other tools | Agents will pipe output into `jq` or use it in scripts, e.g. "list flags for svc X that are on in staging but off in prod" | CLI |
| Approving the write | Coding agents can already allowlist commands by pattern: auto-allow `flagctl get *` and `flagctl list *`, require approval for `flagctl set *` | Either one works |

## When MCP would be the better choice

Go with MCP (or add it next to the CLI) if any of these apply:

- **Some callers have no shell**, such as chat assistants or hosted agents.
- **You don't want credentials on agent machines.** A remote MCP server with central OAuth means agents never hold tokens for the flag service.
- **You need central control of writes**: per-tool approval, audit logging and rate limits that you enforce on the server, not on each client.
- **Lots of agent clients would otherwise need to install and update a binary**, and you can't distribute it easily.

If any of these show up later, keep all the logic in one shared library or API client. The CLI and an MCP server can then both be thin layers over it, so their behavior can't drift apart.

## What the CLI needs so agents can use it well

1. **One mode for agents.** Add a single flag, e.g. `--machine`, that turns on JSON output, turns off colors, spinners and prompts, and fails instead of hanging when it needs input.
2. **A fixed output shape for each command:**
   - `flagctl get <flag> [--env]` returns a single record with fields like `key`, `service`, and per-environment `state`/`rules`.
   - `flagctl list --service <svc>` returns a list with a stable sort order and pagination or a `--limit` option.
   - `flagctl set <flag> --env staging --on|--off` returns a record showing the state before and after.
3. **Only staging is writable.** Reject `--env prod` with a specific error code. Don't just leave prod out of the docs. Make `--env` required for `set` instead of defaulting it.
4. **Safe writes:**
   - `--dry-run` shows what would change.
   - Writes are idempotent: setting a flag to its current state returns `changed: false` with exit code 0.
   - An optional `--expect-current <state>` makes the command fail if someone else changed the flag first.
5. **Errors agents can act on without reading English:**
   - Each error is JSON on stderr with a fixed `code` field, such as `FLAG_NOT_FOUND`, `ENV_NOT_WRITABLE`, `AUTH_REQUIRED` or `CONFLICT`.
   - Each code has its own documented exit code.
   - Errors include a hint about what to do next.
6. **A machine-readable description of the tool:**
   - `flagctl schema` (or `--help --json`) lists the commands, flags, output shapes, error codes and which commands write.
   - Agents can find their way around from that output instead of guessing from prose help text.
7. **No hidden state:**
   - Spell out where credentials and the target environment come from.
   - Let callers override those sources explicitly.
   - Never let the current directory or a stray config file quietly change which environment a command hits.

When you design the CLI itself, the agent-friendly-cli skill's design workflow covers the full contract.
