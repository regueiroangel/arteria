#!/bin/sh
# Installs the latest arteria release for the current user. No root needed.
#   curl -fsSL https://raw.githubusercontent.com/regueiroangel/arteria/main/install.sh | sh
set -eu

# The whole script is one function, so a download cut in half runs nothing.
main() {
    base=https://github.com/regueiroangel/arteria/releases/latest/download
    case "$(uname -s) $(uname -m)" in
        "Linux x86_64") name=arteria-linux-x86_64 ;;
        "Darwin arm64") name=arteria-macos-arm64 ;;
        *) echo "There is no arteria build for $(uname -s) $(uname -m)." >&2; exit 1 ;;
    esac
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    echo "Downloading $name..."
    curl -fL --proto '=https' --progress-bar -o "$tmp/$name.tar.gz" "$base/$name.tar.gz"
    curl -fsSL --proto '=https' -o "$tmp/SHA256SUMS.txt" "$base/SHA256SUMS.txt"
    (
        cd "$tmp"
        grep "  $name.tar.gz\$" SHA256SUMS.txt >sum
        if command -v sha256sum >/dev/null; then sha256sum -c sum >/dev/null; else shasum -a 256 -c sum >/dev/null; fi
    )
    tar -C "$tmp" -xzf "$tmp/$name.tar.gz"
    home=$HOME/.local/share/arteria
    bin=$HOME/.local/bin
    rm -rf "$home"
    mkdir -p "$home" "$bin"
    cp -R "$tmp/$name/." "$home/"
    ln -sf "$home/arteria" "$bin/arteria"
    "$bin/arteria" --help >/dev/null
    echo "Installed arteria in $home (with SKILL.md, examples and agent skills in skills/). Try: arteria --help"
    if ! command -v ffmpeg >/dev/null; then
        if [ "$(uname -s)" = Darwin ] && command -v brew >/dev/null; then
            brew install ffmpeg
        else
            echo "arteria needs ffmpeg for video. Install it:"
            echo "  Fedora: sudo dnf install ffmpeg-free    Debian, Ubuntu: sudo apt install ffmpeg"
            echo "  Arch: sudo pacman -S ffmpeg             macOS: brew install ffmpeg"
        fi
    fi
    case ":$PATH:" in
        *":$bin:"*) ;;
        *)
            case "${SHELL:-}" in */zsh) rc=$HOME/.zshrc ;; */bash) rc=$HOME/.bashrc ;; *) rc=$HOME/.profile ;; esac
            line='export PATH="$HOME/.local/bin:$PATH"'
            grep -qxF "$line" "$rc" 2>/dev/null || printf '\n%s\n' "$line" >>"$rc"
            echo "Open a new terminal before you run it." ;;
    esac
}
main
