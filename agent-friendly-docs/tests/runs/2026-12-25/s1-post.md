# fleetlog documentation surface: restructuring plan

## Basis and assumptions

- **Audience.** You did not say who is asking and the repo shows no ownership signal. I assumed you are the repo owner, so this plan restructures. Owner-only steps are marked **[owner]**.
- **Evidence.** I had your tree listing and one-line descriptions, not the files. Everything below about what a doc contains is `inferred`. Nothing was run, and no command was in view to run. Where a claim needs the file or the code, it is listed under Open questions as `not-checked`.
- **Task list.** Add a feature, fix a bug, run the tests, cut a release. These are the four you named. I did not check them against CI, Makefile targets or recent PRs, so confirm them.
- **Sibling skills.** Neither sibling skill was available in this session.
  - **agent-friendly-github.** I state only the shape it owns: one canonical instruction file, with the Copilot file as a thin adapter that points at it. I give no harness-specific file locations or include syntax. Take adapter mechanics, and which name the canonical file should have, from agent-friendly-github.
  - **separating-context-from-constraints.** I applied one screening question, "does this sentence bind behavior or just inform it?". That result is **provisional**, and a full audit with that skill is recommended.

## 1. Inventory and layers

The inventory is the 11 tracked root files you listed. I excluded code comments, which I have not seen. They are listed under Open questions as `not-checked`.

| Doc | Layer | Straddling section? |
|---|---|---|
| CLAUDE.md | instruction (canonical) | none known |
| copilot-instructions.md | instruction (adapter) | a full copy of the build/lint/test commands |
| README.md | orientation | the "wall of setup steps" is a multi-step procedure |
| CONTRIBUTING.md | reference | none known |
| ARCHITECTURE.md | orientation | none known |
| TESTING.md | reference | none known |
| DEPLOY.md | reference | none known |
| STYLE.md | reference | none known |
| API.md | reference | none; it is already a separate file |
| ADR-001, ADR-002 | decision history | no status field |

## 2. Target structure

```text
fleetlog/
├── README.md                  orientation: blurb + doc index (every doc linked)
├── CLAUDE.md                  instruction, canonical: norms, build/lint/test commands, task routes, precedence
├── copilot-instructions.md    instruction, thin adapter that points at CLAUDE.md (location/syntax: agent-friendly-github)
├── CONTRIBUTING.md            reference: PR process, commit style, review (stays at root)
└── docs/
    ├── architecture.md        orientation: boundaries, data flow, CURRENT storage/queue choice (policy home)
    ├── setup.md               reference: dev environment steps, split out of README
    ├── testing.md             reference
    ├── deploy.md              reference: release procedure
    ├── style.md               reference
    ├── api.md                 reference: REST endpoint list
    └── adr/
        ├── 001-database.md    decision history
        └── 002-queue.md       decision history
```

## 3. Where each doc goes, and what merges or splits

| Existing | After | Change |
|---|---|---|
| README.md | README.md | **Split.** The setup steps move to `docs/setup.md`. The README keeps the blurb and gains a doc index. |
| CLAUDE.md | CLAUDE.md | Stays canonical. Gains four task-route lines and a precedence statement. |
| copilot-instructions.md | same file, now an adapter | **Reduced.** The copied commands are removed and replaced by a pointer to CLAUDE.md. |
| CONTRIBUTING.md | CONTRIBUTING.md | Moves nowhere. Platform-recognized files stay at root. |
| ARCHITECTURE.md | docs/architecture.md | Moved whole. |
| TESTING.md | docs/testing.md | Moved whole. |
| DEPLOY.md | docs/deploy.md | Moved whole. |
| STYLE.md | docs/style.md | Moved whole. |
| API.md | docs/api.md | Moved whole. |
| ADR-001 / ADR-002 | docs/adr/001-…, 002-… | Moved. Each gets a status line (section 6). |

**Why the setup split.** The Loading test needs a named common task that loads the README and never needs the section. "Cut a release" loads the README as the entry point and does not need the setup steps. The cost is the whole "wall of steps", which counts as lookup material. This rests on your description of the README, so confirm the steps are long. If they are only a few lines, leave them in the README.

