#!/bin/bash
# Builds the film. Usage: ./make.sh v01          film, sound, check, render, copies in versions/
#                         ./make.sh v01 measure  first times every frame on one core (a few minutes; needs an NVIDIA card), and the whole render (CPU, GPU) and the drawing alone three times each. Do it on a computer that is doing nothing else
set -eo pipefail; cd "$(dirname "$0")"; B=../bin/arteria; T=../.tmp; mkdir -p $T versions
build() { python3 build_film.py; $B check arteria.json | tee $T/check.txt; grep -q ", 0 warnings$" $T/check.txt || { echo "stopped: fix the warnings first"; exit 1; }; }
build; python3 sound/score.py
if [ "$2" = measure ]; then
  $B render arteria.json --draw-only --jobs 1 --timings data/ms.json
  middle() { for i in 1 2 3; do "$@" | sed 's/.* video in \([0-9.]*\) s.*/\1/'; done | tee /dev/stderr | sort -n | sed -n 2p; }
  python3 figures.py "$(middle $B render arteria.json -o $T/time.mp4)" "$(middle $B render arteria.json --draw-only)" "$(middle $B render arteria.json -o $T/time.mp4 --gpu)"; build
fi
$B render arteria.json -o "versions/$1.mp4"
cp arteria.json "versions/$1.json"
# The one to post is versions/$1.mp4. The copy that goes into git is smaller: a million points a frame leave the encoder little to save.
ffmpeg -v error -y -i "versions/$1.mp4" -c:v libx264 -preset medium -tune animation -crf 25 -c:a copy -movflags +faststart arteria.mp4; ls -l "versions/$1.mp4" arteria.mp4
