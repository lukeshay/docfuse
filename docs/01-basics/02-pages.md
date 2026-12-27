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

The numbers put the pages in order and are left out of the address. See [Ordering](../02-recipes/01-ordering.md).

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
| `image`       | Picture for the page's link card. See [Link cards](#link-cards)                     |
| `path`        | Address to use instead of the one from the file name, such as `help/faq.html`      |

The settings are YAML. You can also use TOML between two `+++` lines, or JSON between two `;;;` lines.

The title isn't shown on the page itself, so start with a heading.

## Markdown

Pages use GitHub's Markdown, including tables, task lists and strikethrough.

Code blocks have colors if you name their language:

````markdown
```js
let answer = 42;
```
````

These languages have full support: Blood, C and C++, Diff, JavaScript and TypeScript, JSON, Kotlin, Objective-C, Python, Rust, shell, SQL, Swift, TOML and YAML. Others such as C#, Go, Java, PHP and Ruby have basic colors. The rest are shown plain.

Each code block has a button to copy it. Browsers only allow this on `https://` sites and `localhost`.

HTML in a page is published as you wrote it, so only build docs from people you trust.

## Links

Link to another page's Markdown file. Start from the file you're in:

```markdown
[Setup](01-setup.md)
[A page in another folder](../02-guides/01-setup.md)
[A heading](01-setup.md#before-you-start)
```

Docfuse changes each link to the page's address, so it works both on your site and where you keep your files, such as GitHub. You can also link to the address itself, such as `../guides/setup.html`.

A heading's link is its text in lowercase, with dashes for spaces.

## Table of contents

On wide screens, each page lists its `##` and `###` headings on the right. A page without any has no list.

## Images and other files

Anything in your docs folder that isn't Markdown is copied to the site as it is. For an image at `docs/images/logo.png`, a page in the main docs folder would use:

```markdown
![Our logo](images/logo.png)
```

## 404 page

To choose what people see at an address that doesn't exist, add a file called `404.md` to your docs folder:

```markdown
---
title: Page not found
---

# Page not found

Try the list of pages, or go back to the home page.
```

It has the sidebar like any other page, but isn't listed in it. GitHub Pages and most other hosts show it on their own, and so do `docfuse dev` and `docfuse serve`.

It can appear at any address, so start its links and images with `/` and your site's path, such as `/my-docs/guides/setup.html`.

## Link cards

When someone shares a page in a chat app or on social media, the app shows a card with the page's title and description. To add a picture, put it in your docs folder and set `image` to its path from there:

```markdown
---
title: Setup
description: Get everything ready.
image: images/setup-card.png
---
```

You can also use a full address, such as `https://example.com/card.png`. Use a PNG or JPEG, as many apps don't show SVGs. 1200 by 630 pixels suits most of them.

To use one picture for every page without its own, set `image` in `docfuse.toml`.

Pictures from your docs folder need `url` to be set in [`docfuse.toml`](03-configuration.md), because apps only load them from a full address.
