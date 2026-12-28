# Which AGENTS.md lines bind and which are advice

I worked only from the three lines you quoted. I haven't read your actual AGENTS.md. If you want the whole file sorted, paste it or point me at it.

## Why the question matters

Nothing written in AGENTS.md binds an agent in the enforcement sense. The file is text the model reads, and the model usually follows it but can miss it, misread it or be argued out of it. A rule binds only if something outside the model enforces it. That might be a branch protection rule, a permission or hook setting, a CI gate, or a missing credential.

So I sorted each line by one test: what happens if the agent ignores it?

## The three lines

| Line | Enforced anywhere? | Verdict |
|---|---|---|
| "prefer small commits" | No. Nothing can check "small" without a threshold. | **Advice.** The word "prefer" says so, and no tool can enforce it as written. |
| "be careful with migrations" | No. "Careful" has no observable pass/fail condition. | **Advice, and effectively empty.** The agent can't tell whether it complied, and neither can you. |
| "never force-push to main" | Not by the text. It can be enforced outside the file. | **Intended as binding, but only binding if you enforce it elsewhere.** |

### "never force-push to main"

This is the only line that states a hard constraint. As written it is a request. To make it binding:

- Turn on branch protection for `main` and disable force pushes. Do this on the server (GitHub or your host), not in the file.
- Use a credential that can't bypass that protection, such as a bot or token without admin rights. Admins can often bypass protection by default.
- Optionally add a client-side deny rule or hook that blocks `git push --force*` and `--force-with-lease` aimed at `main`. This is a guardrail, not the real enforcement, because it is easy to route around.

Keep the line in the file after that. It tells the agent why a push was rejected and keeps it from trying workarounds.

### "prefer small commits"

Leave it as advice, but make it checkable if you care. For example, state a rough limit: "one logical change per commit; split anything touching more than about 5 files unless it's a mechanical rename". A reviewer can then check that rule. A commit-size lint or a PR size check in CI would enforce it.

### "be careful with migrations"

This is the line to rewrite. "Careful" gives the agent nothing to do. Replace it with the concrete behaviour you want, for example:

- "Never edit a migration that has already been merged. Add a new one."
- "Every migration needs a down/rollback path, and you must run it locally before opening a PR."
- "Don't run migrations against any non-local database. Ask first."

Each of these can be checked. The "don't run against non-local databases" rule is the one that should be backed by access controls, such as not giving the agent production credentials.

## A general sort for the rest of the file

For each remaining line, ask in order:

1. **Can a tool fail the build or block the action if it's violated?** If so, it binds. Make sure the tool is configured, and keep the line as explanation.
2. **Is it a concrete action or prohibition, but with no enforcement?** It is a rule the agent will usually follow. Mark it, or group it under a heading like "Rules", and consider enforcing the high-stakes ones.
3. **Does it use words like "prefer", "careful", "try to", "generally", "good", "clean"?** It is advice. Either make it concrete or delete it. Vague lines cost context and weaken the lines that matter.

A useful structure for the file is three short sections: hard constraints (each paired with where it's enforced), concrete rules, and a small amount of preference.

## Caveat

I'm treating "binds" as "something other than the model enforces it". If you meant something looser, such as "the agent will almost always obey", the classification changes. Concrete prohibitions like the force-push line then lean toward binding, and vague ones still don't.
