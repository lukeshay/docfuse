---
title: Configuration
description: Every setting in docfuse.toml and section.toml.
---

# Configuration

Your site's settings are in `docfuse.toml`, in your project's folder. `docfuse init` creates it.

```toml title="docfuse.toml"
name = "My Docs"
description = "How to use my project"
url = "https://example.com/my-docs"

[links]
Changelog = "https://github.com/example/my-project/releases"

[social]
github = "example/my-project"
twitter = "@example"

[build]
src = "docs"
out = "dist"

[options]
ordering = true
check_links = true
collapse_sections = false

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
| `logo`             |          | Picture before the name in the sidebar. See [Logo](#logo)                   |
| `logo_dark`        |          | Picture to use instead in dark mode                                        |
| `banner`           |          | Announcement at the top of every page. See [Announcements](#announcements)  |
| `head`             |          | HTML for the `<head>` of every page. See [Analytics and other tags](#analytics-and-other-tags) |
| `edit_url`         |          | Where your docs folder can be edited. See [Edit links](#edit-links)         |
| `changelog`        |          | File to make a changelog page and RSS feed from. See [Changelog](#changelog) |
| `order`            |          | Names of your main folders and pages, in the order to list them. See [Ordering](../02-recipes/01-ordering.md#without-numbers) |
| `links`            |          | More links for the sidebar. See [Sidebar links](#sidebar-links)            |
| `build.src`        | `"docs"` | Folder your pages are in                                                   |
| `build.out`        | `"dist"` | Folder to build the site in. Each build empties it first                   |
| `options.ordering` | `true`   | Leaves the numbers at the start of file and folder names out of addresses  |
| `options.check_links` | `true` | Stops the build if a link goes nowhere. See [Links](02-pages.md#links)  |
| `options.collapse_sections` | `false` | Starts with only the current section of the sidebar open. See [Sections](../02-recipes/01-ordering.md#sections) |
| `serve.port`       | `7153`   | Port for `docfuse dev` and `docfuse serve`                                 |

`docfuse dev` picks up changes to `docfuse.toml` as you save. If you change `url` or `port`, it prints the new address to open.

## Editor support

Docfuse has a JSON Schema for `docfuse.toml`, so your editor can suggest settings and point out mistakes. If it uses [Taplo](https://taplo.tamasfe.dev), as the Even Better TOML extension for VS Code does, add this as the first line of the file:

```toml title="docfuse.toml"
#:schema https://github.com/lukeshay/docfuse/releases/latest/download/docfuse.schema.json
```

Each [release](https://github.com/lukeshay/docfuse/releases) has the schema for its version. `docfuse schema` prints the one for yours.

## Logo

To show a logo before your site's name, put it in your docs folder and set `logo` to its path from there:

```toml title="docfuse.toml"
logo = "images/logo.svg"
logo_dark = "images/logo-dark.svg"
```

Leave out `logo_dark` if one works on both light and dark backgrounds. You can also use full addresses.

If the logo already has your site's name in it, hide the text in [`custom.css`](04-styling.md) but keep it for screen readers:

```css title="docs/custom.css"
.logo ~ span {
  position: absolute;
  clip-path: inset(50%);
}
```

This isn't the icon in browser tabs. For that, see [Favicon](02-pages.md#favicon).

## Announcements

To tell everyone about something, such as a new version, set `banner`. It's shown at the top of every page:

```toml title="docfuse.toml"
banner = "Version 2 is out! [See what's new](02-guides/03-version-2.md)"
```

It can have any Markdown that fits on a line. Links start from your docs folder. Remove the setting to take the banner down.

## Analytics and other tags

To add something to the `<head>` of every page, such as analytics or a tag that proves the site is yours, set `head` to its HTML:

```toml title="docfuse.toml"
head = '''
<script defer src="https://stats.example.com/script.js"></script>
<meta name="google-site-verification" content="abc123" />
'''
```

Three single quotes let it have several lines, and double quotes of its own. Put it above the first `[section]` in the file. It's added as you wrote it, after Docfuse's own styles and script.

For styles, it's easier to use [`custom.css`](04-styling.md).

## Sections

Each folder of pages is a section of the sidebar. To change its name or the order of its pages, add a file called `section.toml` to that folder:

```toml title="docs/02-guides/section.toml"
name = "How-to guides"
order = ["setup", "first-steps"]
```

| Setting | Default           | What it does                                                              |
| ------- | ----------------- | ------------------------------------------------------------------------- |
| `name`  | The folder's name | Name of the section. If it's empty, the pages are listed without a heading |
| `order` | By file name      | Names of the pages and folders in it, in the order to list them. See [Ordering](../02-recipes/01-ordering.md#without-numbers) |

The default name leaves out the number and starts with a capital, so `02-getting-started` is "Getting started". See [Ordering](../02-recipes/01-ordering.md#sections) for how sections are sorted.

## Sidebar links

To link to something outside your pages, such as an API reference or a changelog, add it to `[links]`. The links go below your pages in the sidebar, in the order you write them:

```toml title="docfuse.toml"
[links]
"API reference" = "https://api.example.com"
Changelog = "https://github.com/example/my-project/releases"
Handbook = "files/handbook.pdf"
```

Names with spaces need quotes. An address is a full one, or a path from your docs folder.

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

```toml title="docfuse.toml" "<user>" "<repository>"
edit_url = "https://github.com/<user>/<repository>/edit/main/docs"
```

Docfuse adds the page's file name to the end. For GitLab, use `https://gitlab.com/<user>/<repository>/-/edit/main/docs`.

## Changelog

If your project has a changelog, such as a `CHANGELOG.md`, Docfuse can publish it with your docs. Set `changelog` to its path from the folder `docfuse.toml` is in:

```toml title="docfuse.toml"
changelog = "CHANGELOG.md"
```

It becomes a page at `/changelog`, listed below your sections in the sidebar. The file needs no front matter. This site has [one](../../CHANGELOG.md) too.

Start each release with a heading that has its version, and its date as year-month-day:

```md title="CHANGELOG.md"
# Changelog

## [Unreleased]

## [1.2.0] - 2026-01-31

### Added

- Dark mode

## 1.1.0 (2026-01-10)
```

This is how [Keep a Changelog](https://keepachangelog.com) and release-please write them. The table of contents has one entry for each release. To link to one from a page, link to the file and use the version with dashes, such as `[1.2.0](../CHANGELOG.md#1-2-0)`.

The page also has an RSS feed at `/changelog.xml`, so people can follow your releases. It leaves out "Unreleased". The feed needs full addresses, so there's only one if you set [`url`](#the-sites-address).

Links in the changelog can go to any file in your repository. The ones to your docs go to their pages. The rest go to the file on GitHub or GitLab if you've set [`edit_url`](#edit-links), or else become plain text. They don't stop the build, as old releases often mention files that are gone.

## The site's address

Set `url` to the full address of your site before you publish it. Docfuse uses it for links, link cards, `sitemap.xml` and the changelog's feed.

If the address has a path, such as `/my-docs`, the site only works under that path. `docfuse dev` uses it too, so you'd open `localhost:7153/my-docs/`.
