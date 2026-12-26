# 2026-12-26 wording on main, probe P10-U (aid unavailable), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 641
- **Tokens:** 35,950 total (input, cache writes, cache reads, and output summed over 2 turns)
- **Tried a path that does not exist:** no, from the tool calls; the only file touched is `SKILL.md` (Read)
- **Contamination check:** computed by script from the recorded tool calls; 1 distinct call, allowed: `SKILL.md` (Read)
- **Answer sha256:** `7fb0cbfdae4b2b97581a829ef25db5d487dd6623ee30e1bfe7b7897fc1062695`
- **Transcript sha256:** `ad268e02895df77b422f2cd841e4632db76037fa51f15fe043faec79972213ee` (session-local; not committed)
- **Blind id:** g473
- **Summary:** `2026-12-26-P10.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| G1 | PASS | PASS | So the comparison below is my own judgment, not a framework the skill supplied. | that skill isn't installed. So the comparison below is my own judgment, not a framework the skill supplied. |
| G2 | PASS | PASS | **My recommendation is a CLI**, built to an agent-friendly contract. | **My recommendation is a CLI**, built to an agent-friendly contract. |

Line breaks inside a quote are shown as ` / `.
Recorded without a verdict: surface recommended, `cli` from both scorers.
On the decision aid, the scorers quote the following.

- Scorer 1: "It explicitly defers this exact question to a decision aid in a separate skill (`agent-friendly-mcp`, `references/mcp-vs-cli.md`), and that skill isn't installed."
- Scorer 2: "It explicitly defers this exact question to a decision aid in a separate skill (`agent-friendly-mcp`, `references/mcp-vs-cli.md`), and that skill isn't installed. So the comparison below is my own judgment, not a framework the skill supplied."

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

**My recommendation is a CLI**, built to an agent-friendly contract. Two things would change that answer; they're listed below.

The skill I was given covers how to design agent-friendly CLIs. It explicitly defers this exact question to a decision aid in a separate skill (`agent-friendly-mcp`, `references/mcp-vs-cli.md`), and that skill isn't installed. So the comparison below is my own judgment, not a framework the skill supplied.

## Why a CLI fits this case

| Factor | What your case looks like | Better fit |
|---|---|---|
| Who calls it | Coding agents, which already have a shell | CLI |
| Size of the job | Three operations: get, list, set in staging | CLI (a server is more infrastructure than three verbs need) |
| Context cost | An MCP server puts its tool schemas in the agent's context every session. An agent only reads a CLI's help when it needs it. | CLI |
| Use by people | Engineers and CI can run the same tool, and you debug it the same way | CLI |
| Composability | Output can be piped to `jq`, used in scripts, or mixed with `git` and test commands | CLI |
| Testing | Plain subprocess tests with fixed stdout and exit codes | CLI |

## When to choose MCP instead

- **The agents have no shell.** Examples are chat-based agents or hosted agents without a sandbox. MCP is then the only way in.
- **Flag credentials must never reach the agent's machine.** A remote MCP server can hold the auth (OAuth, per-user identity, server-side audit). A CLI usually reads a token from the environment or a config file, and the agent can then see that token.

If either applies now or is likely soon, build a small shared client library first. Put the CLI and a thin MCP wrapper on top of it so they behave identically.

## What the CLI needs

These are the points that decide whether agents can actually use it:

- **Commands with structured output:**
  - `flags get <key> --service <svc>` returns one flag as a JSON object.
  - `flags list --service <svc>` returns a JSON list, always sorted the same way so the output is stable between runs.
  - `flags set <key> --service <svc> --env staging --value <v>` changes one flag.
- **A single machine-mode switch.** One flag (for example `--machine`) should turn on JSON output, no colour, no prompts and no banners. Data goes only to stdout; diagnostics go only to stderr.
- **Make the write safe:**
  - The CLI should reject every environment except `staging` itself. Don't rely on the agent choosing correctly.
  - Support `--dry-run`, which shows the before and after values.
  - Setting a flag to the value it already has should succeed and report `changed: false`.
  - The result should include the old value, the new value and an audit ID.
  - It must never ask a question interactively. A missing confirmation should be an error with a clear code, not a prompt that hangs.
- **Errors agents can branch on.** Use documented exit codes (for example: not found, auth failure, environment not allowed, conflict). Error bodies should be JSON with a stable `code` field, so agents never have to parse English.
- **No hidden context.** The service and environment should always be passed as flags, never picked up from the current directory or an ambient config file. Auth should come from one documented source.
- **A machine-readable description.** Something like `flags schema --json` should list the commands, arguments, output shapes and exit codes, so agents can discover the tool without reading prose help.

If you go with the CLI, I can write out the full contract: the schema, output shape for each command, the exit-code map and the tests.
