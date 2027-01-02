#!/bin/bash
# Copies what a download holds into a folder: tools/package.sh PROGRAM FOLDER
set -euo pipefail
program=$(realpath "$1")
mkdir -p "$2"
out=$(cd "$2" && pwd)   # macOS realpath has no -m
cd "$(dirname "$0")/.."
mkdir -p "$out/examples" "$out/licenses"
cp "$program" "$out/"
cp README.md SKILL.md LICENSE THIRD-PARTY-NOTICES.md "$out/"
cp engine/fonts/OFL-*.txt "$out/licenses/"
cp examples/tour.json examples/effects.json examples/formulas.json examples/brief.json examples/sound.json examples/showcase.json examples/shot.png examples/cells.jpg "$out/examples/"
# Agent skills are bundled when present, so a download carries the same guides as the repository.
if [ -d skills ]; then cp -R skills "$out/"; fi
