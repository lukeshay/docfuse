---
title: Configuration
section: Basics
description: Every setting in docfuse.toml.
---

# Configuration

Your site's settings are in `docfuse.toml`, in your project's folder. `docfuse init` creates it.

```toml
name = "My Docs"
description = "How to use my project"
url = "https://example.com/my-docs"

[social]
twitter = "@example"

[build]
src = "docs"
out = "dist"

[options]
ordering = true

[serve]
port = 7153
```

Only `name` is required.

| Setting            | Default  | What it does                                                               |
| ------------------ | -------- | -------------------------------------------------------------------------- |
| `name`             |          | Site name, shown in the sidebar                                            |
| `description`      |          | Summary for search engines and link previews, for pages without their own  |
| `url`              |          | Where the site will be. See below                                          |
| `social.twitter`   |          | Account to credit in link previews on X                                    |
| `build.src`        | `"docs"` | Folder your pages are in                                                   |
| `build.out`        | `"dist"` | Folder to build the site in. Each build empties it first                   |
| `options.ordering` | `true`   | Leaves the numbers at the start of file and folder names out of addresses  |
| `serve.port`       | `7153`   | Port for `docfuse dev` and `docfuse serve`                                 |

If you change `docfuse.toml` while `docfuse dev` is running, restart it.

## The site's address

Set `url` to the full address of your site before you publish it. Docfuse uses it for links and for `sitemap.xml`.

If the address has a path, such as `/my-docs`, the site only works under that path. `docfuse dev` uses it too, so you'd open `localhost:7153/my-docs/`.
