---
title: Styling
description: Change colors, fonts and sizes, or add your own CSS.
---

# Styling

To change how your site looks, add a file called `custom.css` to your docs folder. Every page uses it, and `docfuse dev` picks up changes as you save.

Anything you write there wins over the default styles, so you never need `!important` or longer selectors.

## Colors, fonts and sizes

Set any of these variables on `:root`. This changes the accent color and the heading font:

```css title="docs/custom.css"
:root {
  --accent: teal;
  --font-heading: Georgia, serif;
}
```

| Variable          | What it sets                                             |
| ----------------- | -------------------------------------------------------- |
| `--accent`        | Links and the current page                               |
| `--background`    | Page background                                          |
| `--surface`       | Code background                                          |
| `--text`          | Text                                                     |
| `--muted`         | Quieter text, such as the other pages in the sidebar     |
| `--line`          | Borders and dividers                                     |
| `--code-keyword`  | Keywords in code                                         |
| `--code-string`   | Text in code, and lines a diff adds                      |
| `--code-number`   | Numbers and constants in code                            |
| `--code-name`     | Types, functions and properties in code                  |
| `--code-comment`  | Comments in code, the same as `--muted` unless you set it |
| `--code-mark`     | Highlighted code, the same as `--accent` unless you set it |
| `--code-ins`      | Code marked as added                                     |
| `--code-del`      | Code marked as removed                                   |
| `--font`          | Text font                                                |
| `--font-heading`  | Heading font, the same as `--font` unless you set it     |
| `--font-mono`     | Code font                                                |
| `--content-width` | Widest that text gets                                    |
| `--sidebar-width` | Sidebar width                                            |
| `--toc-width`     | Width of the table of contents                           |
| `--radius`        | Corner rounding                                          |

## Light and dark

Sites follow the reader's light or dark setting. They can also pick one in the sidebar, and their browser remembers it.

To give a color for each, use `light-dark()`:

```css title="docs/custom.css" "light-dark"
:root {
  --accent: light-dark(teal, aquamarine);
}
```

Use this instead of `prefers-color-scheme`, which doesn't know what the reader picked. For anything that isn't a color, use `:root[data-color-mode="dark"]`, which is only there if they picked dark.

To always use one, set `color-scheme`. This also removes the choice from the sidebar:

```css title="docs/custom.css"
:root {
  color-scheme: light;
}
```

## Your own rules

These classes are on every page:

| Class            | What it is                          |
| ---------------- | ----------------------------------- |
| `.banner`        | Announcement, if you set one        |
| `.sidebar`       | Site name and page list             |
| `.site-name`     | Site name                           |
| `.logo`          | Logo beside the name, if you set one |
| `.site-nav`      | Page list                           |
| `.nav-links`     | Your links below the page list      |
| `.social-links`  | Links to your accounts              |
| `.color-mode`    | Light or dark choice                |
| `.search-button` | Button that opens search            |
| `.search`        | Search box and its results          |
| `.menu-button`   | Button for the list on small screens |
| `.toc`           | Table of contents, if the page has headings for it |
| `.heading-link`  | `#` link beside a heading           |
| `.content`       | Your Markdown                       |
| `.callout`       | Callout, also `.callout-note` and so on |
| `.steps`        | Numbered steps                      |
| `.file-tree`    | List of files                       |
| `.titled-code`  | Code block with a title              |
| `.card`         | Card, also `.link-card`             |
| `.card-grid`    | Cards side by side                  |
| `.badge`        | Badge, also `.badge-tip` and so on  |
| `.footnotes`    | Notes at the end of the page        |
| `.footnote-ref` | Number that links to a note         |
| `.tabs`         | Group of tabs, each with a `.tab`   |
| `.zoomed`       | Window that shows a picture larger  |
| `.diagram`      | Diagram                             |
| `.formula`      | Formula, also `.formula-block` for one on its own |
| `.copy-button`   | Copy button on a code block         |
| `.page-links`    | Previous and next links             |
| `.page-footer`   | Everything below the content        |
| `.edit-link`     | Link to edit the page, if you set `edit_url` |
| `.markdown-link` | Link to the page's Markdown         |
| `.copy-page`     | Button that copies the page         |
| `.last-modified` | Date the page last changed          |

For example, to hide the date:

```css title="docs/custom.css"
.last-modified {
  display: none;
}
```

Other files in your docs folder are copied too, so `custom.css` can use fonts and images from there.

To start from nothing, add a file called `docfuse.css` instead. It replaces the default styles. The script, `docfuse.js`, can be replaced in the same way.
