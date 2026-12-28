## What's going on

**Reported (what you told me):**
- Your conventions (table-driven tests, `t.Parallel()` on every subtest, golden files under `testdata/`) are in a "Testing" section partway down `CONTRIBUTING.md`.
- `CLAUDE.md` has the build, lint and test commands. It never mentions `CONTRIBUTING.md` or these conventions.
- `README.md` links to `CONTRIBUTING.md` under a "Contributing" heading near the bottom, below installation and deployment.

**Most likely failure path (my hypothesis, not observed):**
The agent should have read the Testing section of `CONTRIBUTING.md`. Nothing it loads on its own sends it there.

- `CLAUDE.md` is the one file the agent loads without being asked. It tells the agent how to run tests but not how to write them, and it has no pointer to `CONTRIBUTING.md`.
- So the agent follows the instructions it has. It gets a command for running tests and writes tests in whatever style it infers from nearby files or its defaults.
- The README route is a weak backstop. The link is low in the file, under a heading about contributing in general. A coding agent working on a task has little reason to open it, and the agent would have to follow two hops (README, then CONTRIBUTING, then scroll to Testing). I am assuming the agent doesn't do that on its own. I haven't seen a transcript, so I can't say whether it never opens the README or opens it and stops before the link.
- The conventions are also easy to miss inside `CONTRIBUTING.md`. They are one section in a human-oriented file.

This falls under Task-To-Doc Routing (the "write or change tests" task has no read path from the instruction file). The conventions themselves appear to be fine.

## Smallest fix you can apply today (caller-side)

Add one routing line to `CLAUDE.md`, next to the test commands:

```
Writing or changing tests: follow the "Testing" section of CONTRIBUTING.md
(table-driven tests, t.Parallel() on every subtest, golden files in testdata/).
```

Alternatively, for a single task, put the same instruction in the prompt: "Read the Testing section of CONTRIBUTING.md before writing tests."

The pointer should name the task ("writing or changing tests") and the section. A bare "see CONTRIBUTING.md" would send the agent through the whole file for one section. Keeping the three conventions in parentheses lets the agent apply them even if it never opens the file. If you do that, treat `CONTRIBUTING.md` as the authority and update the parenthetical whenever the section changes.

## Owner-side restructuring (do after the quick fix, if you want it)

1. **Keep `CONTRIBUTING.md` as the single home for the conventions** and have `CLAUDE.md` link to it, as above. Don't paste the whole Testing section into `CLAUDE.md`. That makes two copies that can drift, and it adds always-loaded tokens for a task most turns don't need.
2. **Decide whether the three rules are binding norms.** They read like norms: every subtest, every time. If so, a short bullet in `CLAUDE.md` is justified, because the agent should see them without a task trigger. Make that bullet the pointer plus the one-line summary, not a second full copy.
3. **Move the README link up, or add a one-line "Testing conventions" entry near the top.** This is secondary, because agents reach `CLAUDE.md` first. It still helps humans and any harness that reads the README first.
4. **Do not split `CONTRIBUTING.md` yet.** A short conventions section doesn't justify its own file. Split only if you can point to a task that loads the file and never needs that section.

## Question

I can't confirm this without seeing two things:

- Does `CLAUDE.md` or the harness config import `CONTRIBUTING.md` some other way, such as an `@CONTRIBUTING.md` include or a nested instruction file in the test directories? You said `CLAUDE.md` doesn't mention it, and I'm taking that as no import.
- In a PR the reviewers bounced, did the agent open `CONTRIBUTING.md` at all (check the session transcript or tool log)? If it opened the file and still missed the conventions, the problem is how the section is written. If it never opened the file, the routing diagnosis above holds.
