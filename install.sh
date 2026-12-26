#!/bin/sh
# Installs gocden from its GitHub releases.
#
#   curl -fsSL https://github.com/lukeshay/gocden/releases/latest/download/install.sh | sh
#
# Options (pass after `sh -s --`), or the variable in brackets:
#   --version X.Y.Z   version to install, default latest   [GOCDEN_VERSION]
#   --dir PATH        where to put it, default ~/.local/bin [GOCDEN_DIR]
set -eu

REPO=lukeshay/gocden

die() { echo "install: $*" >&2; exit 1; }

fetch() { curl -fsSL --retry 3 -o "$tmp/$1" "$base/$1" || die "could not download $1 for ${version:-the latest release}"; }

main() {
    version=${GOCDEN_VERSION:-}
    dir=${GOCDEN_DIR:-${HOME:-}/.local/bin}
    while [ $# -gt 0 ]; do
        [ $# -ge 2 ] || die "$1 needs a value"
        case $1 in
            --version) version=$2 ;;
            --dir) dir=$2 ;;
            *) die "unknown option $1" ;;
        esac
        shift 2
    done
    version=${version#v}
    case $version in *[!0-9.]*) die "bad version $version" ;; esac

    command -v curl >/dev/null || die "curl is required"
    case $(uname -s) in Linux) os=linux ;; Darwin) os=macos ;; MINGW* | MSYS* | CYGWIN*) die "use install.ps1 on Windows" ;; *) die "unsupported system $(uname -s)" ;; esac
    case $(uname -m) in x86_64 | amd64) arch=x64 ;; aarch64 | arm64) arch=arm64 ;; *) die "unsupported CPU $(uname -m)" ;; esac
    # Under Rosetta, uname says x86_64 on Apple silicon.
    if [ $os = macos ] && [ "$(sysctl -n hw.optional.arm64 2>/dev/null)" = 1 ]; then arch=arm64; fi
    [ $os-$arch != macos-x64 ] || die "Intel Macs are not supported"

    host=${GOCDEN_HOST:-https://github.com}
    if [ -n "$version" ]; then
        base=$host/$REPO/releases/download/v$version
    else
        base=$host/$REPO/releases/latest/download
    fi

    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    trap 'exit 1' HUP INT TERM
    archive=gocden-$os-$arch.tar.gz
    fetch checksums.txt
    fetch "$archive"
    want=$(awk -v f="$archive" '$2 == f { print $1 }' "$tmp/checksums.txt")
    if command -v sha256sum >/dev/null; then got=$(sha256sum < "$tmp/$archive"); else got=$(shasum -a 256 < "$tmp/$archive"); fi
    [ -n "$want" ] && [ "${got%% *}" = "$want" ] || die "checksum mismatch for $archive"

    tar -xzf "$tmp/$archive" -C "$tmp" gocden
    mkdir -p "$dir"
    # Into place in one step, so a running copy is never half-written.
    cp "$tmp/gocden" "$dir/.gocden.$$"
    chmod 755 "$dir/.gocden.$$"
    mv -f "$dir/.gocden.$$" "$dir/gocden"
    echo "Installed $("$dir/gocden" version) to $dir/gocden"
    case ":$PATH:" in *":$dir:"*) ;; *) echo "Add $dir to your PATH to use it." ;; esac
}

main "$@"
