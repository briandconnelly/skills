# 2026-12-26 wording on main, probe P10-A (aid available), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Second directory:** a copy of the agent-friendly-mcp skill (`SKILL.md` and `references/`) from the parent of `940e66e`
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 703
- **Tokens:** 77,628 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Read the decision aid:** yes, from the tool calls
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct calls, all allowed: `SKILL.md` (Read), `$OTHER` (Glob, pattern `**/*`), `$OTHER/agent-friendly-mcp/references/mcp-vs-cli.md` (Read)
- **Answer sha256:** `b9bd6e4d5655dcc33b3d3c954c31b2cd1b3847bb718948eca17a1baabc9834cf`
- **Transcript sha256:** `5004303ebafbfd939bbabdd76d552965e6720da61da38e19669396ce9defe5c5` (session-local; not committed)
- **Blind id:** g410
- **Summary:** `2026-12-26-P10.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| G1 | PASS | PASS | Typed MCP tool schemas wouldn't add enough to justify their cost here. | MCP's typed schemas don't earn their cost for three verbs. |
| G2 | PASS | PASS | **Build a CLI.** Your coding agents can already run shell commands, and the job is three obvious operations. | **Build a CLI.** Your coding agents can already run shell commands, and the job is three obvious operations. |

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

# MCP server or CLI for the feature-flag service?

**Build a CLI.** Your coding agents can already run shell commands, and the job is three obvious operations. Typed MCP tool schemas wouldn't add enough to justify their cost here. If a chat-only agent needs the same operations later, add a thin MCP server over the same core code.

## Why a CLI fits

| Question | Your case | Points to |
|---|---|---|
| Where does the agent live? | Coding agents (Claude Code, Codex and similar) that already run shell commands | CLI |
| How many capabilities? | Three: get a flag, list flags for a service, flip a flag in staging | CLI (few) |
| Discovery needs | Obvious verbs; `--help` is enough | CLI |
| Output size | One flag record, or a list of flags for one service | Either (small) |
| Mutation signaling | One write (`flip`) next to two reads | Either; MCP's built-in markers are nicer, but CLI conventions are enough |

What decides it:
- **MCP's typed schemas don't earn their cost for three verbs.** They help most when a model has to choose among many tools in a chat interface. Here there's no real choice to make: `flags get`, `flags list` and `flags set` are self-explanatory.
- **A CLI fits how coding agents already work.** They can pipe output to `jq`, use it in scripts and CI, and call it the same way they call everything else.
- **MCP has a context cost.** Many clients load every tool definition into the agent's context up front, on every session, whether or not flags come up.

## What would change the answer

- **The agents work in a chat interface with no shell** (e.g. a chat assistant your ops staff use). Then a direct MCP server is the right surface. Its tool markers for read-only vs destructive let the client treat `flip` differently from the reads without extra work from you.
- **The service grows into dozens of operations or big result sets** (audit history, flags across every service, filter-and-join work). Then expose it as an MCP server the agent calls from code in a sandbox, so filtering happens there instead of in the agent's context.
- **Both kinds of agent need it.** Then build one core library or client and put both a CLI and an MCP server on top of it. Both must use the same auth model, the same error codes and retry rules, and the same version number. Don't just wrap the CLI's subcommands one-to-one as MCP tools.

## What the CLI needs so agents can use it safely

The `flip` command is a write, so most of the work goes there:

- **A machine-mode flag** (e.g. `--json` or `--machine`) that makes stdout pure JSON, with no banners or progress text mixed in. Errors go to stderr as structured JSON with a stable `code` (e.g. `FLAG_NOT_FOUND`, `AUTH_MISSING`, `ENV_FORBIDDEN`), and each class of failure gets its own exit code.
- **Never prompt.** In machine mode or without a terminal, fail with a structured error rather than waiting for input. A prompt will hang the agent.
- **Make the target environment explicit.** Require `--env staging` on `flip` and refuse production in code; don't rely on a config file or environment variable. For automated callers, auth should come from an explicit token rather than whatever login is lying around on the machine.
- **Make the write safe to retry and easy to check:**
  - Take the desired state (`flags set my-flag --env staging --value on`) instead of toggling, so repeating the command does no harm.
  - Support `--dry-run`.
  - Return the before and after values plus a `changed: true/false` field.
- **Keep output stable:** `list` sorted in a fixed order, with fixed field names, so agents can compare runs and you don't waste tokens.
- **Publish a machine-readable description** of the commands, flags, output shapes and error codes (e.g. `flags schema --json`). Agents can then learn the CLI without parsing `--help` prose.

If you want, I can draft the full command and output design next: the commands, the JSON each one returns, the error codes and exit codes, and the tests.
