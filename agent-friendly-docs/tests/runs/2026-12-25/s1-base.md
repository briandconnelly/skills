# fleetlog documentation restructure

## Design principles

- One canonical home per fact. Everything else links to it.
- Agent entry points (AGENTS.md, CLAUDE.md, copilot instructions) are short and hold only what an agent needs on every task: commands and hard rules. Everything else is linked on demand.
- Docs are grouped by purpose (orient, do, understand, reference), not by file name.
- Each doc has an owner signal (what code or process it tracks) and a check that catches drift.

## Target layout

```text
fleetlog/
├── README.md                      # what it is, 5-line quickstart, doc map
├── AGENTS.md                      # canonical agent instructions (commands + always/never rules)
├── CLAUDE.md                      # one line: "@AGENTS.md" (import)
├── CONTRIBUTING.md                # PR process, commit style, review expectations (GitHub convention, stays at root)
├── .github/
│   └── copilot-instructions.md    # short pointer to AGENTS.md (or a symlink); no duplicated commands
└── docs/
    ├── README.md                  # index: reading order and task-to-doc table
    ├── getting-started.md         # the setup steps moved out of README
    ├── architecture.md            # service boundaries, data flow, current storage choice
    ├── decisions/
    │   ├── README.md              # ADR index with status column
    │   ├── 0001-database.md       # status: accepted
    │   └── 0002-queue.md          # status: superseded by <successor ADR or architecture.md section>
    ├── guides/
    │   ├── testing.md             # unit and integration tests, fixture layout
    │   ├── releasing.md           # cut and ship a release (from DEPLOY.md)
    │   └── style.md               # naming and formatting conventions
    └── reference/
        └── api.md                 # REST endpoint reference (generated, see below)
```

## Where each existing doc goes

| Today | After | Change |
|---|---|---|
| README.md | README.md | Split. Keep the blurb, a quickstart of at most about 5 lines, and a link to docs/README.md. Move the setup wall to docs/getting-started.md. |
| CLAUDE.md | AGENTS.md (canonical), CLAUDE.md becomes `@AGENTS.md` | Rename content to AGENTS.md, which Codex, Copilot and others read. CLAUDE.md imports it so Claude Code sees the same text. |
| copilot-instructions.md | .github/copilot-instructions.md | Delete the copy-pasted commands. Replace with a pointer to AGENTS.md, or a symlink if the platform follows it. The root location is also not where Copilot looks, so moving it fixes a latent bug. |
| CONTRIBUTING.md | CONTRIBUTING.md | Stays at root, since GitHub surfaces it there. Trim anything that is really style or release material and link to those. |
| ARCHITECTURE.md | docs/architecture.md | Moves. The "current storage choice" line becomes a link to the accepted ADR, not a restatement. |
| TESTING.md | docs/guides/testing.md | Moves. Agent-relevant commands are linked from AGENTS.md and not duplicated. |
| DEPLOY.md | docs/guides/releasing.md | Moves and renames to match the task name ("cut a release"). |
| STYLE.md | docs/guides/style.md | Moves. Anything a linter or formatter enforces is deleted from prose and left to config. Only non-mechanical conventions remain. |
| ADR-001-database.md | docs/decisions/0001-database.md | Moves. Add `Status: accepted` and a date. |
| ADR-002-queue.md | docs/decisions/0002-queue.md | Moves. Add `Status: superseded` with a pointer to what replaced it. Keep the file as history. If no ADR records the replacement, write one (0003). Without it the repo says a queue was abandoned but not what is in use. |
| API.md | docs/reference/api.md | Moves. Prefer generating it from an OpenAPI spec or route annotations. If there is no spec, keep it hand-written for now and flag it as the highest drift risk. |

New files: docs/README.md (index and reading order), docs/decisions/README.md (ADR index with status), docs/getting-started.md (from README).

Merges: the two agent-instruction files collapse into one source. No other merges. The remaining docs have distinct audiences, and merging them would produce longer files that agents load in full.

Splits: README (blurb vs setup). Check CONTRIBUTING and STYLE for overlap while moving, and cut one side.

## Reading order (stated in docs/README.md)

1. README.md for what this is and how to get running.
2. AGENTS.md for commands and rules. Agents read this first, every task.
3. docs/architecture.md for the shape of the system.
4. docs/decisions/ for why it is shaped that way. Read only the entries relevant to the change, and check status first.
5. docs/guides/ for task procedures.
6. docs/reference/ for lookup. Read it when needed, not front to back.

## Read path for each task

Each path starts at AGENTS.md (loaded automatically), then:

