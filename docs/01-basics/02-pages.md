---
title: Pages
section: Basics
description: Write pages, group them into sections, and link between them.
---

# Pages

Every Markdown file in your docs folder becomes a page. Its address comes from its folder and file name:

| File                          | Address                        |
| ----------------------------- | ------------------------------ |
| `docs/01-index.md`            | `/index.html`, your home page  |
| `docs/02-guides/01-setup.md`  | `/guides/setup.html`           |

The numbers put the pages in order and are left out of the address. See [Ordering](../recipes/ordering.html).

## Front matter

Each page starts with its settings, between two `---` lines:

```markdown
---
title: Setup
section: Guides
description: Get everything ready.
---

# Setup
```

| Setting       | What it does                                                                       |
| ------------- | ---------------------------------------------------------------------------------- |
| `title`       | Name in the sidebar and the browser tab. Required                                  |
| `section`     | Sidebar heading to list the page under. Pages without one come first               |
| `description` | Summary for search engines and link previews. Defaults to the one in `docfuse.toml` |
| `path`        | Address to use instead of the one from the file name, such as `help/faq.html`      |

The settings are YAML. You can also use TOML between two `+++` lines, or JSON between two `;;;` lines.

The title isn't shown on the page itself, so start with a heading.

## Markdown

Pages use GitHub's Markdown, including tables, task lists and strikethrough.

HTML in a page is published as you wrote it, so only build docs from people you trust.

## Links

Link to a page's address, not its Markdown file. Start from the page you're on:

```markdown
[Setup](setup.html)
[A page in another folder](../guides/setup.html)
[A heading](setup.html#before-you-start)
```

A heading's link is its text in lowercase, with dashes for spaces.

## Images and other files

Anything in your docs folder that isn't Markdown is copied to the site as it is. For an image at `docs/images/logo.png`, a page in the main docs folder would use:

```markdown
![Our logo](images/logo.png)
```
