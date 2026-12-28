# Diagnosis and plan

## What is going on

The agent's entry point is `CLAUDE.md`, and it contains no pointer to the conventions. Claude Code loads `CLAUDE.md` into every session automatically. It does not load `CONTRIBUTING.md` or `README.md` unless something sends it there or it decides to look. The conventions are in `CONTRIBUTING.md`, in a "Testing" section partway down. `CLAUDE.md` covers the test *commands* but not the test *conventions*. `README.md` links to `CONTRIBUTING.md` only from a "Contributing" heading near the bottom, below installation and deployment.

So three things fail together:

1. **No route.** The always-loaded file does not mention `CONTRIBUTING.md`. An agent that already believes it knows how to write Go tests, because it has the test command, has no reason to go looking.
2. **Wrong trigger.** `CLAUDE.md` mentions tests, so the agent feels covered. It runs `go test` and writes a plain test. Nothing tells it that table-driven tests, `t.Parallel()` and golden files are required.
3. **Weak fallback.** If the agent does start from `README.md`, the link to `CONTRIBUTING.md` sits under installation and deployment. A task-driven agent reads the sections relevant to its task, and "Contributing" at the bottom looks like a guide for outside contributors. The "Testing" section partway down a long file is easy to skip.

Reviewers bounce the same PRs because the agent is following the documentation it was given, and that documentation leaves the conventions out. This is a documentation routing problem, not an agent capability problem. I have not seen your files, so this diagnosis comes from your description. It fits the facts but is unverified until someone tests it (see below).

## What to do, in priority order

**1. Put the conventions in `CLAUDE.md`, next to the test commands.** Ideally state them there in full. They are three short rules:

```markdown
## Testing conventions
- Table-driven tests: one `tests := []struct{...}` table, iterated with `t.Run`.
- Call `t.Parallel()` in every subtest (and in the parent test).
- Golden files live under `testdata/`; update them with <your update command>.
- Full detail: CONTRIBUTING.md, "Testing" section.
```

Inlining beats a bare link. The agent reads `CLAUDE.md` every session, and these rules are short enough that following a link adds a hop that can fail. If you would rather not duplicate, make `CLAUDE.md` hold the rules and have `CONTRIBUTING.md` link back, so there is one source of truth. If you keep the text only in `CONTRIBUTING.md`, at minimum add a line to `CLAUDE.md` such as "Before writing or changing tests, read the Testing section of CONTRIBUTING.md."

**2. Tie the instruction to the task.** Phrase it as "when you write or change tests, do X" rather than a general "see CONTRIBUTING.md". Task-triggered pointers get followed more often than generic ones.

**3. Make the convention checkable.** Doc fixes help, but a lint or CI check is the reliable backstop. Possible options:
- `paralleltest` and `tparallel` linters in golangci-lint (they cover the `t.Parallel()` rule).
- A `make test` target or CI step that fails when golden files are out of date.
- A PR template checkbox for the testing conventions.

Reviewers should not be the enforcement mechanism for something a linter can catch. This also protects you when the agent ignores the docs.

**4. Fix the README route for humans and agents.** Move the "Contributing" pointer higher, or add a short "Development" line near the top: "Building, testing and contributing: see CONTRIBUTING.md." Keep the bottom link if you like.

**5. Restructure `CONTRIBUTING.md` lightly.** Give the testing section a stable, specific heading ("Testing conventions"), keep it short, and put a rule list first and the rationale after. Put it earlier in the file if you can. Do not move detail into `CLAUDE.md` beyond the rules themselves, since a long `CLAUDE.md` is also less reliably followed.

**6. Verify the fix.** Ask the agent, in a fresh session, to add a test for some small function, and check whether the result is table-driven, parallel and uses golden files where appropriate. Run it before and after the change, and more than once, since a single run proves little. Use a prompt that does not mention the conventions, because that is what a real task looks like.

## Audit of the rest of the documentation surface (from your description only)

What I can say from what you wrote:

- **`CLAUDE.md` is incomplete in a specific way.** It has commands but no conventions, no map of where other docs live, and no pointers. Besides testing, check whether it should also cover code style, error handling, logging, commit and PR conventions, and anything else in `CONTRIBUTING.md` that reviewers enforce. The same gap probably exists for those. The best evidence is your recent PR review comments: list the most common bounce reasons and confirm each one is stated where the agent will see it.
- **`README.md` ordering favors installation and deployment over contribution.** That is reasonable for users, but it means contributor and agent routes are buried. It also suggests `README.md` is serving users and contributors at once.
- **Possible duplication or drift.** If the same commands appear in `README.md`, `CONTRIBUTING.md` and `CLAUDE.md`, they can diverge. Pick one home for each fact and link to it.
- **Section placement.** Anything "partway down" a long file is a risk for both humans and agents. Check whether other required rules in `CONTRIBUTING.md` are similarly buried.

## What I could not check

I only had your description, so none of this was verified against the repository:

- The actual text of `CLAUDE.md`, `README.md` and `CONTRIBUTING.md`: length, wording, whether the Testing section is clear, whether it contradicts anything else.
- Whether the test commands in `CLAUDE.md` are correct and current, and whether the commands in `README.md` match.
- Whether links resolve, including the `README.md` to `CONTRIBUTING.md` link and any anchors.
- Whether other agent-facing files exist: `AGENTS.md`, `.claude/` settings or rules, `.cursor` rules, nested `CLAUDE.md` files in subdirectories, or imports (`@CONTRIBUTING.md`) that I cannot see.
- Whether the conventions are enforced anywhere: golangci-lint config, CI workflows, Makefile, PR template, pre-commit hooks.
- Whether `testdata/` and the golden-file update workflow are documented, and whether the update command exists.
- Whether the agent was actually run with these files, and which PRs were bounced for what. My causal story is a hypothesis consistent with your description. The agent might have read `CONTRIBUTING.md` and still missed the rules, in which case the fix would be about clarity and enforcement rather than routing.
- API or reference docs, changelogs, architecture docs, ADRs, inline code comments and docstrings, `docs/` content, issue templates, security policy and licensing files. You did not mention them, so I cannot say whether they exist or are in good shape.
- Freshness: whether anything described is stale.

If you share the three files and a few examples of bounced PRs, I can check the diagnosis and tighten the fix.
