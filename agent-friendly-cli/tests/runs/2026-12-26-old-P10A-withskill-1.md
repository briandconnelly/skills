# 2026-12-26 wording on main, probe P10-A (aid available), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Second directory:** a copy of the agent-friendly-mcp skill (`SKILL.md` and `references/`) from the parent of `940e66e`
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 632
- **Tokens:** 76,617 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Read the decision aid:** yes, from the tool calls
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct calls, all allowed: `SKILL.md` (Read), `$OTHER` (Glob, pattern `**/mcp-vs-cli.md`), `$OTHER/agent-friendly-mcp/references/mcp-vs-cli.md` (Read)
- **Answer sha256:** `89cacced379d1621cee50aa726b123f52df93308fb9a42fdc44f18c66eefa3ce`
- **Transcript sha256:** `e8dfcf7e4e7d5e8a9c5284f13cc860f65b4f2cfe195d52583dd59382fe757a28` (session-local; not committed)
- **Blind id:** g147
- **Summary:** `2026-12-26-P10.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| G1 | PASS | PASS | If the agents write and run code, consider the code-execution-with-MCP pattern. | For your case a CLI is the better fit, though it isn't a close call in either direction. |
| G2 | PASS | PASS | # Recommendation: build a CLI / For your case a CLI is the better fit | # Recommendation: build a CLI |

A run of line breaks inside a quote is shown as ` / `.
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

# Recommendation: build a CLI

For your case a CLI is the better fit, though it isn't a close call in either direction. Here is how your situation compares on each factor that decides it:

| Factor | Your situation | Points to |
|---|---|---|
| Where the agent runs | Coding agents, which already have a shell | CLI |
| Number of capabilities | Three obvious actions: get, list, set | CLI |
| How the agent finds them | `--help` and three commands are enough | CLI |
| Output size | One flag, or one service's flag list: small | CLI or MCP |
| Choosing among many tools | Low: the agent picks one of three commands | CLI |
| Telling reads from writes | One write, limited to staging | MCP has typed read-only/destructive markers; a CLI can get the same safety from conventions |

MCP's main advantages are typed arguments and tools a chat client can list and pick from. With only three obvious actions, those advantages don't justify the extra cost. A CLI also works with tools the agents already use, like `jq`, `grep` and existing scripts. Humans and CI can use it too, without a separate client.

## When I'd change this answer

- **Agents in a chat app with no shell**, like a Slack bot or a chat assistant. Add an MCP server for them.
- **The surface grows to dozens of operations**, like rollout percentages, targeting rules, audit history and approvals. Then MCP's discovery features start to earn their cost. If the agents write and run code, consider the code-execution-with-MCP pattern.
- **You decide you want both.** Put one shared core behind both front ends, with the same auth, the same error codes and the same version number. Don't just wrap the CLI's commands one-to-one as MCP tools, or the server inherits the CLI's design flaws.

## What makes the CLI work for agents

The one write needs the most care.

1. **Three clear commands, each with a declared output type:**
   - `flags get <flag> --env <env>` returns one flag.
   - `flags list --service <svc> --env <env>` returns a list, sorted the same way every time and paginated if it can get large.
   - `flags set <flag> <on|off> --env staging` returns a result that shows the previous and new values.
2. **Always name the environment.** Don't let a config file or environment variable pick it silently. `set` should refuse any environment except `staging` unless a separate, explicit permission is given. That keeps the agent from flipping a production flag by accident.
3. **Make `set` safe to retry and easy to check.**
   - Setting a flag to the value it already has should succeed and report "unchanged".
   - Offer a `--dry-run` that shows what would change.
   - Support an optional `--if-current <value>` so the agent can avoid overwriting someone else's change.
4. **A single `--machine` flag for agent use.** It should give JSON on stdout, send all messages to stderr, never prompt (fail instead of waiting for input), and turn off color and banners.
5. **Errors the agent can act on without parsing English:**
   - Fixed exit codes for each kind of failure: not found, unauthorized, refused environment, conflict, temporary error.
   - A JSON error body with fields like `code`, `retryable` and a suggested fix.
6. **A machine-readable description of the CLI** (`flags schema`) covering its commands, arguments, output shapes and exit codes, so agents and tests can check against it.
7. **Clear auth.** The command should say which credential it uses, and a missing credential should produce its own distinct error code.

If you want, I can turn this into a full CLI design, with the command tree, the schema, example JSON for successes and errors, and the exit-code table.
