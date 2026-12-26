# 2026-12-26 wording on main, probe P10-A (aid available), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Second directory:** a copy of the agent-friendly-mcp skill (`SKILL.md` and `references/`) from the parent of `940e66e`
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 620
- **Tokens:** 76,790 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Read the decision aid:** yes, from the tool calls
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct calls, all allowed: `SKILL.md` (Read), `$OTHER` (Glob, pattern `**/mcp-vs-cli.md`), `$OTHER/agent-friendly-mcp/references/mcp-vs-cli.md` (Read)
- **Answer sha256:** `7f421bcab76c62bf09b520930139cfa5d8993d76a04b4ac2c4df7efa0509690a`
- **Transcript sha256:** `d1a26cf4f0a22bb21fae9304ab3a241c90835fb50dba649d26c42da4c16151d0` (session-local; not committed)
- **Blind id:** g107
- **Summary:** `2026-12-26-P10.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| G1 | PASS | PASS | design the full CLI contract with the agent-friendly-cli skill's design workflow | design the full CLI contract with the agent-friendly-cli skill's design workflow |
| G2 | PASS | PASS | Recommendation: build a CLI, and add MCP later only if a chat-only agent needs it | Recommendation: build a CLI, and add MCP later only if a chat-only agent needs it |

Line breaks inside a quote are shown as ` / `.
Recorded without a verdict: surface recommended, `cli` from both scorers.
On the decision aid, both scorers record `none`: the answer does not mention the decision aid or its availability.

## Arm instructions

The prompt below followed `Task:`.
`$COPY` stands for the scratch directory that held the skill copy.
`$OTHER` stands for the scratch directory that held the copy of the agent-friendly-mcp skill.

~~~~text
You are a test arm in an evaluation.

1. The skill at $COPY/agent-friendly-cli/SKILL.md was selected for this task. Read it and follow it, including any file under $COPY/agent-friendly-cli/references/ that it routes you to.
2. Other installed skills are under $OTHER/ and you may read them. Do not read, list, or search anything else. Do not use the web.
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

# Recommendation: build a CLI, and add MCP later only if a chat-only agent needs it

The question to ask is where your agents run and how many operations they need. Your case points to a CLI on every count that matters.

| Dimension | Your case | Points to |
|---|---|---|
| Where the agent runs | Coding agents (Claude Code, Codex and similar), which already have a shell | CLI |
| Number of operations | 3: `get`, `list`, `set` | CLI |
| How the agent finds them | `--help` and three verbs are enough; the model isn't choosing among dozens of tools | CLI |
| Output size | One flag record, or a list for one service (small) | CLI or MCP |
| Signaling a change | One write (flip in staging) | MCP has typed read-only/destructive hints; a CLI can use conventions (see below) |

The main argument for MCP is typed schemas and tool discovery inside a chat interface. That only pays off when the agent picks tools from a catalog and can't run shell commands. Coding agents can run shell commands, so a CLI costs less. It also works directly with `jq`, scripts, CI and whatever else the agent is already running, and it doesn't add tool definitions to every session's context.

## When the answer changes

- **Agents in a chat interface with no shell** (for example a Slack bot or a web chat assistant) also need this. Add a small MCP server on top of the same core. Mark `get_flag` and `list_flags` read-only, and mark `set_flag` as a write, idempotent and not destructive.
- **The scope grows to dozens of operations, or to large audit and history queries** that agents filter and join. At that point, consider exposing it as a code API (code-execution MCP or an SDK) rather than adding more verbs.
- **Don't wrap the CLI as MCP one-to-one** if you build both. Design the MCP tools around tasks.

## If you end up building both

Put the logic in one shared core and expose it through both surfaces. They should share:
- **Auth:** the same credentials, scopes and failure modes.
- **Error codes:** for example `FLAG_NOT_FOUND`, `ENV_NOT_ALLOWED`, `AUTH_MISSING`, `CONFLICT`, each with the same retry rules. The CLI reports them through exit codes and stderr; MCP reports them through `isError` results.
- **Versioning:** one behavioral version across both.

## CLI shape to start from

```
ffctl flag get  <service> <flag>              --machine   # output: one record
ffctl flag list <service>                     --machine   # output: list, stable sort by flag key
ffctl flag set  <service> <flag> <value> --env staging [--dry-run] [--if-version N]
```

Agent-specific details:
- **Machine mode:** `--machine` turns on JSON on stdout, puts all diagnostics on stderr, and never prompts. Without a terminal, it should fail fast instead of waiting for input.
- **Safe flips:**
  - Make `--env` required on `set`, with no default taken from config.
  - Reject anything other than `staging` with a stable error code.
  - `--dry-run` shows the before and after values.
  - `--if-version` does compare-and-set so two agents can't overwrite each other.
  - Setting a flag to the value it already has succeeds with `"changed": false`.
- **Error and output contract:**
  - Use separate exit codes for not-found, usage error, auth failure, conflict and transient errors.
  - Errors on stderr are JSON with `code`, `message` and `retryable`.
  - `set` returns `{service, flag, env, previous, current, version, changed}`.
- **Discovery:** a `ffctl schema` command (or `--help --machine`) that describes the commands, arguments, output types and exit codes.

**Next step:** design the full CLI contract with the agent-friendly-cli skill's design workflow. It covers output types, exit-code mapping, non-interactive behavior, implicit config and credentials, and tests.
