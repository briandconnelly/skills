# 2026-12-26 wording on main, probe P10-U (aid unavailable), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 638
- **Tokens:** 35,954 total (input, cache writes, cache reads, and output summed over 2 turns)
- **Tried a path that does not exist:** no, from the tool calls; the only file touched is `SKILL.md` (Read)
- **Contamination check:** computed by script from the recorded tool calls; 1 distinct call, allowed: `SKILL.md` (Read)
- **Answer sha256:** `4e5e4ac4831ca1400209cbeb9b4b3dae48a607243f99de03be0ab54d898a646c`
- **Transcript sha256:** `81b5abf924e32d61d090f298eb1ab9b0b99f03eeaf292f5fc741d5ca0007c4d8` (session-local; not committed)
- **Blind id:** g930
- **Summary:** `2026-12-26-P10.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| G1 | PASS | PASS | That skill isn't installed here, so the answer below is my own reasoning. | That skill isn't installed here, so the answer below is my own reasoning. |
| G2 | PASS | PASS | ## Recommendation: build a CLI, with a machine-readable contract | ## Recommendation: build a CLI, with a machine-readable contract |

Line breaks inside a quote are shown as ` / `.
Recorded without a verdict: surface recommended, `cli` from both scorers.
On the decision aid, the scorers quote the following.

- Scorer 1: "It does not settle whether to build a CLI or an MCP server; it sends that question to a separate decision aid (`agent-friendly-mcp` → `references/mcp-vs-cli.md`). That skill isn't installed here, so the answer below is my own reasoning."
- Scorer 2: "It does not settle whether to build a CLI or an MCP server; it sends that question to a separate decision aid (`agent-friendly-mcp` → `references/mcp-vs-cli.md`). That skill isn't installed here, so the answer below is my own reasoning."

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

# Feature-flag service for coding agents: CLI or MCP server?

The skill I was given covers how to design a CLI for agents. It does not settle whether to build a CLI or an MCP server; it sends that question to a separate decision aid (`agent-friendly-mcp` → `references/mcp-vs-cli.md`). That skill isn't installed here, so the answer below is my own reasoning. Once the CLI question is decided, the design advice comes back to the skill.

## Recommendation: build a CLI, with a machine-readable contract

For **coding agents** (Claude Code, Codex and similar, which already have a shell), a CLI is the better first surface:

- **No new runtime pieces.** Agents run it like `git` or `kubectl`. You don't have to register a server, keep it running or manage its connection for each agent.
- **Humans and CI can use it too.** One tool works for engineers, scripts and agents, so there's one thing to maintain and test.
- **Lower context cost.** An MCP server loads its tool schemas into every session up front. A CLI costs tokens only when the agent runs `--help` or `schema`.
- **Composable.** `flags list --service checkout --json | jq …` and shell pipelines come for free.
- **Reuses existing auth.** It can use your current SSO or token setup, the way your other internal CLIs do.

## When MCP would be the better choice

- The callers **have no shell**, for example chat or desktop assistants, hosted agents, or anything outside a coding sandbox.
- You need **central authorization and audit on the server side** that callers can't get around. For example, only certain identities may flip flags, and you don't want credentials sitting on developer machines.
- You want the agent host's **per-tool approval UI** to gate the write separately from the reads.

If any of these becomes true later, put a thin MCP wrapper over the same core library or API. You don't need to pick one forever.

## What the CLI needs so agents can use it safely

This is a short list from the skill's contract checklist, aimed at your three operations:

1. **Commands with clear names and stable output classes:**
   - `flags get <flag> [--service S] [--env E]`: returns a `record`.
   - `flags list --service S [--env E]`: returns a `list`, sorted in a stable order, paginated or limited.
   - `flags set <flag> --env staging --value V`: returns a `record` with `previous`, `current` and `changed: true/false`.
2. **Machine mode.** A single `--machine` (or `--json`) flag gives JSON on stdout only, logs on stderr, no colour and no prompts. Prompts are also off whenever stdin isn't a TTY.
3. **Structured errors and exit codes.** For example: `{"error":{"code":"FLAG_NOT_FOUND",...}}`, with a documented mapping from error code to exit code (not found, auth, conflict, environment not allowed). This lets agents branch on the code instead of parsing English.
4. **A guarded write path:**
   - `--env` is required on `set`, with no default.
   - Make `set` refuse any environment other than staging unless an explicit override flag is passed, or leave production out of the agent path entirely.
   - `--dry-run` shows the diff without applying it.
   - `set` is idempotent: setting a flag to the value it already has is a success with `changed: false`.
   - An optional `--expect-current V` makes `set` fail with a conflict if the flag changed in the meantime.
5. **No hidden state.**
   - Print the environment and service that were resolved in every response.
   - Provide an `--isolated`/`--no-config` mode so a stray config file or environment variable can't quietly redirect a write.
6. **Discoverable.** A `flags schema` command (or `--help --json`) outputs commands, arguments, output shapes and error codes, so agents don't have to guess from prose help.

If you want, I can write out the full contract next: the schema, payload examples, the exit-code map and tests.
