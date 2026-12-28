---
title: GitHub Pages
section: Recipes
description: Publish your site on GitHub Pages each time you push.
---

# GitHub Pages

This publishes your site each time you push to `main`.

1. Set `url` in `docfuse.toml` to your site's address. For a repository, that's usually:

   ```toml title="docfuse.toml" "<user>" "<repository>"
   url = "https://<user>.github.io/<repository>"
   ```

2. In the repository's settings, open **Pages** and set the source to **GitHub Actions**.

3. Add this file as `.github/workflows/docs.yml`:

   ```yaml title=".github/workflows/docs.yml" "path: dist" "fetch-depth: 0"
   name: Docs

   on:
     push:
       branches: [main]

   permissions:
     contents: read
     pages: write
     id-token: write

   jobs:
     publish:
       runs-on: ubuntu-latest
       environment:
         name: github-pages
         url: ${{ steps.deploy.outputs.page_url }}
       steps:
         - uses: actions/checkout@v7
           with:
             fetch-depth: 0
         - uses: lukeshay/docfuse@v0.1.0
         - run: docfuse build
         - uses: actions/upload-pages-artifact@v5
           with:
             path: dist
         - id: deploy
           uses: actions/deploy-pages@v5
   ```

If you changed `build.out`, use that folder for `path`.

The action installs the version you pin it to.

## The date on each page

Each page ends with the date of the last commit to its file. The workflow above gets your full history with `fetch-depth: 0`. Without it, every page would show the date of the latest commit.

If your docs aren't in a Git repository, or a file has changes you haven't committed, the date is when the file last changed.

To hide the date, add this to [`custom.css`](../01-basics/04-styling.md):

```css title="docs/custom.css"
.last-modified {
  display: none;
}
```

## Other hosts

A built site is a folder of ordinary files, so any web host works. Run `docfuse build` and upload the folder.
