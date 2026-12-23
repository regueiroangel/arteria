#!/usr/bin/env python3
"""Times a command and the memory of its whole process tree (PSS, so shared pages count once; page cache is not counted).
measure.py [--runs N] [--name NAME] [--json FILE] -- COMMAND...   Runs once unmeasured to warm the disk cache, then N times."""
import json
import os
import statistics
import subprocess
import sys
import threading
import time


def tree(root):
    kids = {}
    for p in os.listdir("/proc"):
        if p.isdigit():
            try:
                with open(f"/proc/{p}/stat") as f:
                    kids.setdefault(int(f.read().rsplit(")", 1)[1].split()[1]), []).append(int(p))
            except OSError:
                pass
    out, todo = [], [root]
    while todo:
        p = todo.pop()
        out.append(p)
        todo += kids.get(p, [])
    return out


def pss(pids):
    n = 0
    for p in pids:
        try:
            with open(f"/proc/{p}/smaps_rollup") as f:
                for ln in f:
                    if ln.startswith("Pss:"):
                        n += int(ln.split()[1])
                        break
        except OSError:
            pass
    return n / 1024


def run(cmd, watch):
    t = time.perf_counter()
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL)
    peak = [0.0]
    stop = threading.Event()

    def sample():
        while not stop.wait(0.05):
            peak[0] = max(peak[0], pss(tree(p.pid)))
    th = threading.Thread(target=sample)
    if watch:
        th.start()
    code = p.wait()
    dt = time.perf_counter() - t
    stop.set()
    if watch:
        th.join()
    if code:
        sys.exit(f"failed ({code}): {' '.join(cmd)}")
    return dt, peak[0]


a = sys.argv[1:]
cut = a.index("--")
opt = dict(zip(a[:cut:2], a[1:cut:2]))
cmd = a[cut + 1:]
runs = int(opt.get("--runs", 5))
run(cmd, False)
times = [run(cmd, False)[0] for _ in range(runs)]
mem = run(cmd, True)[1]  # memory in its own run, so sampling does not slow the timed ones
r = {"name": opt.get("--name", cmd[0]), "median_s": round(statistics.median(times), 4), "min_s": round(min(times), 4),
     "max_s": round(max(times), 4), "runs": [round(t, 4) for t in times], "peak_mb": round(mem, 1), "cmd": " ".join(cmd)}
print(f"{r['name']:<34} median {r['median_s']:8.3f} s  (min {r['min_s']:.3f}, max {r['max_s']:.3f})  peak {r['peak_mb']:7.0f} MB")
if "--json" in opt:
    with open(opt["--json"], "a") as f:
        f.write(json.dumps(r) + "\n")
