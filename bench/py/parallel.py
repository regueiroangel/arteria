"""Version 2: the same drawing spread over every core, into one encoder in order.
Workers write into shared memory: sending 6 MB frames through a multiprocessing pipe was measurably slower.
parallel.py SHOTS SEGMENTS OUT.mp4|raw [WORKERS]   or   parallel.py --still N SHOTS SEGMENTS OUT.png"""
import mmap
import multiprocessing as mp
import os
import sys

from common import H, W, encoder, frame, load, locate

FRAME = W * H * 3


def worker(shots, segs, buf, total, nxt, free, done):
    while True:
        slot = free.get()  # a buffer first, a frame number second: the frame everyone waits for always has a buffer
        with nxt.get_lock():
            n = nxt.value
            nxt.value += 1
        if n >= total:
            return
        buf[slot * FRAME:(slot + 1) * FRAME] = frame(shots, *locate(segs, n)).tobytes()
        done.put((n, slot))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--still":
        shots, segs = load(a[2], a[3])
        frame(shots, *locate(segs, int(a[1]))).save(a[4])
        sys.exit()
    folder, segfile, out = a[:3]
    workers = int(a[3]) if len(a) > 3 else os.cpu_count()
    shots, segs = load(folder, segfile)
    total = sum(s["n"] for s in segs)
    enc = encoder(out)
    ctx = mp.get_context("fork")
    slots = workers * 2
    buf = mmap.mmap(-1, FRAME * slots)
    nxt, free, done = ctx.Value("q", 0), ctx.SimpleQueue(), ctx.SimpleQueue()
    for k in range(slots):
        free.put(k)
    crew = [ctx.Process(target=worker, args=(shots, segs, buf, total, nxt, free, done), daemon=True) for _ in range(workers)]
    for p in crew:
        p.start()
    view, held = memoryview(buf), {}
    for want in range(total):
        while want not in held:
            n, slot = done.get()
            held[n] = slot
        slot = held.pop(want)
        enc.stdin.write(view[slot * FRAME:(slot + 1) * FRAME])
        free.put(slot)
    enc.stdin.close()
    enc.wait()
