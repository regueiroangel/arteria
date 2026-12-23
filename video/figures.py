#!/usr/bin/env python3
"""Puts the measured figures in the film: figures.py [RENDER_SECONDS DRAWING_SECONDS GPU_SECONDS]. How long each frame took comes from data/ms.json, the other times from the arguments or from data/numbers.json."""
import json, os, pathlib, re, statistics, sys
here = pathlib.Path(__file__).parent
note, film = here / "data/numbers.json", here / "arteria.json"
n = json.loads(note.read_text()) if note.exists() else {"render_s": 0}
if len(sys.argv) > 3: n["render_s"], n["draw_s"], n["gpu_s"] = (round(float(a), 1) for a in sys.argv[1:4])
ms = json.loads((here / "data/ms.json").read_text())
n |= {"frames": len(ms), "median_ms": round(statistics.median(ms), 1), "slowest_ms": round(max(ms), 1), "one_core_s": round(sum(ms) / 1000, 1), "program_mb": round(os.path.getsize(here / "../bin/arteria") / 1e6, 1)}
t = film.read_text()
def put(pattern, new):
    global t
    t, k = re.subn(pattern, lambda m: m[1] + new + m[2], t)
    assert k == 1, pattern
SECONDS = len(ms) / 60
# How fast: both count at the same speed, so the shorter one stops first. The whole track is the length of the film.
for name, v in (("gpu", n["gpu_s"]), ("cpu", n["render_s"])):
    end = round(27 + 1.5 * v / max(n["gpu_s"], n["render_s"]), 2)
    put(rf'("//": "{name} seconds", .*?"value": \[\[27, 0\], \[)[\d.]+, [\d.]+(, "linear"\]\])', f"{end:g}, {v:.1f}")
    put(rf'("//": "{name} bar", .*?"w": \[\[27, 40\], \[)[\d.]+, [\d.]+(, "linear"\]\])', f"{end:g}, {810 * v / SECONDS:.0f}")
# The other tools, from bench/compare/results.json: the fastest run of each.
best = {k: min(v) for k, v in json.loads((here / "../bench/compare/results.json").read_text()).items()}
n["compare_s"] = {k: round(best[k], 1) for k in ("arteria", "remotion", "moviepy")}
for name, v in n["compare_s"].items():
    k = v / max(n["compare_s"].values()); end = f"{30.4 + 1.5 * k:.3g}" if k == 1 else f"{30.4 + 1.5 * k:.2f}"; w = 880 * k
    put(rf'("//": "{name} bar", .*?"w": \[\[30.4, 0\], \[)[\d.]+, [\d.]+(, "linear"\]\])', f"{end}, {w:.0f}")
    put(rf'("//": "{name} lap", .*?"value": \[\[30.4, 0\], \[)[\d.]+, [\d.]+(, "linear"\]\], "x")', f"{end}, {v:.1f}")
    put(rf'("//": "{name} lap", .*?"x": \[\[30.4, 650\], \[)[\d.]+, [\d.]+(, "linear"\]\])', f"{end}, {650 + w:.0f}")
put(r'("text": ")[\d.]+( MB, plus ffmpeg)', f"{n['program_mb']:.1f}")
put(r'(this video lasts: )[\d,]+( frames at 1080p60)', f"{len(ms):,}")
# The chart: a dot on the slowest frame, its name above it, on the side with more room.
top = ms.index(max(ms)); x = f"{130 + 1660 * (top + 0.5) / len(ms):.0f}"
put(r'("//": "peak", "text": ")[^"]*(")', f"slowest {max(ms):.0f} ms, motion blur")
put(r'("//": "peak dot", "x": )[\d.]+(,)', x)
put(r'("//": "peak".*?"anchor": "bottom-)\w+(")', "right" if top > len(ms) / 2 else "left")
put(r'("//": "peak", .*?"x": )[\d.]+(,)', x)
put(r'("//": "typical", "text": ")[^"]*(")', f"{n['median_ms']:.0f} ms")
line = 878 - 560 * 100 / max(ms)
put(r'("//": "scale", .*?"y": )[\d.]+(, )', f"{line:.0f}")
put(r'("//": "scale name", .*?"y": )[\d.]+(, )', f"{line - 17:.0f}")
put(r'(The GPU only encodes. Drawing takes )[\d.]+( s on 16 CPU threads)', f"{n['draw_s']:.1f}")
film.write_text(t)
note.write_text(json.dumps(n) + "\n")
print(n)