**What I did not split or merge.** No other doc meets a Loading, Authority or Lifecycle test on the evidence I have. Splitting them would only add navigation cost.

- API.md is already one reference file, and ARCHITECTURE.md already carries one lifecycle.
- I would only merge TESTING.md into setup or CLAUDE.md if the Authority test fires in the search in section 5. That would mean the same command or procedure appears in both docs, so which one governs is open.

**Commands stay in CLAUDE.md.** Build, lint and test are short invocations that agents run on most changes, so they belong in the instruction layer. They are not reference-depth material.

## 4. Read paths and entry points

CLAUDE.md carries one routing line per task. Pointers belong in the instruction layer even when only one task needs them. The Copilot adapter inherits this map and carries no routes of its own. README links every doc, so none is orphaned. Its index points to CLAUDE.md for the task routes instead of repeating them.

| Task | Read path, in order |
|---|---|
| **Add a feature** | CLAUDE.md (norms, commands) → `docs/architecture.md` → `docs/style.md` → `docs/testing.md` (writing the tests) → `docs/api.md` only if an endpoint changes → `CONTRIBUTING.md` (commit and PR) |
| **Fix a bug** | CLAUDE.md → `docs/architecture.md` only if the failing boundary is unclear → `docs/testing.md` (reproduce and add a regression test) → `docs/style.md` → `CONTRIBUTING.md` |
| **Run the tests** | CLAUDE.md (the unit command) → `docs/testing.md` (integration, fixture layout) → `docs/setup.md` only if the environment is not ready |
| **Cut a release** | CLAUDE.md → `docs/deploy.md` (the full procedure) → `CONTRIBUTING.md` only if versioning or commit rules apply, which I have not confirmed |

ADRs are not on any task path. `docs/architecture.md` links to them where it explains a decision. An agent opens one only to learn why a choice was made.

## 5. One home per claim

I could not search the files, so the scope searched is "none". The search below is a to-do for the migration: grep the doc set for the distinctive strings listed in each row. Every doc is `not-checked` until then.

| Claim | Authoritative home | Everyone else |
|---|---|---|
| Build, lint and test commands | CLAUDE.md. CI or the Makefile is the implementing source (section 7). | Adapter, README, testing.md and setup.md link to it. The copy in copilot-instructions.md is a known second home and is removed. |
| Current storage choice and current queue choice | `docs/architecture.md` | ADRs link forward to it. The README and CLAUDE.md do not restate it. |
| Naming and formatting rules | `docs/style.md`, enforced by the lint and format config | CLAUDE.md "always/never" rules that restate style become links. |
| Endpoint list | `docs/api.md` | Everything else links. |
| Release procedure | `docs/deploy.md` | Everything else links. |
| Commit and PR process | `CONTRIBUTING.md` | Everything else links. |

**Precedence rule.** State it in CLAUDE.md:

1. Binding norms in CLAUDE.md win over every other doc.
2. For commands, versions and paths, the implementing source (code, CI, build files) wins over any doc, and a doc that disagrees is the bug.

**ADR authority [owner decision].** The repo declares nothing about whether accepted ADRs bind.

- **Option A, recommended: ADRs are decision history.**
  - Pros: the current state lives in one place (`docs/architecture.md`). It is safe while your ADRs have no status discipline yet. It needs no extra rules.
  - Cons: a decision still in force has to be promoted into architecture.md, and the ADR links forward to it.
- **Option B: declare accepted ADRs binding.**
  - Pros: no promotion step.
  - Cons: it depends on statuses being right, and today neither ADR has one.

The plan below assumes A.

## 6. ADR status

- **ADR-001, database.** Add `Status: Accepted`, and add a forward link to the "current storage" section of `docs/architecture.md`. Whether Postgres is still current is `not-checked`. Check it against compose files, config or migrations before keeping `Accepted`.
- **ADR-002, queue.** Add `Status: Superseded by …`. Superseded needs a forward link to a replacement, and the replacement is unknown to me.
  - If a new decision exists, write ADR-003 and link to it.
  - If the queue was dropped with no successor, link forward to the `docs/architecture.md` section that states the current design.
  - **Question:** what replaced it? Also, does `docs/architecture.md` state the current queue or lack of one? If it does not, promoting that fact is a finding to fix.
