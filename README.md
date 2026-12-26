# docfuse

[![release](https://github.com/lukeshay/docfuse/actions/workflows/release.yml/badge.svg)](https://github.com/lukeshay/docfuse/actions/workflows/release.yml)

A simple Markdown documentation generator, written in [Blood](https://blood-lang.org). Read the [documentation](https://lukeshay.github.io/docfuse) for more information.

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

Raw HTML in a page is published as it is, so only build docs you trust.

## Development

You need Blood 0.0.20 and Clang 16 or newer.

```sh
blood pkg fetch
blood test
blood build docfuse.main -o ./docfuse
python3 test/e2e.py
```

The page's HTML is in `src/page.blood`. After changing its classes, rebuild the Tailwind CSS with [Bun](https://bun.sh) and commit `src/styles.blood`:

```sh
cd assets && bun install && bun run build
```

### Releasing

1. Run the **Prepare release** workflow from the Actions tab. It works out the next version and opens a PR that updates `package.blood` and `CHANGELOG.md`. Run it again to add anything merged since.
2. On the PR, choose **Approve workflows to run**, as GitHub doesn't start checks on its own for PRs that a workflow opens.
3. Merge it. The **Release** workflow builds and tests every platform, then tags, publishes, and updates the Homebrew tap and the documentation site.

Updating the tap needs a `HOMEBREW_TAP_KEY` secret: the private half of a deploy key with write access to [`lukeshay/homebrew-tap`](https://github.com/lukeshay/homebrew-tap).

If any build fails, nothing is published. Run **Release** by hand to try again.

The version comes from the [conventional commits](https://www.conventionalcommits.org) since the last release, which are the PR titles:

| Change | Before 1.0 | From 1.0 |
|---|---|---|
| Breaking (`feat!:`) | minor | major |
| `feat:` | minor | minor |
| Anything else | patch | patch |

To choose the version yourself, such as `1.0.0`, enter it when you start **Prepare release**.

## License

[Apache 2.0](LICENSE)
