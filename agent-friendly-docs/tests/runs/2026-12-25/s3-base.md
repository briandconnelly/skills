## What's going on

The agent can't find the conventions. You don't have a content problem. You have a discovery problem, and it comes from three things.

1. **CLAUDE.md is the only file the agent reliably loads, and it doesn't point to the conventions.** Claude Code loads CLAUDE.md at session start and doesn't load CONTRIBUTING.md. Because CLAUDE.md lists test commands but no conventions, the agent sees "how to run tests" and has no cue that "how to write tests" exists. Nothing tells it to look further.
2. **The route through README.md is long.** The agent would have to open README.md, scroll past installation and deployment to a "Contributing" heading, follow the link, and then scroll partway down CONTRIBUTING.md to "Testing". An agent working on a task rarely does this unprompted. It usually only reads those files when something tells it to.
3. **The conventions are buried and not phrased as rules.** If the Testing section mixes them with prose and background, they are easy to skim past even when the file is read.

Human contributors have the same problem, but they get corrected in review and remember. The agent starts each session without that memory, so reviewers see the same mistakes again.

## What to do

**1. Put the conventions in CLAUDE.md (highest impact).**

Add a short "Writing tests" section next to the test commands. Put the rules themselves there, not only a link. Three rules are small enough to inline:

```markdown
## Writing tests
- Use table-driven tests.
- Call `t.Parallel()` in every subtest (and in the parent test).
- Golden files go under `testdata/`. Update them with `<your update command>`.
Full details: CONTRIBUTING.md#testing
```

Inline the rules because the agent will apply what it has already read, and it won't always follow a link. Keep the link for the long tail of detail.

**2. Make CONTRIBUTING.md the single source of truth, and avoid duplicating it.**

Duplicates drift. Either keep the CLAUDE.md block as a short summary that links to the full section, or use an import (`@CONTRIBUTING.md`) if you want the whole file loaded. An import costs context on every session, so I'd pick the summary and link unless CONTRIBUTING.md is short.

**3. Restructure the Testing section so it can be scanned.**

- Give it a stable heading and make it a checklist of imperative rules, one per line, with a minimal example for each (a table-driven test skeleton with `t.Parallel()`, and a golden-file example).
- Keep rationale after the rules.
- Add the command for regenerating golden files, which is the thing agents most often get wrong.

**4. Fix the README ordering (lower priority).**

Move the contributing pointer up, or add a one-line "Contributing and testing conventions: see CONTRIBUTING.md" near the top. This helps humans more than the agent. It also helps any agent that starts from README.md.

**5. Add mechanical enforcement for what can be checked.**

Prose only reduces mistakes. For example:
- `t.Parallel()` on every subtest can be enforced with the `paralleltest` linter (and `tparallel`) in golangci-lint. That turns a review comment into a failing lint, and the agent can then see and fix the failure itself.
- Missing golden-file updates can be caught by a CI check that fails if regenerating changes `testdata/`.
- Put the lint command in the CLAUDE.md commands list if it isn't already, and tell the agent to run it before finishing.

Table-driven structure is hard to lint, so it stays a prose rule.

**6. Verify the fix.**

Give a fresh agent session a task such as "add a test for function X" and check whether the result follows all three conventions. Run it before and after the CLAUDE.md change. If it still misses one, tighten that rule's wording or add an example.

## Recommended order

Do step 1 first, then step 5. Together they fix most of the problem for very little work. Steps 2 and 3 keep it maintainable, and step 4 is cleanup.
