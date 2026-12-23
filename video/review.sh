#!/bin/bash
# What a reviewer sees: the finished MP4 cut into full frames, sheets at phone size and strips around the cuts, with neutral names.
# Usage: ./review.sh v01 [seconds between frames]
set -e; cd "$(dirname "$0")"; D=../.tmp/review/$1; mkdir -p "$D"; rm -f "$D"/*.png; V="versions/$1.mp4"
cut() { ffmpeg -v error -threads 4 -ss "$(python3 -c "print($1-0.1)")" -i "$V" -vf "fps=30,scale=480:-2,tile=4x3:padding=4:color=gray" -frames:v 1 "$D/cut_at_${1}s.png"; }
export V D; export -f cut
ffmpeg -v error -threads 4 -i "$V" -vf "fps=1/${2:-0.5}:start_time=0,scale=960:-2" "$D/f%03d.png" &
ffmpeg -v error -threads 4 -i "$V" -vf "fps=2,scale=390:-2,tile=6x15:padding=6:color=gray" -frames:v 1 "$D/phone_size_sheet.png" &
printf '%s\n' 3 5.2 9 11 12.5 15.5 17.5 18.5 20 26.3 28 29.7 33.5 37.8 | xargs -P 2 -I{} bash -c 'cut {}'
wait; ls "$D" | wc -l
