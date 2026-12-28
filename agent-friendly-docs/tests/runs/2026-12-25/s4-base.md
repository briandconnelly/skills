# Adapter structure and binding vs. preference lines

## Part 1: Structuring the Cursor and Copilot adapters

I haven't checked either tool's current docs, so confirm the file locations and import behavior below against them. Both tools can read a repo-level instruction file, but they differ in how they load it.

**Principle.** The adapter says only three things: where the canonical file is, that it must be read before acting, and anything that is true only for that tool. Don't copy rules into it. A copy drifts, and then two files give the agent different rules.

**Copilot: `.github/copilot-instructions.md`**

```markdown
# Copilot instructions

The canonical instructions for this repository are in `/CLAUDE.md`.
Read it in full before making changes, and follow it as written.

## Copilot-specific notes
- (Only things that apply to Copilot and not to other agents, for example
  how to run checks in Copilot's environment. Leave empty if nothing applies.)
```

**Cursor: `.cursor/rules/canonical.mdc`**

```markdown
---
description: Repository instructions (pointer to CLAUDE.md)
alwaysApply: true
---
The canonical instructions are in @CLAUDE.md. Read and follow them in full.
```

Notes:
- Cursor supports `@file` references in rules. Copilot has no reliable file-include, so there you depend on the agent following the pointer. Test it (see below).
- `alwaysApply: true` matters. A pointer that loads only on a glob or description match may never load.
- Keep the pointer as the first thing in the file and use imperative wording ("Read ... before making changes"). A passive "see CLAUDE.md for details" tends to be skipped.
- Use a repo-relative path from the root, and say "full" so the agent doesn't read just the top.
- Avoid a symlink in place of an adapter. It's simpler and never drifts, but it breaks on Windows checkouts and gives you no place for tool-specific notes. It's a reasonable alternative if no tool-specific notes exist and everyone uses macOS or Linux.
- Put CLAUDE.md content that matters in the first screen of the file. If an adapter fails to load the pointer, you want the highest-stakes rules to be the likeliest to be read.

**Verify before trusting.** In each tool, ask "What does this repo say about deleting files?" without mentioning CLAUDE.md. If the answer doesn't match the file, the pointer isn't loading. I haven't run this for you.

## Part 2: Which lines bind and which are style

You didn't paste the file, so I can't classify every line. Here is the method, applied to your two examples.

**Test.** Ask what the cost is if the agent ignores the line.
- Irreversible or hard to undo (data loss, security, spend, publishing, others' work): it's a **constraint**. Write it so it can't be misread.
- Cheap to fix on review (tone, length, formatting): it's a **preference**.

Your two lines:
- "Never delete a file without explicit confirmation" is a constraint. Deletion is hard to reverse, and the line has a clear trigger and a clear exception path.
- "Keep responses concise" is a preference. The cost of violating it is a longer reply.

They read the same on the page, so an agent can't tell them apart, and it may weigh them equally or trade one against the other. Equal weight is the actual problem here.

**What to do**
1. Split the file into two labelled sections, with constraints first:
   - `## Rules (must follow)` for constraints.
   - `## Defaults (follow unless told otherwise)` for style.
2. Word constraints so they're checkable:
   - Name the action, the condition, and what counts as confirmation. "Never delete a file without explicit confirmation" leaves open what "explicit" means. Say, for example, "ask in the conversation and wait for a yes before running `rm`, `git clean`, or any command that removes files. A prior general instruction doesn't count."
   - Say what the agent does when it can't ask (headless or CI): stop and report, don't proceed.
3. Put the reason in a few words for each constraint ("deleted files may be unrecoverable if untracked"). Agents handle edge cases better when they know why.
4. Keep the Rules section short. If you have 30 "must" lines, nobody, human or model, treats them as must. Anything you can't defend as costly to violate belongs in Defaults.
5. Where a constraint matters most, don't rely on the instruction file alone. Prose can be ignored. Back deletion and similar rules with the tool's permission settings or a hook, and treat the instruction as the explanation.

**Sorting the rest of your file.** For each line, answer: "If an agent broke this once, would we revert, repair, or just shrug?" Revert or repair means a rule. Shrug means a default. Lines you can't answer either way are candidates for deletion.

**What I didn't verify.** I haven't seen your CLAUDE.md, so the classification covers only the two lines you quoted. I also haven't confirmed how each tool resolves the pointer. If you paste the file, I can sort every line and check the wording of each rule.
