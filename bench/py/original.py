"""Version 1: the trailer script exactly as it is. Only its audio mix and final mux are skipped, so every version does the same work.
original.py SHOTS SEGMENTS OUT.mp4"""
import subprocess
import sys

folder, segfile, out = sys.argv[1:4]
from common import ce, load  # noqa: E402

shots, segs = load(folder, segfile)
real_popen = subprocess.Popen


class NoRun:
    """subprocess, minus the two ffmpeg calls that mix and mux the audio."""
    PIPE = subprocess.PIPE

    @staticmethod
    def run(*a, **k):
        return None

    @staticmethod
    def Popen(cmd, **k):
        if out == "raw":
            return real_popen(["cat"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL)
        if out.endswith(".rgb"):
            return real_popen(["dd", "bs=1M", f"of={out}", "status=none"], stdin=subprocess.PIPE)
        return real_popen(cmd[:-1] + [out], **k)


ce.subprocess = NoRun
ce.Path.unlink = lambda self, *a, **k: None
ce.render(shots, segs, "none.wav", out)
