---
title: Getting Started
section: Basics
description: Install docfuse and make your first site.
---

# Getting Started

## Install docfuse

<Tabs>
<TabItem label="Linux and macOS">

```bash
curl -fsSL https://github.com/lukeshay/docfuse/releases/latest/download/install.sh | sh
```

This installs to `~/.local/bin`.

</TabItem>
<TabItem label="Homebrew">

```bash
brew install lukeshay/tap/docfuse
```

This works on Linux and Apple silicon Macs.

</TabItem>
<TabItem label="Windows">

In PowerShell:

```powershell
irm https://github.com/lukeshay/docfuse/releases/latest/download/install.ps1 | iex
```

</TabItem>
</Tabs>

There are builds for Linux (x64 and arm64), macOS on Apple silicon, and Windows (x64).

## Make a site

<Steps>

1. In your project's folder, create the config file, `docfuse.toml`:

   ```bash
   docfuse init
   ```

2. Create a folder called `docs`, and in it a file called `01-index.md`. This is your home page:

   ```markdown title="docs/01-index.md"
   ---
   title: My Docs
   ---

   # My Docs

   This is where I put my documentation.
   ```

3. Start the site:

   ```bash
   docfuse dev
   ```

4. Open [localhost:7153](http://localhost:7153). When you change a file in `docs`, the site is rebuilt and the page reloads.

</Steps>

## Build it

```bash
docfuse build
```

This writes the finished site to `dist`. Add that folder to your `.gitignore`, and don't keep anything else in it, because each build empties it first.

## Next steps

- [Write more pages](02-pages.md)
- [Change the config](03-configuration.md)
- [Change how it looks](04-styling.md)
- [Publish it on GitHub Pages](../02-recipes/02-github-pages.md)
