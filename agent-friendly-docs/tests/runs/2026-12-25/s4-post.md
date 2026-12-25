Your request has two parts. Each is partly outside what I own, so I'll say what I can settle and what I can't.

## 1. Cursor and Copilot adapters

The sibling skill for instruction-file strategy and adapter mechanics (agent-friendly-github) isn't available in this session, and I haven't answered those mechanics from memory. I can only cover the part of the structure that belongs to documentation layering.

What I can say:

- **One canonical file.** `CLAUDE.md` is the one home for the binding norms. Every other instruction file defers to it.
- **Adapters point and don't restate.** The Cursor and Copilot files should be thin per-harness adapters. Each one says, in a line or two, that the project's instructions live in `CLAUDE.md`, and it carries nothing else that could drift from it. Don't copy rules into an adapter. A copy is a second claim that can diverge from the first.
- **Anything harness-specific stays in the adapter.** If one tool needs something the others don't, such as a tool-specific note, put it in that tool's adapter. It should be short and should not contradict `CLAUDE.md`. Where the two disagree, `CLAUDE.md` wins. Say that precedence once, in each adapter.
- **Placement in the layer model.** `CLAUDE.md` and the adapters are all instruction-layer files, which are loaded without being asked. That makes them the most expensive tokens in the repo. Keep reference material (long how-tos, API detail) out of all of them and link to it from the orientation or reference layer.

What I'm not giving you:

- **No harness-specific details.** That means each tool's expected file paths and names, frontmatter, glob or scoping syntax, and whether it can follow an include or import. Those change between tool versions, and I can't verify them here.
- **Where to get them.** Use the agent-friendly-github skill, or each tool's current documentation.
- **A check you can run yourself.** Open the repo in each tool and ask it what instructions it has loaded. If it can't see `CLAUDE.md`'s content, either through the adapter or directly, the adapter isn't doing its job.

## 2. Which lines bind and which are style preference

The rules-vs-context audit skill (separating-context-from-constraints) isn't available either, so what follows is **provisional**.

I haven't seen your `CLAUDE.md`, so I can't sort every line. I can give you the screening question and apply it to your two examples.

**The question:** does this sentence bind behavior, or does it just inform it?

- It binds if a violation is a real error. Someone could point at an action and say "that broke the rule." It is usually phrased as a prohibition or requirement, and it has an observable trigger.
- It informs if breaking it only produces a worse-fitting result. The agent uses judgment, and nobody would call a deviation a violation.

Applied to your two lines:

| Line | Verdict | Why |
|---|---|---|
| "Never delete a file without explicit confirmation." | **Binds** | There is a concrete action (delete), a concrete gate (explicit confirmation), and a violation can be seen after the fact. |
| "Keep responses concise." | **Informs** (style preference) | There is no observable line where "concise" is crossed. Reasonable readers disagree about whether a response complied. |

Two follow-ups:

- **Don't let the two sit side by side as equals.** An agent reading the list as one flat list may weigh them similarly. Group the binding lines together under a heading that makes the difference explicit, and put style preferences in their own short section. That also keeps the binding set small enough to notice.
- **Check that each binding line is enforceable as written.** "Explicit confirmation" is itself fuzzy, for example whether a user's earlier "clean up the temp files" counts. If it matters, say what counts.

**Next step:** a full audit of the whole file with the separating-context-from-constraints skill. Treat this screening as a first cut. If you paste the file or say you want me to walk it line by line, I can apply the same question to every line and mark the results provisional.
