#!/bin/sh
# Runs docfuse once without installing it: `run.sh build`. Set DOCFUSE_VERSION to choose the version.
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
curl -fsSL --retry 3 -o "$tmp/install.sh" https://github.com/lukeshay/docfuse/releases/latest/download/install.sh
DOCFUSE_DIR=$tmp sh "$tmp/install.sh" >&2
"$tmp/docfuse" "$@"
