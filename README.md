# docfuse

[![release](https://github.com/lukeshay/docfuse/actions/workflows/release.yml/badge.svg)](https://github.com/lukeshay/docfuse/actions/workflows/release.yml)

A simple Markdown documentation generator. Read the [documentation](https://lukeshay.github.io/docfuse) for more information.

## Install

On Linux or macOS:

```sh
curl -fsSL https://github.com/lukeshay/docfuse/releases/latest/download/install.sh | sh
```

This installs to `~/.local/bin`. To choose the version or folder, end it with `| sh -s -- --version 0.1.0 --dir /usr/local/bin`.

With Homebrew, on Linux or an Apple silicon Mac:

```sh
brew install lukeshay/tap/docfuse
```

On Windows, in PowerShell:

```powershell
irm https://github.com/lukeshay/docfuse/releases/latest/download/install.ps1 | iex
```

This installs to `%LOCALAPPDATA%\Programs\docfuse` and adds it to your `PATH`.

There are builds for Linux (x64, arm64), macOS on Apple silicon, and Windows (x64).

In GitHub Actions:

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: lukeshay/docfuse@v0.1.0
  - run: docfuse build
```

## Use

| Command | What it does |
|---|---|
| `docfuse init` | Creates `docfuse.toml` |
| `docfuse build` | Builds the site |
| `docfuse serve` | Serves the built site |
| `docfuse dev` | Builds and serves the site, and rebuilds it when a page changes |
| `docfuse version` | Prints the version |

`--cwd <path>` picks the project folder, and `--verbose` shows each file that's built and served.

To change how a site looks, add a `custom.css` to your docs folder: see [Styling](docs/01-basics/04-styling.md).

Raw HTML in a page is published as it is, so only build docs you trust.

## Development

You need [Blood](https://blood-lang.org) 0.0.27 and Clang 16 or newer.

```sh
blood pkg fetch
blood test
blood build docfuse.main -o ./docfuse
python3 test/e2e.py
```

The page's HTML is in `src/page.blood`, and its CSS in `src/styles.blood`.

### Releasing

The **Release** workflow runs on every push to `main`. It keeps a release PR open that updates `package.blood` and `CHANGELOG.md` with everything merged since the last release.

1. On the release PR, choose **Approve workflows to run**, as GitHub doesn't start checks on its own for PRs that a workflow opens. Each update to the PR needs this again.
2. Merge it. The workflow then builds and tests every platform, tags, publishes, and updates the Homebrew tap and the documentation site.

Updating the tap needs a `HOMEBREW_TAP_KEY` secret: the private half of a deploy key with write access to [`lukeshay/homebrew-tap`](https://github.com/lukeshay/homebrew-tap).

The action is listed on the [GitHub Marketplace](https://github.com/marketplace?type=actions). GitHub only allows the first listing by hand: edit the latest release, tick **Publish this Action to the GitHub Marketplace** and save. Later releases should be added on their own. If one is missing, do the same for it.

If any build fails, nothing is published. Run **Release** by hand to try again.

The version comes from the [conventional commits](https://www.conventionalcommits.org) since the last release, which are the PR titles:

| Change | Before 1.0 | From 1.0 |
|---|---|---|
| Breaking (`feat!:`) | minor | major |
| `feat:` | minor | minor |
| Anything else | patch | patch |

To choose the version yourself, such as `1.0.0`, enter it when you run **Release** by hand. Later merges keep it, unless the commits call for a higher one.

## License

[Apache 2.0](LICENSE)
