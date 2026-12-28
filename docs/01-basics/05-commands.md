---
title: Commands
section: Basics
description: Every docfuse command and option.
---

# Commands

| Command           | What it does                                                    |
| ----------------- | --------------------------------------------------------------- |
| `docfuse init`    | Creates `docfuse.toml`, unless there already is one             |
| `docfuse dev`     | Builds and serves the site, and rebuilds and reloads it when a page or the config changes |
| `docfuse build`   | Builds the site                                                 |
| `docfuse serve`   | Serves the site you last built                                  |
| `docfuse schema`  | Prints the [JSON Schema](03-configuration.md#editor-support) for `docfuse.toml` |
| `docfuse version` | Prints the version                                              |
| `docfuse help`    | Shows the help                                                  |

| Option         | What it does                                        |
| -------------- | --------------------------------------------------- |
| `--cwd <path>` | Uses the project in this folder, not the current one |
| `--verbose`    | Shows each file that's built and served             |

If a page has a mistake, such as a missing title or a broken link, the build stops and names the file. Your last build is left as it was.

`dev` and `serve` are for previewing. Other devices on your network can open the site while they're running. To publish it, run `docfuse build` and copy the built folder to a web host.
