#!/bin/bash
# Builds bin/arteria. Needs Blood 0.0.19 (https://github.com/anomalyco/blood).
cd "$(dirname "$(readlink -f "$0")")/engine" && . ../env.sh && mkdir -p ../bin && blood pkg fetch && blood build arteria.cli.main --release -o ../bin/arteria "$@"
