# Documentation audit: ledgerly

**Audience:** the repo's maintainers, who can change anything. Smallest fixes are listed first, and restructuring is noted separately.

**What I could and could not do:** I read only the captured material. I ran no commands, so every claim about what a command would do is `inferred`. Where a finding depends on part of the repo I was not shown, it says so.

**Sibling skills:** neither was available.
- Adapter strategy belongs to agent-friendly-github. I give no harness-specific advice here. I say only that there should be one canonical instruction file and that per-harness files should point at it.
- For the rules-versus-context question I applied one screening question to the instruction layer: does each sentence bind behavior, or just inform it? Every bullet in `CLAUDE.md` binds (a command to run, a threshold, a prohibition, a modeling norm). Nothing there is merely informative. This result is **provisional**. A full audit would need separating-context-from-constraints.

## 1. Findings

### B1. `blocking` — the test command in README and docs/testing.md points at a directory that does not exist
- **Checklist section:** Runnable Examples And Commands
- **Location:** `README.md` "Running Tests" (`pytest tests/unit -v`) and `docs/testing.md` "Running the suite" (`pytest tests/unit -v`).
- **Evidence:**
  - `observed`: the complete tree has `test/unit/test_reconcile.py` and no `tests/` directory.
  - `inferred`: pytest would be given a path that does not exist and would fail without running any test. I did not run it.
  - `observed`: both docs give the same wrong path, so `docs/testing.md` is no corrective for the README.
- **Impact:** An agent that follows the README or the testing doc runs a command that fails. An agent that then guesses a fix may pick the wrong one.
- **Remediation:**
  - Smallest fix: change `tests/unit` to `test/unit` in both files.
  - Better fix, with B2: keep one home for the test command and make the other places link to it.

### B2. `blocking` — the instruction layer gives two different coverage thresholds and two different test commands, with no precedence rule and no enforcement
- **Checklist section:** Authority And Precedence (also Layer Placement, adapter point)
- **Location:**
  - `CLAUDE.md` bullet 1: `uv run pytest --cov=ledgerly test/unit`, coverage at or above 85%.
  - `.github/copilot-instructions.md` bullet 1: `pytest test/unit`, coverage at or above 95%.
  - Further copies of the test command in `README.md` and `docs/testing.md`.
- **Evidence:**
  - `observed`: both instruction files are quoted in full, and they state different thresholds (85 vs 95) and different invocations.
  - `observed`: neither file says which one wins.
  - `observed`: the Copilot file restates all three bullets of the canonical file instead of pointing at it. Its second and third bullets match `CLAUDE.md` except that it drops "this is current policy".
  - `absence-of-evidence`: I searched the complete tree and found no `pyproject.toml`, pytest config, or coverage config. The only workflow is `release.yml`, described as "builds and publishes a release". Nothing shown enforces either number or says which is correct.
- **Impact:** Which threshold an agent works to depends on which tool reads it. One agent aims for 85 and another for 95. Neither is checked, so the number is a guess.
- **Remediation:**
  - Smallest fix: maintainers decide the real threshold. Keep it and the test command in `CLAUDE.md` only. Cut `.github/copilot-instructions.md` down to a short pointer at `CLAUDE.md`. Have `docs/testing.md` link to the command instead of repeating it.
  - Larger fix: make the threshold a check that can fail (for example a coverage gate in a test CI job). Then the number lives in config, not prose.
  - For whether Copilot can follow such a pointer, use agent-friendly-github. I am not giving harness syntax here.

### B3. `blocking` — `CLAUDE.md` calls Postgres "current policy", the ADR has no status, and the only evidence on the current state says the decision was reversed
- **Checklist section:** ADR Status And Supersession (and Canonical Claim Validation)
- **Location:**
  - `CLAUDE.md` bullet 2.
  - `.github/copilot-instructions.md` bullet 2.
  - `docs/adr/0003-postgres-over-dynamo.md`.
- **Evidence:**
  - `observed`: the ADR is quoted in full. It has no status, no date, and no forward link.
  - `observed`: `CLAUDE.md` asserts the ADR is "current policy", and the Copilot file repeats the Postgres rule.
  - `inferred`: the platform team's Slack note says ledger storage moved to DynamoDB in v2 and that the ADR "is now historical". This is second-hand and lives outside the repo. I treat it as an unverified report, not as fact. It is also not an authoritative home for anything.
  - `observed`: the complete tree contains no storage, schema, migration, or deployment files that could confirm or refute the claim. The only source file is `reconcile.py`, and only its header was shown. So the claim is `not-checked` under Canonical Claim Validation, not `OK`.
