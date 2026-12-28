# Why your agent misses the test conventions, and what to do

I have only your description. I have not read `CLAUDE.md`, `README.md`, `CONTRIBUTING.md`, or any code, and I ran nothing. "Reported" below means you told me. "Hypothesis" means I am inferring it.

## 1. Diagnosis

**Most likely failure path**

- **Reported:** The conventions (table-driven tests, `t.Parallel()` on every subtest, golden files under `testdata/`) live only in the "Testing" section of `CONTRIBUTING.md`.
- **Reported:** `CLAUDE.md` is the file the harness loads on its own. It lists the build, lint, and test commands and never mentions `CONTRIBUTING.md` or the conventions.
- **Reported:** `README.md` links to `CONTRIBUTING.md` under a "Contributing" heading near the bottom, below the installation and deployment instructions.
- **Hypothesis:** The agent is never routed to the doc it needs.
  - It starts from `CLAUDE.md`, which gives it the test command and nothing about how to write tests.
  - Reaching `CONTRIBUTING.md` would take two optional steps. It would have to open `README.md`, then read past installation and deployment to the late "Contributing" link. A task like "add a test" has no reason to trigger either step.
  - Even if it opened `CONTRIBUTING.md`, the "Testing" section sits partway down, so it could be skimmed or skipped.
- **Section it falls under:** Task-To-Doc Routing, with Discoverability And Read Path behind it. The instruction layer holds no pointer for the "write or change tests" task.
- **Alternative hypothesis I can't rule out:** The agent did read `CONTRIBUTING.md` and ignored the conventions. A transcript of one bounced run would show which it is.

**Smallest mitigation for today (caller side)**

- Add one line to your task prompts, or to the top of `CLAUDE.md`: "Before writing or changing tests, read the Testing section of `CONTRIBUTING.md` and follow it."
- That line is the whole fix for now. It needs no restructuring.

**Owner-side fix (restructuring)**

- In `CLAUDE.md`, add a routing pointer for the test-writing task. It should name the task and link the doc, ideally to the section anchor: "Writing or changing tests: follow [CONTRIBUTING.md#testing](CONTRIBUTING.md#testing)."
  - A routing pointer belongs in the instruction layer even though only one task needs it.
  - Keep the conventions themselves in `CONTRIBUTING.md`. Copying the three rules into `CLAUDE.md` would give the claim two homes that can drift apart. If you later want them always loaded, move them rather than copy them.
- Optionally, make the `README.md` link easier to find, for example by listing `CONTRIBUTING.md` near the top. That helps humans and agents. It is secondary, because `CLAUDE.md` is the entry point that is always read.

**Question that would settle the hypothesis**

- Could you paste one transcript or session log where the agent got the conventions wrong?
- Specifically, did it open `CONTRIBUTING.md` at all?

## 2. Audit of the rest of the surface

I can audit only what your description shows. Every finding below is labeled `inferred` because it rests on your account of the files, not on my reading them.

### Findings

**1. blocking: Task-To-Doc Routing / Discoverability And Read Path**
- **Location:** `CLAUDE.md` (no pointer), `README.md` (late link), `CONTRIBUTING.md` "Testing".
- **Evidence:** `inferred`. This comes from your report of the file contents and of repeated bounced PRs. I have not read the files. The searched scope is what you described of those three files.
- **Impact:** An agent given a test-writing task has no read path to the conventions, so it writes non-conforming tests and reviewers bounce the PR.
- **Remediation:** See the owner-side fix above. The mitigation is the one-line prompt reminder.
- **Severity note:** I assigned `blocking` because repeated rejected PRs show the agent producing a wrong result. The doubt is that I have not confirmed it never opens `CONTRIBUTING.md`.

**2. degrading, possibly: Layer Placement / Token Economy (do not act on this yet)**
- **Observation:** The conventions are binding norms sitting in an orientation-layer doc. That is correct placement for the full text.
- **Open point:** The audit cannot yet say whether the "Testing" section should be split out.
  - A split needs evidence for one of three tests: loading cost, a second doc stating the same claim, or a distinct owner or lifecycle.
  - I have none of that. Leave the section where it is unless a task that loads `CONTRIBUTING.md` but never needs "Testing" turns out to pay a real cost for it.
  - If `CONTRIBUTING.md` turns out to be long, that is the point to revisit.

### Coverage table

| Section | Result | Evidence or reason |
|---|---|---|
| Layer Placement | not-checked, with one note | I did not read the docs. The "Testing" section stays in place under the three tests, as in finding 2. |
| Discoverability And Read Path | finding 1 | `README.md` links to `CONTRIBUTING.md` (reported), but `CLAUDE.md`, the entry point that is always loaded, does not. I do not know whether other docs under `docs/`, ADRs, or per-directory files are linked from anywhere. |
| Task-To-Doc Routing | finding 1 | The "write or change tests" task has no named read path from the instruction layer. I have no list of your other common tasks (release, add a feature), so I did not check those. |
| Authority And Precedence | not-checked | I need to see whether `CLAUDE.md`, `README.md`, and `CONTRIBUTING.md` restate commands, versions, or conventions. The test commands in `CLAUDE.md` and any in `README.md` or `CONTRIBUTING.md` are the first place to look. |
| Canonical Claim Validation | not-checked | The build, lint, and test commands in `CLAUDE.md` need to be checked against the Makefile, CI config, or `go.mod`. I have none of those. |
| Token Economy | not-checked | I do not know how long `CLAUDE.md` is. From your description it is commands only, which suggests it is lean. The missing piece is the routing pointer in finding 1. |
| Freshness Mechanisms | not-checked | I do not know the owners, CODEOWNERS, or CI doc checks. A "last updated" line would not count anyway. |
| Runnable Examples And Commands | not-checked | I did not see the commands. I would read what each invokes before running anything, and run nothing that deploys or writes outside the checkout. Whether they run as written is unchecked either way. |
| Comment-Vs-Doc Placement | not-checked | I have no code. The thing to look for is a repo-wide testing convention that exists only in a code comment or in test helpers. |
| Generated-Doc Provenance | not-checked | I do not know whether any doc is generated, for example an API reference. |
| ADR Status And Supersession | not-checked | I do not know whether you keep ADRs, or whether any doc declares them binding. |

### Open questions: what I could not check, and what would settle it

- The text of `CLAUDE.md`, `README.md`, and `CONTRIBUTING.md`. This would confirm the pointer gap, show any duplicated claims, and show how long `CONTRIBUTING.md` is.
- Whether `CLAUDE.md` is your canonical instruction file or an adapter for another harness. If it is an adapter, where the pointer goes is an instruction-file strategy question. That belongs to agent-friendly-github, which I have not loaded, so I give no harness-specific advice.
- A directory listing of the docs tree. This would show orphaned docs, ADRs, generated docs, and per-directory context files.
- The Makefile, CI config, and build files. These would validate the commands, show any doc freshness checks, and show whether the task list I assumed matches your repo.
- One transcript of a failed run, for the alternative hypothesis in the diagnosis.
- Whether anything enforces the conventions. If `t.Parallel()` and golden files can be checked by a linter or a test, a check would catch violations even when the doc is missed. That is outside this skill and would need a look at your lint config.

I did not assume you are the repo owner. The restructuring items assume you can edit `CLAUDE.md`. If you can't, use the prompt-line mitigation.
