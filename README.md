# Skills

Opinionated skills for designing systems that AI agents will invoke directly.

Each skill ships as a `SKILL.md` plus reference files.
Agent harnesses load a skill when its description matches the task at hand.

## Available skills

| Skill | What it covers |
| --- | --- |
| [agent-bot-identity](agent-bot-identity/) | Give a local coding agent a distinct GitHub App bot identity — commits and PRs attribute to the bot while personal git operations stay untouched. |
| [agent-friendly-cli](agent-friendly-cli/) | Best practices for designing CLIs that AI agents invoke directly. |
| [agent-friendly-docs](agent-friendly-docs/) | Design and audit the repo documentation surface AI agents read — layering, read paths, one authoritative home per fact, token economy, freshness, runnable examples. |
| [agent-friendly-github](agent-friendly-github/) | Configure GitHub repos so AI agents can track issues and manage PRs while humans keep confidence through enforced guardrails and auditability. |
| [bundle-uv-mcp-server](bundle-uv-mcp-server/) | Package an existing uv + Python MCP server as an MCPB bundle (.mcpb) using the uv runtime. |
| [consult-agy](consult-agy/) | Consult Google Antigravity (`agy`) for an opinion or a review of git changes, from an inspected, disposable copy of the project, with each run logged and rated. |
| [gh-event-listen](gh-event-listen/) | Wait for pull request activity — CI, reviews, comments, merges, pushes — with `gh event listen` instead of polling, with bounded fallbacks where the preview is unavailable. |
| [separating-context-from-constraints](separating-context-from-constraints/) | Audit skills, prompts, and agent instruction documents for separation of binding rules from context, with findings and semantic-preserving rewrites. |
| [vega-lite](vega-lite/) | Author, repair, and review correct, idiomatic static Vega-Lite v6 JSON specs, gated by a parse-schema-compile-render-inspect loop run through bundled vl-convert. |

Exploratory data analysis and hypothesis-driven analysis have moved to [briandconnelly/data-reasoning](https://github.com/briandconnelly/data-reasoning), where they ship as a Claude Code plugin.
[review-pr](https://github.com/briandconnelly/skill-review-pr) has moved to its own repository.
[agent-friendly-mcp](https://github.com/briandconnelly/skill-agent-friendly-mcp) has moved to its own repository.

## Installation

Pick whichever tool fits your agent and host — both read this repo's structure directly.

### `gh skill` (GitHub CLI v2.90+)

```bash
# install every skill in this repo for Claude Code at user scope
gh skill install briandconnelly/skills --agent claude-code --scope user

# interactive picker (choose a single skill, agent, and scope)
gh skill install briandconnelly/skills
```

See `gh skill install --help` for the full flag set.
`--agent` covers Claude Code, Cursor, Copilot, Codex, Gemini CLI, and others; `--scope` covers user vs project.

### `npx skills` (Vercel Labs)

```bash
# list available skills in this repo
npx skills add briandconnelly/skills --list

# install a specific skill
npx skills add briandconnelly/skills --skill agent-friendly-cli

# target multiple agents at once
npx skills add briandconnelly/skills --skill agent-friendly-cli -a claude-code -a opencode
```