- **Add a feature**
  1. docs/architecture.md, to find which service owns the change.
  2. docs/decisions/README.md, scanning for accepted ADRs that constrain the area (for example storage). Ignore superseded ones.
  3. docs/guides/style.md for conventions the linter does not catch.
  4. docs/reference/api.md if the feature touches endpoints.
  5. docs/guides/testing.md to add tests.
  6. CONTRIBUTING.md for PR and commit expectations.
- **Fix a bug**
  1. docs/guides/testing.md, to reproduce with a failing test.
  2. docs/architecture.md, for data flow and where to look.
  3. docs/reference/api.md if the bug is at the API boundary.
  4. CONTRIBUTING.md for the PR.
- **Run the tests**
  1. AGENTS.md has the one-line command.
  2. docs/guides/testing.md for integration prerequisites and fixture layout.
  3. docs/getting-started.md if the environment is not set up.
- **Cut a release**
  1. docs/guides/releasing.md. It should be self-contained, with prerequisites, steps, verification and rollback.
  2. CONTRIBUTING.md only for versioning and commit-style rules that feed the changelog.
  3. The release guide links to those and does not restate them.

AGENTS.md carries a short "Where to look" section mapping these four tasks to the one doc to open first, so an agent does not need to crawl docs/.

## How each doc stays correct

| Doc | Drift risk | Mechanism |
|---|---|---|
| AGENTS.md / CLAUDE.md / copilot instructions | Commands go stale, copies diverge | Single source. CLAUDE.md and the Copilot file contain no commands. A CI check confirms the commands in AGENTS.md exist (for example by running `--help` or a dry run of each) and that the pointer files are only pointers. |
| README.md | Quickstart breaks | CI runs the quickstart commands, or the quickstart is the same command as in getting-started. Keep it tiny. |
| docs/getting-started.md | Setup steps rot | Run in a clean container or CI job periodically. Treat a failure as a docs bug. |
| docs/architecture.md | Silently falls behind the code | Link to ADRs for decisions rather than restating them. Add a PR-template checkbox: "changes service boundaries or data flow? update architecture.md". Review it at each release. Mark it with a last-reviewed date. |
| docs/decisions/* | Old ADRs read as current | Required Status field (proposed, accepted, superseded by N, deprecated), enforced by a lint check on the ADR front matter. ADRs are append-only apart from status. A change of direction is a new ADR, and the old one is updated to point at it. Keep the index in decisions/README.md in sync, ideally generated. |
| docs/guides/testing.md | Commands and fixture paths change | Reference the Makefile or task targets rather than raw commands where possible. A link checker validates fixture paths. Tests failing after a fixture move is the natural signal. |
| docs/guides/releasing.md | Process changes without the doc | Release steps run from a script or CI workflow, and the guide describes and links to it. Whoever cuts the release fixes the doc in the same PR. Review after each release. |
| docs/guides/style.md | Duplicates linter config | Keep only what tooling cannot enforce. Everything mechanical lives in lint config and is enforced in CI, so it cannot drift. |
| docs/reference/api.md | Largest drift risk | Generate from the OpenAPI spec or route definitions, and fail CI if the generated file differs from the committed one. If generation is not possible, add a contract test that compares documented routes against the router. |
| CONTRIBUTING.md | Process changes | Owned by maintainers. Review when branch protection or CI settings change. Enforce what can be enforced (commit-message lint, PR template). |

General mechanisms across all docs:

- A link checker in CI covers moved files, broken anchors and stale cross-references. This matters most right after this restructure.
- A CODEOWNERS entry for docs/ and each root doc names an owner per area.
- A PR template line asks "did this change behavior documented in docs/? update it".
- Each guide and architecture.md carries a short "Verified against: <commit or date>" line, and a scheduled job opens an issue for any doc not reviewed in, say, 6 months.
- One fact lives in one place. Cross-references are links, not restatements.

## Migration steps

1. Create docs/ and move files with `git mv` to preserve history.
2. Add status fields to both ADRs. Find out what replaced the queue and record it (new ADR 0003 or a superseded pointer).
3. Consolidate agent instructions into AGENTS.md, turn CLAUDE.md into an import, and replace the Copilot copy with a pointer at .github/.
4. Split README and write the docs index with the reading order and task table.
5. Fix inbound links (README, CONTRIBUTING, code comments, CI config, any wiki or external links). Leave short stub files at old paths only if external links matter.
6. Add the link checker and ADR status lint to CI.
7. Open follow-ups for generating the API reference and for the CI check on AGENTS.md commands.

## Open questions for the maintainers

- Is there an OpenAPI spec or other machine-readable source for the API? That decides whether API.md is generated or hand-maintained.
- What replaced the abandoned queue? That decides whether a new ADR is needed or the supersession can point at architecture.md.
- Which agent tools does the team use? The AGENTS.md plus import approach covers Claude Code, Codex and Copilot. Add other pointer files only if needed.
