#!/usr/bin/env bash
# Re-records the raw shots the trailer needs (g1, g2, g4), with the same arguments as the trailer's own record_epic.sh.
# The game runs from a throwaway copy with another name, inside a screenless mutter: the original repo and save are untouched.
set -eo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/bench/shots"
R="${UTK_DIR:-$HOME/under-the-keycaps}"
if [ "$1" = -inside ]; then
  K="--kb=tkl --jump=play --tstatic=8.5 --tat=-1,0.6 --tzoom=1.0"
  rec() { n=$1; f=$2; shift 2
    timeout 400 flatpak run --no-documents-portal --filesystem="$ROOT" org.godotengine.Godot --path "$COPY" --rendering-driver opengl3 --write-movie "$OUT/$n.avi" --fixed-fps 60 --resolution 1280x720 --quit-after "$f" -- --tlog="$OUT/$n.log" "$@" > "$OUT/$n.txt" 2>&1 || echo "failed $n"; }
  rec g1 900 $K --mounted --trailer=limpieza --tstart=2.0 --tdirty=0.5 --tcrit=4,10,16,24
  rec g2 420 $K --mounted --trailer=unmount --tremove=2.0 --tdirty=0.6
  rec g4 600 $K --mounted --trailer=limpieza --tstart=0.3 --tdirty=0.5 --tcrit=3,9,15
  exit
fi
export COPY=$OUT/project; mkdir -p "$COPY"
for d in $(git -C "$R" ls-files | cut -d/ -f1 | sort -u) .godot; do case $d in docs|tools|.github|.claude) ;; *) cp -a --reflink=auto "$R/$d" "$COPY/";; esac; done
sed -i 's/^config\/name=.*/config\/name="UTK arteria bench"/' "$COPY/project.godot"; grep -q 'UTK arteria bench' "$COPY/project.godot"
export XDG_RUNTIME_DIR=/run/user/$UID/bf-shot; mkdir -p -m 700 "$XDG_RUNTIME_DIR"
dbus-run-session -- mutter --headless --wayland --virtual-monitor 1920x1080 -- bash "$(realpath "$0")" -inside > "$OUT/mutter.txt" 2>&1 || true
rm -rf "$COPY" "$HOME/.var/app/org.godotengine.Godot/data/godot/app_userdata/UTK arteria bench"
ls -la "$OUT"