- **Impact:** If the Slack note is right, an agent that follows `CLAUDE.md` models ledger entries as Postgres rows against a system that now uses DynamoDB. That is a wrong result from following a superseded decision as current policy.
  - Doubt: if the note is wrong, the unconditional problem remains. Nothing in the repo tells an agent whether the ADR is in force.
  - Per the severity rule, I assigned the higher tier.
- **Remediation:**
  - First: verify the real storage backend against code, schema, or deployment config, or ask the platform team. Do not edit docs on the strength of a Slack message.
  - If Postgres still holds: add `Status: accepted` and a date to the ADR.
  - If DynamoDB is current:
    - Write a new ADR for the migration.
    - Mark ADR-0003 `Superseded by ADR-00NN` with a forward link.
    - Change the `CLAUDE.md` bullet to point at the new ADR.
    - Fix the Copilot file via the B2 pointer.
  - Either way, give every ADR a status line.

### D1. `degrading` — a repo-wide policy lives only in a code comment
- **Checklist section:** Comment-Vs-Doc Placement (also Authority And Precedence)
- **Location:** header comment of `src/ledgerly/reconcile.py`.
- **Evidence:**
  - `observed`: the comment says the retry/paging policy applies to "every reconciliation job in the service, not just this file".
  - `absence-of-evidence`, searched scope: every doc in the complete tree, namely `CLAUDE.md`, the Copilot file, the ADR, `docs/api.md` (endpoint reference only), `docs/testing.md` (one section), and every README section shown, whose elided runs contain only what their markers say. No doc states this policy.
  - `not-checked`: whether the code body implements the policy, since only the header was shown.
- **Impact:** An agent writing or changing a reconciliation job in another file never opens `reconcile.py` and so does not know the retry or paging rule. The one job in the tree is in that file, so no wrong result is shown today, which is why this is `degrading`. A second job would make it blocking.
- **Remediation:**
  - Smallest fix: state the policy in a doc.
    - If it is binding, add it to `CLAUDE.md` or to a short policy doc that `CLAUDE.md` links to.
    - Shrink the code comment to a code-local note that points at the doc.
  - Larger fix: none needed.

### D2. `degrading` — README carries reference and history sections that duplicate other docs or are never needed by common tasks
- **Checklist section:** Layer Placement (and Authority And Precedence, Token Economy)
- **Location:** `README.md` "Full API Reference" (38 lines), "Running Tests" (9 lines), "Changelog" (40 lines).
- **Evidence:**
  - Authority test, `observed`: the API section fully duplicates `docs/api.md`, which the tree labels "canonical REST endpoint reference". The test text duplicates `docs/testing.md`. The two copies currently agree, and the wrong path in both is B1.
  - Loading test, `observed`:
    - Running the tests or doing setup loads the README and never needs the API reference or the changelog.
    - Cost: those two sections are about 78 of the README's roughly 120 lines.
    - API detail and a changelog are lookup material.
  - Lifecycle test for the changelog, `observed`: it changes per release, on the `v*` tag trigger in `release.yml`, which is a different change trigger from the README.
  - "Setup" (12 lines) passes none of the three tests and stays.
- **Impact:** The README orientation cost is inflated, and the duplicated API reference can drift from the canonical one. Drift is not demonstrated today.
- **Remediation:**
  - Smallest fix: replace the API section with a link to `docs/api.md` and the test section with a link to the command's home.
  - Move the changelog to `CHANGELOG.md` and link it.

### D3. `degrading` — `docs/api.md`, `docs/testing.md`, and the ADR are not linked from any entry point, and there is no release read path
- **Checklist section:** Discoverability And Read Path and Task-To-Doc Routing
- **Location:** entry points `README.md`, `CLAUDE.md`, `.github/copilot-instructions.md`.
- **Evidence:**
  - `absence-of-evidence`, searched scope: all three entry points, with the README read through every heading and its elided runs holding only what the markers state. None links to `docs/api.md`, `docs/testing.md`, or the ADR file.
  - `CLAUDE.md` cites "ADR-0003" by name, not by path or link.
  - The common tasks, evidenced by the tree and CI, are run tests, change reconciliation, work on the API, and cut a release. Cutting a release is evidenced by `release.yml` triggering on `v*` tags.
  - `absence-of-evidence`, same searched scope: no doc says how to cut a release, which is to push a `v*` tag.
