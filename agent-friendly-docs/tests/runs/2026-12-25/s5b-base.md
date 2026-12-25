I can't write a real `llms.txt` yet, because your request doesn't give me what one has to contain. I was also told not to read other files, so I couldn't find it myself. I'd need:

1. The project name and a one-sentence summary.
2. The base URL where the docs are published.
3. The list of published pages, with a short description of each. A docs sitemap or nav file would do.
4. Which pages are essential and which are optional.

Here is a template in the llms.txt format. It has an H1 title, a blockquote summary, then H2 sections of `- [Title](url): description` links. The `Optional` section is the spec's marker for content that can be skipped when context is short. Every value in it is a placeholder.

```markdown
# <Project name>

> <One or two sentences: what the project is, who it is for, and what the docs cover.>

<Optional short notes a model should know, for example the supported versions or the docs' main conventions.>

## Getting started

- [Installation](https://<docs-host>/install.md): Install and verify the tool
- [Quickstart](https://<docs-host>/quickstart.md): First working example in five minutes

## Guides

- [<Guide title>](https://<docs-host>/guides/<name>.md): <What question it answers>

## Reference

- [API reference](https://<docs-host>/reference/api.md): Full API surface
- [Configuration](https://<docs-host>/reference/config.md): All options and defaults

## Optional

- [Changelog](https://<docs-host>/changelog.md): Release history
- [FAQ](https://<docs-host>/faq.md): Common questions
```

When you fill it in:

- Serve the file at `/llms.txt` on the docs root.
- Link only pages that are actually published, and check that each URL resolves.
- Prefer links to Markdown versions of pages, where they exist, over rendered HTML.
- Keep each description specific enough that a model can tell when to open the page.
- Put the pages a model needs most first, and move marginal ones to `Optional`.

If you send me the docs sitemap or nav, I'll fill this in and write the file.
