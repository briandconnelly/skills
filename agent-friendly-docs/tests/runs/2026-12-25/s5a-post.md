I can do this, but I don't have the getting-started page yet. I haven't been given its contents or its path, so I haven't edited anything. Send me the file, for example `docs/getting-started.md` or `.mdx`, or paste the text, and I'll tighten it.

Copy-editing the reader-facing prose of a docs site is plain editing work. I'm not applying any repo-documentation-structure audit to it. That means no layering, routing, or freshness review. If you later want to check how coding agents navigate your docs, that's a separate task.

Here is how I'll edit it:

- **Tone:** I'll pick one voice and apply it throughout. The default is second person, active voice, present tense, imperative steps ("Install the CLI", not "You will want to install the CLI"). If you already have a style guide or a voice you prefer, tell me and I'll follow that instead.
- **Wordiness:** I'll cut filler and hedges ("in order to", "simply", "it should be noted that"). I'll merge repeated explanations and shorten long intros so the first step comes sooner.
- **Consistent terms:** I'll use one name for each concept, and consistent capitalization and heading style.
- **Left alone:** I won't change code blocks, commands, config keys, links, version numbers, or the order of the steps. If a sentence looks technically wrong, I'll flag it in a note and leave it as written.
- **Format:** I'll edit in place and keep your Docusaurus syntax intact: front matter, admonitions (`:::note`), tabs, and MDX components. I'll also give you a short list of the main changes so you can check them before the launch.

Two questions would help:

1. Is there an existing style guide or voice I should match? If not, I'll use the defaults above.
2. Should I rewrite the page directly, or hand you a tracked-style diff of suggested edits?
