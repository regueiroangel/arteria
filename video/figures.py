#!/usr/bin/env python3
"""Keeps the measured figures: figures.py RENDER_SECONDS DRAWING_SECONDS GPU_SECONDS. What they are goes to data/numbers.json, together with
how long each frame took (data/ms.json) and what the program weighs. build_film.py puts them in the film; nothing is typed in there."""
import json, os, pathlib, statistics, sys
here = pathlib.Path(__file__).resolve().parent
note = here / "data/numbers.json"
n = json.loads(note.read_text())
n["render_s"], n["draw_s"], n["gpu_s"] = (round(float(a), 1) for a in sys.argv[1:4])
ms = json.loads((here / "data/ms.json").read_text())
n |= {"frames": len(ms), "median_ms": round(statistics.median(ms), 1), "slowest_ms": round(max(ms), 1), "one_core_s": round(sum(ms) / 1000, 1), "program_mb": round(os.path.getsize(here / "../bin/arteria") / 1e6, 1)}
# What Remotion needs on the disk: its packages, and the browser it draws with. Left as it was when they are not installed here.
size = lambda d: sum(f.lstat().st_size for f in d.rglob("*") if f.is_file() and not f.is_symlink())
parts = [here / "../.tools/compare/remotion/node_modules", *sorted((pathlib.Path.home() / ".cache/ms-playwright").glob("chromium_headless_shell-*"))[-1:]]
if len(parts) == 2 and all(p.is_dir() for p in parts): n["remotion_mb"] = round(sum(map(size, parts)) / 1e6)
n.pop("compare_s", None)
note.write_text(json.dumps(n) + "\n")
print(n)
