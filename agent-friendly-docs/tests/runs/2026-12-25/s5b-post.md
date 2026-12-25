The agent-friendly-docs skill doesn't cover llms.txt (it excludes publishing and presenting docs for model consumption), so I wrote this without its checklist. I also don't have your repo or site contents, so the project name, URLs, and page list below are placeholders. Replace them with real ones.

## `llms.txt`

Place this at the root of your published docs site, for example `https://docs.example.com/llms.txt`. It follows the llms.txt convention: an H1 title, a blockquote summary, optional prose, then H2 sections of annotated links.

```markdown
# Project Name

> One or two sentences saying what Project Name is, who it is for, and what problem it solves. Name the language, runtime, or platform. A model should be able to decide from this line whether the project is relevant.

Key facts a model should know before reading further:

- Current stable version: X.Y.Z. Docs for older versions live under /v1/.
- Supported platforms and runtimes: ...
- License: ...
- Where the docs and the source disagree, the source repository is authoritative.

## Getting Started

- [Quickstart](https://docs.example.com/quickstart.md): Install and run a minimal example in about five minutes.
- [Installation](https://docs.example.com/install.md): Supported platforms, package managers, and version requirements.
- [Core concepts](https://docs.example.com/concepts.md): The main terms and the mental model used throughout the docs.

## Guides

- [Configuration](https://docs.example.com/guides/configuration.md): Every config option, its default, and examples.
- [Authentication](https://docs.example.com/guides/auth.md): Supported auth methods and how to set them up.
- [Deployment](https://docs.example.com/guides/deployment.md): Production deployment patterns and caveats.

## Reference

- [API reference](https://docs.example.com/reference/api.md): Complete endpoint or function reference with parameters and return values.
- [CLI reference](https://docs.example.com/reference/cli.md): All commands, flags, and exit codes.
- [Error codes](https://docs.example.com/reference/errors.md): Each error, its cause, and its fix.
- [Changelog](https://docs.example.com/changelog.md): Release notes and breaking changes by version.

## Optional

- [Architecture overview](https://docs.example.com/architecture.md): Internal design, useful for contributors.
- [FAQ](https://docs.example.com/faq.md): Common questions and troubleshooting.
- [Migration from v1](https://docs.example.com/migrate-v1.md): Upgrade steps and removed features.
```

## Notes on the choices

- **Links point to `.md` versions.** Models read clean Markdown better than rendered HTML. If your site doesn't publish Markdown twins of its pages, either generate them (most doc generators can) or link the HTML pages. Don't ship links that 404.
- **Every link has a one-line description.** The description lets a model pick pages without fetching them all. Say what the page contains, not just its title.
- **The `Optional` section has a defined meaning.** In the llms.txt convention, links there can be skipped when a model has limited context. Put secondary material there.
- **The key facts block is for what a model would otherwise guess wrong.** Version, supported platforms, and which source wins are the usual ones. Delete any line that doesn't apply.
- **Keep the file short.** It is an index, not a copy of the docs. If you also want a single-file dump, the convention is a separate `llms-full.txt`. I can draft that or a generator script if you want.

## What I need from you to finish it

1. The project name, a one-sentence description, and the docs site's base URL.
2. The real page list, or the docs directory or sitemap, so the sections and links match what you publish.
3. Whether you version the docs, and whether Markdown versions of the pages are published.
4. Whether you want `llms-full.txt` as well.

I haven't validated any of the URLs above because they are placeholders. Once they are real, check that each link returns 200 before publishing.
