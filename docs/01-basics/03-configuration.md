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
github = "example/my-project"
twitter = "@example"

[build]
src = "docs"
out = "dist"

[options]
ordering = true
check_links = true

[serve]
port = 7153
```

Only `name` is required.

| Setting            | Default  | What it does                                                               |
| ------------------ | -------- | -------------------------------------------------------------------------- |
| `name`             |          | Site name, shown in the sidebar                                            |
| `description`      |          | Summary for search engines and link previews, for pages without their own  |
| `url`              |          | Where the site will be. See below                                          |
| `image`            |          | Picture for the [link cards](02-pages.md#link-cards) of pages without their own |
| `banner`           |          | Announcement at the top of every page. See [Announcements](#announcements)  |
| `edit_url`         |          | Where your docs folder can be edited. See [Edit links](#edit-links)         |
| `build.src`        | `"docs"` | Folder your pages are in                                                   |
| `build.out`        | `"dist"` | Folder to build the site in. Each build empties it first                   |
| `options.ordering` | `true`   | Leaves the numbers at the start of file and folder names out of addresses  |
| `options.check_links` | `true` | Stops the build if a link goes nowhere. See [Links](02-pages.md#links)  |
| `serve.port`       | `7153`   | Port for `docfuse dev` and `docfuse serve`                                 |

If you change `docfuse.toml` while `docfuse dev` is running, restart it.

## Editor support

Docfuse has a JSON Schema for `docfuse.toml`, so your editor can suggest settings and point out mistakes. If it uses [Taplo](https://taplo.tamasfe.dev), as the Even Better TOML extension for VS Code does, add this as the first line of the file:

```toml
#:schema https://github.com/lukeshay/docfuse/releases/latest/download/docfuse.schema.json
```

Each [release](https://github.com/lukeshay/docfuse/releases) has the schema for its version. `docfuse schema` prints the one for yours.

## Announcements

To tell everyone about something, such as a new version, set `banner`. It's shown at the top of every page:

```toml
banner = "Version 2 is out! [See what's new](02-guides/03-version-2.md)"
```

It can have any Markdown that fits on a line. Links start from your docs folder. Remove the setting to take the banner down.

## Social links

Accounts under `[social]` are linked by their icons at the bottom of every page. Leave out the ones you don't want.

| Setting     | Example                             |
| ----------- | ----------------------------------- |
| `github`    | `example` or `example/my-project`   |
| `gitlab`    | `example` or `example/my-project`   |
| `bitbucket` | `example` or `example/my-project`   |
| `twitter`   | `@example`                          |
| `linkedin`  | `example` or `company/example`      |
| `facebook`  | `example`                           |
| `instagram` | `example`                           |
| `threads`   | `@example`                          |
| `discord`   | `abc123`, the code from an invite   |

For Discord, use an invite that never expires.

You can use a full address instead, such as `https://git.example.com/me` for your own GitLab server.

`twitter` also credits the account in link previews on X.

## Edit links

To add an "Edit this page" link to every page, set `edit_url` to the address for editing your docs folder. On GitHub, that's:

```toml
edit_url = "https://github.com/<user>/<repository>/edit/main/docs"
```

Docfuse adds the page's file name to the end. For GitLab, use `https://gitlab.com/<user>/<repository>/-/edit/main/docs`.

## The site's address

Set `url` to the full address of your site before you publish it. Docfuse uses it for links, link cards and `sitemap.xml`.

If the address has a path, such as `/my-docs`, the site only works under that path. `docfuse dev` uses it too, so you'd open `localhost:7153/my-docs/`.
