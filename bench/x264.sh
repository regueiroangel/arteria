#!/bin/bash
# x264.sh REF NAME ARGS...: encodes REF (lossless) with x264 ARGS; prints seconds, bytes and VMAF (mean, 1st percentile) and PSNR-Y.
r=$1; n=$2; shift 2; o=$(mktemp -d); s=$(date +%s.%N)
ffmpeg -v error -y -i "$r" -an -c:v libx264 "$@" -pix_fmt yuv420p "$o/o.mp4"; e=$(date +%s.%N)
ffmpeg -v error -i "$o/o.mp4" -i "$r" -lavfi "[0:v][1:v]libvmaf=n_threads=8:n_subsample=3:feature=name=psnr:log_fmt=json:log_path=$o/v.json" -f null -
python3 - "$n" "$o" "$s" "$e" "$*" <<'P'
import json,sys,os
n,o,s,e,a=sys.argv[1:]; f=[x['metrics'] for x in json.load(open(o+'/v.json'))['frames']]; v=sorted(x['vmaf'] for x in f)
print(f"{n:22} {float(e)-float(s):5.1f} s  {os.path.getsize(o+'/o.mp4')/1e6:6.2f} MB  VMAF {sum(v)/len(v):6.2f}  worst 1% {v[len(v)//100]:6.2f}  PSNR-Y {sum(x['psnr_y'] for x in f)/len(f):5.2f}  {a}")
P
rm -r "$o"