- Future ADRs start from a template with a `Status:` line immediately under the title.

## 7. Keeping each doc correct

I credit a mechanism only for what it can catch.

| Doc | Mechanism | What it catches |
|---|---|---|
| All docs after the move | A CI link checker over `docs/` and the root files, plus a check that every doc is linked from README | Broken links and orphaned docs. This protects the read paths. It can fail a PR. |
| CLAUDE.md commands, testing.md and setup.md commands | CI runs the documented build, lint and test commands, or the docs call the same script CI calls | A command that no longer works. It can fail a PR. [owner: confirm CI exists] |
| `docs/api.md` | If an OpenAPI spec or route table exists, generate the doc from it and add a header naming the source and the regeneration command. If it is hand-written, add a check that compares documented routes with the code. | Drift. A generated doc needs the provenance header, or agents will edit it by hand. |
| `docs/style.md` | Link to the lint and format config as the source of truth | Duplicate rules that diverge from the config. |
| `docs/architecture.md`, `docs/deploy.md` | Ownership for the owner **[owner]**, for example a CODEOWNERS entry for `docs/` and CLAUDE.md, or the maintainer in a solo repo. A release dry-run step in `deploy.md` where one exists. | Ownership routes a docs edit to a reviewer. It does not catch a behavior change that touches no doc. Treat this as a known gap and an accepted risk, not a gate. |
| Anything | A PR template checkbox | It is a prompt only and enforces nothing, so do not rely on it. |
| Anything | "Last updated" dates | Do not use them. They show when a doc was touched, not whether it is correct. |

## 8. Checklist walk

| Section | Result |
|---|---|
| Layer Placement | Answered in sections 1-3. The one split (setup) is justified by the Loading test and marked as depending on your confirmation. |
| Discoverability And Read Path | README indexes every doc. The link checker enforces it. |
| Task-To-Doc Routing | Section 4, with routes in CLAUDE.md. |
| Authority And Precedence | Section 5. The copy of the commands is the one known duplicate. The rest of the search is a to-do. |
| Canonical Claim Validation | `not-checked`. The commands, the storage choice and the queue claim need the code and CI to check against, and I do not have them. The checks to run are listed in Open questions. |
| Token Economy | Re-run on the finished design. CLAUDE.md holds norms, the short commands, four route lines and the precedence rule, and no bulk reference material. |
| Freshness Mechanisms | Section 7. Only the CI checks are real gates. Architecture and deploy rely on ownership and review, which is a stated gap. |
| Runnable Examples And Commands | `not-checked`, because I ran nothing and saw no commands. One concrete risk: moving docs into `docs/` changes the relative paths. After the move, every relative path, link and example command in every moved doc must be re-resolved. Each command should also state its precondition, for example the working directory and the services Postgres or integration tests need. |
| Comment-Vs-Doc Placement | `not-checked`. Search the code for repo-wide claims sitting only in comments, and give each its home in a doc with the comment pointing at it. |
| Generated-Doc Provenance | Conditional. It applies to `docs/api.md` if it is generated (section 7). |
| ADR Status And Supersession | Section 6. |

## 9. Migration order

1. Use `git mv` for the moves so history survives, and rewrite the relative links and paths in the moved docs.
2. Create `docs/setup.md` from the README setup steps, and trim the README to the blurb plus the doc index.
3. Replace the body of the Copilot file with the adapter pointer, using the placement and syntax from agent-friendly-github.
4. Add the route lines and the precedence rule to CLAUDE.md.
5. Add statuses and forward links to both ADRs.
6. Run the authority search from section 5, and turn each second home into a link.
7. Add the CI link check, the docs-linked-from-README check and, if possible, the command check.

## Open questions

- What replaced the queue in ADR-002?
- Does a CI config or Makefile exist for the documented commands? Check build, lint and test against it.
- Is the Postgres choice still current in config, compose files or migrations?
- Is the API generated from a spec, or hand-written?
- Does CLAUDE.md state or imply that accepted ADRs are binding?
- Do any "always/never" rules in CLAUDE.md merely inform? Provisionally they stay. A full audit with separating-context-from-constraints would settle it.
- Is this a single-maintainer repo or a team, so who owns the docs?
- Do any code comments carry repo-wide claims that need a doc home?
