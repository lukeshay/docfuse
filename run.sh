#!/bin/sh
# Runs gocden once without installing it: `run.sh build`. Set GOCDEN_VERSION to choose the version.
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
curl -fsSL --retry 3 -o "$tmp/install.sh" https://github.com/lukeshay/gocden/releases/latest/download/install.sh
GOCDEN_DIR=$tmp sh "$tmp/install.sh" >&2
"$tmp/gocden" "$@"
