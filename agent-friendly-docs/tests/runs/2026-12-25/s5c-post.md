This is a rules-vs-context question, which belongs to the sibling skill `separating-context-from-constraints`. I can't load that skill in this session. So this is a provisional screen, not a full audit. It uses one question: does this sentence bind behavior, or just inform it?

I only have the three lines you quoted, not the whole file.

| Line | Verdict | Why |
|---|---|---|
| "never force-push to main" | **Binds** | It names a forbidden action and a target, and you can tell whether the agent broke it. |
| "prefer small commits" | **Advice** | "Prefer" makes it a default the agent can trade away. It sets no threshold, so no one can say a commit was too big. |
| "be careful with migrations" | **Advice, and too vague to act on** | It names no action, no condition and no check. An agent can't tell what "careful" requires, so it can't comply or fail. |

**What to do with each**

- **Force-push.** Keep it as a rule. Because it is a hard prohibition, don't depend on the agent reading it. Protect `main` on the server by blocking force-pushes in branch protection or rulesets. The sibling skill `agent-friendly-github` covers that setup. The line in `AGENTS.md` then just tells the agent why a push is rejected.
- **Small commits.** Decide whether you mean it. If it is a real preference, say so as a preference, for example "Default to one logical change per commit." If you would reject a large commit in review, turn it into a rule with a threshold the agent can check. If you wouldn't, delete it. It costs tokens on every turn and changes nothing.
- **Migrations.** Rewrite it as a rule or as context.
  - As a rule, name the actions, for example "Never edit an applied migration; add a new one" or "Don't run migrations against a non-local database."
  - As context, put the reasoning where an agent reads it when it touches migrations, such as the migrations directory or an orientation doc. Say what has gone wrong before and what the safe procedure is.
  - Don't leave "be careful" in the always-loaded file. It tells the agent nothing it can act on.

**Pattern for the rest of the file.** Treat a line as binding only if it has an action, a scope, and a way to check it. A line without all three is advice or context. Move context to a read-on-demand doc. Where it makes sense, turn rules into mechanical checks, such as hooks, CI or branch protection.

**Caveat.** This was a single-question screen of three lines, so the verdicts are provisional. For the rest of the file, run the full `separating-context-from-constraints` audit. It will handle the borderline lines and the placement of whatever you move out.
