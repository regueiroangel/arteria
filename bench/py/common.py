"""Shared by the Python versions: loads the trailer's own compose_epic.py (read only) and cuts its loop body into a function."""
import importlib.util
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # never leave a __pycache__ in the trailer's repo
SRC = Path(os.environ.get("UTK_DIR", Path.home() / "under-the-keycaps")) / "tools/trailer/compose_epic.py"
spec = importlib.util.spec_from_file_location("compose_epic", SRC)
ce = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ce)
Image, ImageDraw = ce.Image, ce.ImageDraw
W, H, FPS = ce.W, ce.H, ce.FPS


def load(folder, segfile):
    segs = json.loads(Path(segfile).read_text())
    names = {s["src"] for s in segs} | {s["wipe"]["src2"] for s in segs if "wipe" in s}
    return {n: ce.Shot(folder, n) for n in sorted(names)}, segs


def locate(segs, n):
    for s in segs:
        if n < s["n"]:
            return s, n
        n -= s["n"]
    raise IndexError(n)


_wvig = None


def background_design(fr, dark):
    """The design change: nothing sharp is left after this blur, so do it at an eighth of the size and blow up the result."""
    small = fr.resize((27, 48), Image.BILINEAR).resize((135, 240), Image.BICUBIC).filter(ce.ImageFilter.GaussianBlur(2.5))
    return Image.blend(small, Image.new("RGB", small.size, ce.INK), dark).resize((W, H), Image.BICUBIC)


background = background_design if os.environ.get("DESIGN") else ce.background


def frame(shots, s, i):
    """The body of compose_epic.render()'s loop, line for line, for the modes these segments use (wide)."""
    global _wvig
    if _wvig is None:
        _wvig = ce.wide_vignette()
    src = shots[s["src"]]
    fr = src.frame(ce.src_index(s, i))
    pz, sh, hflash = ce.punch_amount(s.get("hits", []), i)
    z0, z1 = s.get("zoom", [1.0, 1.0])
    zoom = (z0 + (z1 - z0) * i / max(1, s["n"])) + pz
    assert s.get("mode", "wide") == "wide" and "wipe" not in s and s.get("logo") is None
    if "focus" in s:
        cx, cy = src.cursor(s["focus"])
    else:
        cx, cy = s.get("cx", 320), s.get("cy", 180)
    main = ce.wide_view(fr, s.get("scale", ce.BASE) * zoom, cx, cy, sh).convert("RGBA")
    main.alpha_composite(_wvig)
    canvas = background(fr, 0.93).convert("RGBA")
    canvas.paste(main.convert("RGB"), (0, ce.WIDE_Y))
    img = ce.bloom(canvas.convert("RGB"), s.get("bloom", 0.5)).convert("RGBA")
    lv = ce.dark_level(s, i)
    if lv < 1.0:
        img = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), img, max(0.0, lv))
    fl = s.get("flash")
    f_a = hflash
    if fl and 0 <= i - fl[0] < fl[1]:
        f_a = max(f_a, 0.95 * (1 - (i - fl[0]) / fl[1]) ** 1.5)
    if f_a > 0:
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 248, 226, int(255 * f_a))))
    for wd in s.get("words", []):
        if i >= wd["at"] and (wd.get("until") is None or i < wd["until"]) and lv > 0.05:
            ce.draw_word(img, wd, i)
    return img.convert("RGB")


X264 = ["-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]


def encoder(out):
    """The trailer's own encoder settings. With out == 'raw' the pixels are thrown away, to time the drawing alone."""
    import subprocess
    if out == "raw":
        return subprocess.Popen(["cat"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL)
    if out.endswith(".rgb"):
        return subprocess.Popen(["dd", "bs=1M", f"of={out}", "status=none"], stdin=subprocess.PIPE)
    return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", *X264, out], stdin=subprocess.PIPE)
