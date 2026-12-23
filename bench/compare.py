#!/usr/bin/env python3
"""Compares two raw RGB videos of 1080x1920 frames: largest and mean difference, share of identical samples, PSNR."""
import sys
import numpy as np
F = 1080 * 1920 * 3
a, b = (np.memmap(p, np.uint8, "r") for p in sys.argv[1:3])
assert a.size == b.size, (a.size, b.size)
worst, tot, same, sq = 0, 0.0, 0, 0.0
per = []
for i in range(a.size // F):
    d = np.abs(a[i*F:(i+1)*F].astype(np.int16) - b[i*F:(i+1)*F])
    worst = max(worst, int(d.max())); tot += d.mean(); same += (d == 0).mean(); m = float((d.astype(np.float32)**2).mean()); sq += m
    per.append((m, i, int(d.max())))
n = a.size // F
print(f"{n} frames: max diff {worst}, mean diff {tot/n:.4f}, identical {100*same/n:.2f} %, PSNR {10*np.log10(65025*n/max(sq,1e-9)):.1f} dB")
print("worst frames (mse, frame, max):", sorted(per)[-4:])
