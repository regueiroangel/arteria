"""The five seconds of scene.json with MoviePy 2 and its own clips, the way its guide does it."""
import sys
from moviepy import ColorClip, CompositeVideoClip, ImageClip, TextClip, VideoClip
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
FONT = sys.argv[1]; OUT = sys.argv[2]
io = lambda k: 4 * k ** 3 if k < 0.5 else 1 - (-2 * k + 2) ** 3 / 2
out3 = lambda k: 1 - (1 - min(1, max(0, k))) ** 3
def card_x(t): return 700 * (1 - io(t / 1.5)) if t < 1.5 else 0 if t < 3.5 else -200 * io(min(1, (t - 3.5) / 1.5))
def picture(w, h, draw):
    im = Image.new("RGBA", (w, h)); draw(im); return np.array(im)
def rounded(w, h, r, c): return picture(w, h, lambda im: ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), r, c))
shade = Image.new("RGBA", (1200, 800)); ImageDraw.Draw(shade).rounded_rectangle((125, 125 + 24, 1074, 654 + 24), 24, (20, 10, 12, 64)); shade = shade.filter(ImageFilter.GaussianBlur(30))
ImageDraw.Draw(shade).rounded_rectangle((125, 125, 1074, 654), 24, "#e3142b")
ImageDraw.Draw(shade).multiline_text((200, 262), "An AI made\nthis video.", "#f4ebdf", ImageFont.truetype(FONT, 110), spacing=14)
clips = [ColorClip((1920, 1080), (244, 235, 223), duration=5)]
x = 110
for i, w in enumerate("The same five seconds".split()):
    c = TextClip(FONT, w, font_size=120, color="#140a0c", margin=(0, 30), duration=5)
    f = lambda t, i=i: out3((t - i * 0.08) / 0.5)
    clips.append(c.with_position(lambda t, x=x, f=f: (x, 70 + (1 - f(t)) * 60)).with_mask(c.mask.transform(lambda gf, t, f=f: gf(t) * f(t)))); x += c.w + 36
clips.append(ImageClip(np.array(shade), duration=5).with_position(lambda t: (855 - 125 + card_x(t), 170)))
big = ImageFont.truetype(FONT, 260); seen = {}
def number(t):
    n = f"{min(1, max(0, (t - 0.5) / 4)) * 300:.0f}"
    if n not in seen: im = Image.new("RGB", (740, 300), "#f4ebdf"); ImageDraw.Draw(im).text((0, 0), n, "#e3142b", big); seen.clear(); seen[n] = np.array(im)
    return seen[n]
clips.insert(1, VideoClip(number, duration=5).with_position((110, 420)))
clips.append(ImageClip(rounded(1700, 40, 20, "#dcd2c6"), duration=5).with_position((110, 940)))
def full(t): im = Image.new("RGB", (1700, 40), "#dcd2c6"); ImageDraw.Draw(im).rounded_rectangle((0, 0, 40 + 1660 * min(1, max(0, (t - 0.5) / 4)) - 1, 39), 20, "#e3142b"); return np.array(im)
clips.append(VideoClip(full, duration=5).with_position((110, 940)))
CompositeVideoClip(clips, size=(1920, 1080)).write_videofile(OUT, fps=60, codec="libx264", preset="medium", ffmpeg_params=["-crf", "20", "-pix_fmt", "yuv420p"], audio=False, logger=None)