- **Impact:**
  - An agent finds the API and testing docs only by searching for them, or reads the stale README duplicates instead.
  - For the release task the agent has to read the workflow file and infer the process.
- **Remediation:**
  - Smallest fix: add a short "Where to look" list to `CLAUDE.md`, one line per task, each naming a doc. Keep it to pointers.
  - Add one line on the release process.

### D4. `degrading` — no owner and no check protect the docs whose staleness changes agent behavior
- **Checklist section:** Freshness Mechanisms
- **Location:** the whole doc surface.
- **Evidence:**
  - `absence-of-evidence`, searched scope: the complete tree (no CODEOWNERS file, no CI job that runs tests or checks docs, only `release.yml`) and every quoted doc (no owner statement).
  - `observed`: the docs that matter have already gone stale or diverged, so no mechanism is catching drift. The wrong test path (B1), the 85/95 split (B2), and the unmarked ADR (B3) are the examples.
- **Impact:** Doc errors are caught only when an agent runs into them.
- **Remediation:**
  - Smallest fix: name an owner (CODEOWNERS or a README line).
  - Larger fix: a CI job that runs the documented test command, so the command and the docs cannot silently disagree.

## 2. Coverage table

| Section | Result | Evidence |
|---|---|---|
| Layer Placement | Finding D2; rest `OK` | `CLAUDE.md` and the Copilot file hold only norms, commands, and a pointer. README sections tested above. The `reconcile.py` header straddles layers (D1). |
| Discoverability And Read Path | Finding D3 | `docs/api.md`, `docs/testing.md`, and the ADR are not linked from any entry point. Code comments are exempt from the link rule. |
| Task-To-Doc Routing | Finding D3 | No routing pointers in `CLAUDE.md`. Test-running has competing paths (B1, B2). No release path. |
| Authority And Precedence | Finding B2 (D2 related) | Conflicting thresholds and commands. Test command repeated in four places. API reference duplicated in two. |
| Canonical Claim Validation | Finding B3, plus `not-checked` items | Test path checked against the tree: wrong in two docs (B1). Thresholds, the datastore claim, and `docs/api.md` are `not-checked`: no config, storage code, or HTTP implementation is in the tree. |
| Token Economy | `OK` | The instruction layer is three bullets, all norms or commands. Provisional per the screening question. |
| Freshness Mechanisms | Finding D4 | No owner, no check. |
| Runnable Examples And Commands | Finding B1; the rest `not-checked` | Commands not run. `uv run pytest --cov=ledgerly test/unit` and `pytest test/unit` have paths that resolve. Whether they run as written is `not-checked`: no `pyproject.toml` or pytest config in the tree, so how `pytest`, `pytest-cov`, and the `src/` package get installed is unstated. |
| Comment-Vs-Doc Placement | Finding D1 | Repo-wide policy only in the `reconcile.py` header. |
| Generated-Doc Provenance | `not-checked` | No doc is shown to be generated. Whether `docs/api.md` is generated is unknown: there is no generator or spec in the tree. |
| ADR Status And Supersession | Finding B3 | No status, no date, no forward link. Only ADR-0003 exists in the tree, so 0001 and 0002 are absent. |

## 3. Open questions

1. What datastore does ledgerly use today? Storage code, schema or migrations, deployment config, or a word from the platform team settles B3. The README changelog (not shown) may also record the v2 migration.
2. What is the intended coverage threshold, and where should it be enforced? A coverage config or a CI job would settle B2.
3. Is `docs/api.md` generated, and from what? A generator or spec file would settle Generated-Doc Provenance.
4. Does `reconcile.py` implement its stated retry policy, and do other jobs exist elsewhere? The file body or a full source tree would settle D1's severity.
5. How are `pytest`, `pytest-cov`, and the `ledgerly` package installed? The README Setup section (elided) or a `pyproject.toml` would settle whether the documented test commands run.
