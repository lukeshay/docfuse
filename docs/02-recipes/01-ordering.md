---
title: Ordering
section: Recipes
description: Put pages and sections in the order you want.
---

# Ordering

Pages are listed by file name. To choose the order, start each file and folder name with a number and a dash:

<FileTree>

- docs/
  - 01-index.md
  - 02-guides/
    - 01-setup.md
    - 02-first-steps.md
  - 03-reference/
    - 01-settings.md

</FileTree>

The numbers aren't part of the address, so you can renumber pages without changing it. `02-guides/01-setup.md` is always `/guides/setup.html`. If you link to a page by its file name, update those links when you rename it. If a page's address does change, you can [keep the old one working](../01-basics/02-pages.md#moving-a-page).

If you have more than nine, use the same number of digits in each, such as `01` to `12`. Otherwise `10` comes before `2`.

## Sections

The sidebar groups pages by the `section` in their front matter, not by folder. Pages without a section come first. Then each section appears in the order of its first page.

It's simplest to give all the pages in a folder the same section.

Readers can close and open sections by clicking their names. They all start open. If you have a lot of pages, start with only the current page's section open:

```toml title="docfuse.toml" {2}
[options]
collapse_sections = true
```

The Previous and Next links follow the same order as the sidebar.

## Keep the numbers

To keep the numbers in addresses, turn ordering off in `docfuse.toml`:

```toml title="docfuse.toml" {2}
[options]
ordering = false
```

Pages are still listed by file name.
