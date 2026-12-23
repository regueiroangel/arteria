#!/usr/bin/env bash
# Every measurement of phase 1, one after another on an otherwise idle machine. Results: results/phase1.jsonl
set -euo pipefail
cd "$(dirname "$0")"; . ../env.sh; T=$PWD/../.tmp; SH=$PWD/shots; SG=$PWD/seg5.json; R=results/phase1.jsonl; mkdir -p results; : > $R
export LD_LIBRARY_PATH=$PWD/../.tools/wgpu/lib:${LD_LIBRARY_PATH:-} TMPDIR=$T
FONT=${UTK_FONT:-$HOME/under-the-keycaps/assets/fonts/m5x7.ttf}
X="ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -movflags +faststart"
m() { local n=$1 name=$2; shift 2; python3 measure.py --runs $n --name "$name" --json $R -- "$@"; }
echo "== five seconds to MP4 (300 frames, 1080x1920, x264 slow crf 15)"
m 3 "mp4 python original"        python3 py/original.py $SH $SG $T/o.mp4
m 5 "mp4 python parallel"        python3 py/parallel.py $SH $SG $T/o.mp4
m 5 "mp4 blood same algorithm"   bash -c "$T/proto $SH proto | $X $T/o.mp4"
m 5 "mp4 blotion (less work)"    ./blotion/blotion.sh render $T/trailer $T/o.mp4 --crf 15 --preset slow -- $FONT $SH
m 5 "mp4 python parallel design" env DESIGN=1 python3 py/parallel.py $SH $SG $T/o.mp4
m 5 "mp4 blood design"           env DESIGN=1 bash -c "$T/proto $SH proto | $X $T/o.mp4"
m 5 "encoder alone"              bash -c "$X $T/o.mp4 < $T/a.rgb"
echo "== drawing only, pixels thrown away"
m 3 "draw python original"        python3 py/original.py $SH $SG raw
m 5 "draw python parallel"        python3 py/parallel.py $SH $SG raw
m 5 "draw blood same algorithm"   bash -c "$T/proto $SH proto | cat > /dev/null"
m 5 "draw python parallel design" env DESIGN=1 python3 py/parallel.py $SH $SG raw
m 5 "draw blood design"           env DESIGN=1 bash -c "$T/proto $SH proto | cat > /dev/null"
echo "== one loose frame to PNG, from a cold process"
m 10 "still python"               python3 py/parallel.py --still 45 $SH $SG $T/s.png
m 10 "still blood same algorithm" $T/proto still 45 $SH proto $T/s.png
m 10 "still blotion (1-frame mp4)" ./blotion/blotion.sh render $T/trailer $T/s.mp4 --crf 15 --preset slow --frames 45-45 -- $FONT $SH
m 10 "still python design"        env DESIGN=1 python3 py/parallel.py --still 45 $SH $SG $T/s.png
m 10 "still blood design"         env DESIGN=1 $T/proto still 45 $SH proto $T/s.png
