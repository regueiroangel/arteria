#!/bin/bash
# The same five seconds (scene.json) with each tool, whole command from start to finished MP4, all with x264 medium crf 20.
# Usage: ./run.sh arteria|gpu|draw|remotion|remotion16|moviepy [RUNS]; draw makes the 300 frames and does not encode them. Needs, once: npm install in a copy of remotion/ at ../../.tools/compare/remotion, and moviepy 2.2.1 in ../../.tools/venv.
cd "$(dirname "$0")"; A=../..; T=$A/.tmp; o=$PWD/$T/cmp_$1.mp4
CH=$(ls ~/.cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell | tail -1)
remotion() { cp remotion/index.jsx $A/.tools/compare/remotion/; (cd $A/.tools/compare/remotion && npx remotion render index.jsx scene "$o" --browser-executable="$CH" --crf=20 --x264-preset=medium --log=error "$@"); }
for _ in $(seq ${2:-3}); do s=$(date +%s.%N)
  case $1 in
    arteria) $A/bin/arteria render scene.json -o "$o" ;;
    gpu) $A/bin/arteria render scene.json -o "$o" --gpu ;;
    draw) $A/bin/arteria render scene.json --draw-only ;;
    remotion) remotion ;;
    remotion16) remotion --concurrency=16 ;;
    moviepy) $A/.tools/venv/bin/python scene_moviepy.py $A/engine/fonts/display.ttf "$o" ;;
  esac > /dev/null || exit 1
  python3 -c "import time;print('$1', round(time.time()-$s,2), 's')"; done
