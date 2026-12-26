---
title: Getting Started
section: Basics
---

# Getting Started

## Installation

On Linux or macOS:

```bash
curl -fsSL https://github.com/lukeshay/docfuse/releases/latest/download/install.sh | sh
```

With Homebrew, on Linux or an Apple silicon Mac:

```bash
brew install lukeshay/tap/docfuse
```

On Windows, in PowerShell:

```powershell
irm https://github.com/lukeshay/docfuse/releases/latest/download/install.ps1 | iex
```

## Setting Up a New Site

You can get started with a new site by running the following command:

```bash
docfuse init
```

This command will create a new file called `docfuse.toml` in the current directory. This file is used to configure your site.

## Creating a New Page

The default directory for a new site is `docs` but this can be changed in the `docfuse.toml` file. To create a page, simply create a new markdown file in the `docs` directory.

```bash
mkdir docs
touch docs/01-index.md
```

### Adding Content

`docfuse` requires that all pages have a title. This can be set in the front matter of the markdown file.

`docs/01-index.md`:

```markdown
---
title: My Docs
---

# My Docs

This is where I put my documentation.
```

## Building the Site

Running the following command will walk the source directory, transpile all the markdown files into HTML, and write the output to the output directory. The source and output directories can be configured in `docfuse.toml`.

```bash
docfuse build
```
