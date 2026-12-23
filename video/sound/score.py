#!/usr/bin/env python3
"""The score of the launch film, "One drop". Everything is worked out here with numpy: no samples, no presets, no plug-ins. Released as CC0.

  python3 score.py            writes score.wav
  python3 score.py stems      writes the parts as well, to listen to them alone

It is one piece in D minor at 150 beats a minute, a bar is 1.6 s. It is felt at half that speed: the band plays
low and slow, two steps to a bar, and leaves the hurry to the picture. Its rhythm is a heart, its theme two broad notes to a bar:

  0.0   the claim      a stroke on the first frame, then the wheel of words and a liquid that changes its shape
  1.6   without        two blows, and the engine starts
  3.2   the file       a piano, a heart, and a low string that opens
  6.4   the artery     G minor, A: slow drums of skin, a growling bass, a choir of men, and a breath
  9.6   the gallery    the theme with everything; each picture has a colour of its own
 19.2   the rush       one long chord of A, a drum for each picture
 20.8   the heart      nothing. Then a heart from near by, a piano, a cello
 27.2   fast, light    the engine again, until the race is won. There it stops: a clock, a heart and a piano while people read. A small drop, a very large one
 40.4   the name       where A should fall back to D minor it goes to B flat, then C, then D major

When a picture moves in build_film.py its sound moves with it: the times come from cues.json."""
import json, pathlib, sys, wave
import numpy as np

here = pathlib.Path(__file__).resolve().parent
sheet = json.loads((here / "cues.json").read_text())
CUES, BEAT, T = sheet["cues"], sheet["beat"], sheet["length"]
BAR, S16 = 4 * BEAT, BEAT / 4
def when(what): return [c["at"] for c in CUES if c["what"] == what]
def one(what): return when(what)[0]

SR = 48000
N = int(round(T * SR))
rng = np.random.default_rng(3)
BUSES = ("drums", "bass", "music", "lead", "fx", "near", "hall", "room", "echo")
bus = {k: np.zeros((N, 2)) for k in BUSES}

# ---------------------------------------------------------------- the desk

def tt(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440.0 * 2 ** ((np.asarray(m, float) - 69) / 12)
def two(s): return np.stack([s, s], 1) if s.ndim == 1 else s
def put(where, s, at, vol=1.0, pan=0.0, hall=0.0, room=0.0, echo=0.0):
    """Lays a sound on a bus. `at` is where it begins, -1 to 1 is left to right."""
    i, s = int(round(at * SR)), two(s)
    if i < 0: s, i = s[-i:], 0
    s = s[:max(0, N - i)]
    if not len(s): return
    g = np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.4142 * vol
    s = s * g
    bus[where][i:i + len(s)] += s
    for name, v in (("hall", hall), ("room", room), ("echo", echo)):
        if v: bus[name][i:i + len(s)] += s * v
def back(s, at, *a, **k): put(a[0], s, at - len(s) / SR, *a[1:], **k)   # so that it ends at `at`

def env(d, a=0.005, r=0.05, hold=None):
    t = tt(d); return np.clip(t / a, 0, 1) * np.clip((d - t) / r, 0, 1)
def curve(d, *keys):
    """A line through (second, value)."""
    return np.interp(tt(d), [k[0] for k in keys], [k[1] for k in keys])
def noise(d): return rng.standard_normal(int(d * SR))
def drive(x, k): return np.tanh(x * k) / np.tanh(k)

def spectrum(x, gain, size=2048):
    """Filters that move: `gain(t, f)` says how much of each frequency passes at each moment."""
    if x.ndim == 2: return np.stack([spectrum(x[:, 0], gain, size), spectrum(x[:, 1], gain, size)], 1)
    hop = size // 4; w = np.hanning(size + 1)[:-1]
    y = np.concatenate([np.zeros(size), x, np.zeros(size + hop)])
    k = (len(y) - size) // hop + 1
    f = np.fft.rfftfreq(size, 1 / SR); t = (np.arange(k) * hop - size / 2) / SR
    fr = np.lib.stride_tricks.sliding_window_view(y, size)[::hop][:k] * w
    fr = np.fft.irfft(np.fft.rfft(fr, axis=1) * gain(t[:, None], f[None, :]), size, axis=1) * w
    out = np.zeros(len(y))
    for j in range(4):
        part = fr[j::4]; out[j * hop:j * hop + part.size] += part.reshape(-1)
    return out[size:size + len(x)] / 1.5
def low(fc, q=0.0, steep=4):
    fc_ = fc if callable(fc) else (lambda t: fc)
    def g(t, f):
        c = np.maximum(fc_(t), 20); r = np.maximum(f, 1) / c
        return (1 + q * np.exp(-(np.log2(r) / 0.22) ** 2)) / np.sqrt(1 + r ** (2 * steep))
    return g
def high(fc, steep=3): return lambda t, f: 1 / np.sqrt(1 + (fc / np.maximum(f, 1)) ** (2 * steep))
def band(lo, hi): a, b = high(lo), low(hi, 0, 3); return lambda t, f: a(t, f) * b(t, f)
def line(*keys): return lambda t: np.interp(t, [k[0] for k in keys], [k[1] for k in keys])
def glide(*keys): return lambda t: np.exp(np.interp(t, [k[0] for k in keys], [np.log(k[1]) for k in keys]))
def body(*peaks, floor=0.03):
    """The mouth or the wood a tone passes through: (frequency, width in octaves, height)."""
    return lambda t, f: floor + sum(h * np.exp(-(np.log2(np.maximum(f, 20) / p) / w) ** 2) for p, w, h in peaks)
AH = body((740, 0.22, 1.0), (1150, 0.18, 0.7), (2600, 0.16, 0.35), (3300, 0.15, 0.25))
OO = body((330, 0.30, 1.0), (760, 0.22, 0.35), (2400, 0.15, 0.06))
WOOD = body((220, 0.5, 0.9), (430, 0.35, 0.8), (900, 0.5, 0.45), (2300, 0.6, 0.35), floor=0.06)

# ---------------------------------------------------------------- the instruments
# The whole band plays low: a choir of men, cellos, horns, the left half of the piano. What is written high sounds an octave down.

def deep(ms, top=64): return sorted({m - 12 if m > top else m for m in ms})

def saw(f, phase=None):
    """A sawtooth without the harsh mirror tones: the jump is rounded over two samples."""
    f = np.broadcast_to(f, f.shape) if isinstance(f, np.ndarray) else np.full(1, f)
    dt = f / SR; p = (np.cumsum(dt) + (rng.random() if phase is None else phase)) % 1
    y = 2 * p - 1
    a = p < dt; b = p > 1 - dt
    u = p[a] / dt[a]; y[a] -= u + u - u * u - 1
    u = (p[b] - 1) / dt[b]; y[b] -= u * u + u + u + 1
    return y
def wide(ms, d, spread=0.16, voices=7, octave=0.0):
    """Many saws for each note, a little apart in pitch and in place."""
    n = int(d * SR); out = np.zeros((n, 2))
    for m in ms:
        for v in range(voices):
            k = (v / (voices - 1) - 0.5) * 2
            s = saw(np.full(n, hz(m + spread * k * (1 + 0.1 * rng.random()))))
            out[:, 0] += s * (0.5 - 0.42 * k * (-1) ** v); out[:, 1] += s * (0.5 + 0.42 * k * (-1) ** v)
    return out / np.sqrt(len(ms) * voices)
def voices(ms, d, mouth, a=0.25, r=0.5, count=6, shake=0.10, breath=0.03):
    """A choir or a section of strings: nobody is quite in tune, nobody starts together, everybody shakes at their own speed."""
    ms = deep(ms); n = int(d * SR); t = np.arange(n) / SR; out = np.zeros((n, 2))
    for m in ms:
        for _ in range(count):
            late, rate, pan = rng.random() * 0.05, 4.8 + rng.random() * 1.4, rng.random() * 1.6 - 0.8
            f = hz(m + rng.normal(0, 0.06) + shake * np.sin(2 * np.pi * rate * t + rng.random() * 6.3) * np.clip((t - late) / 0.6, 0, 1) - 0.25 * np.exp(-t / 0.05))
            s = saw(f) * np.clip((t - late) / a, 0, 1) ** 1.3 * np.clip((d - t) / r, 0, 1)
            out[:, 0] += s * np.cos((pan + 1) * np.pi / 4); out[:, 1] += s * np.sin((pan + 1) * np.pi / 4)
    if breath: out += breath * np.sqrt(len(ms) * count) * rng.standard_normal((n, 2)) * env(d, a, r)[:, None]
    return spectrum(out, mouth) / np.sqrt(len(ms) * count) * 2.2
def bow(notes, d, mouth=WOOD, glide_=0.05, shake=0.16):
    """One string player: [(when, note, how loud)], each note slides into the next."""
    if max(x[1] for x in notes) > 69: notes = [(a, m - 12, v) for a, m, v in notes]
    t = tt(d); at = np.array([x[0] for x in notes]); pitch = np.array([float(x[1]) for x in notes]); loud = np.array([x[2] for x in notes])
    k = np.clip(np.searchsorted(at, t, "right") - 1, 0, len(at) - 1); since = t - at[k]
    before = pitch[np.maximum(k - 1, 0)]; p = pitch[k] + (before - pitch[k]) * np.exp(-since / glide_ * 2.2) * (k > 0)
    p = p + shake * np.sin(2 * np.pi * 5.4 * t + 0.6 * np.sin(2 * np.pi * 0.7 * t)) * np.clip((since - 0.12) / 0.35, 0, 1)
    a = np.interp(t, np.concatenate([[0], at + 0.09, [d]]), np.concatenate([[0], loud, [0]])) * np.clip(t / 0.08, 0, 1) * np.clip((d - t) / 0.35, 0, 1)
    s = (saw(hz(p)) + 0.6 * saw(hz(p + 0.04))) * (1 + 0.12 * spectrum(noise(d), low(18), 8192)[:len(t)] * 8) + 0.10 * spectrum(noise(d), band(900, 5000))
    return spectrum(s * a, lambda t, f: mouth(t, f) * low(2600)(t, f)) * 1.5
def piano(m, d=3.0, hard=0.5):
    """Felt on two strings: stiff partials, each dying at its own pace, and the thud of the key."""
    t = tt(d); f = float(hz(m - 12 if m > 60 else m)); s = np.zeros((len(t), 2))
    for n in range(1, 26):
        fn = n * f * np.sqrt(1 + 0.00035 * n * n)
        if fn > 9000: break
        g = n ** -1.1 * np.exp(-n * f / (900 + 3400 * hard)) * abs(np.sin(np.pi * n * 0.12)) * 3
        dec = (0.55 + f / 700 + 0.20 * n * (0.6 + f / 900))
        for c, det in ((0, -0.35), (1, 0.35)): s[:, c] += g * np.sin(2 * np.pi * (fn + det * n ** 0.5) * t + n) * (0.75 * np.exp(-t * dec * 2.2) + 0.25 * np.exp(-t * dec * 0.5))
    knock = spectrum(noise(0.09), low(420)) * np.exp(-tt(0.09) * 60) * 0.5
    s[:len(knock)] += knock[:, None] * (0.4 + hard)
    return s * env(d, 0.002, 0.3)[:, None]
def glass(m, d=1.6, hard=1.0): t = tt(d); f = hz(m - 12); return (np.sin(2 * np.pi * f * t + hard * 1.8 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)) + 0.35 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 14)) * np.exp(-t * 3.6) * env(d, 0.001, 0.1)
def pluck(m, d=0.35, open_=2600.0, q=0.6):
    m, open_ = m - 12, open_ * 0.6
    s = saw(np.full(int(d * SR), hz(m))) + 0.7 * saw(np.full(int(d * SR), hz(m + 0.07))) + 0.4 * saw(np.full(int(d * SR), hz(m - 12)))
    return spectrum(s, low(glide((0, open_), (0.05, open_ * 0.45), (d, open_ * 0.12)), q), 1024) * env(d, 0.002, 0.06) * np.exp(-tt(d) * 5)
def brass(ms, d, open_=2200.0, a=0.03, r=0.25, dirt=1.6):
    open_ *= 0.6; s = wide(deep(ms, 60), d, 0.09, 5)
    s = spectrum(s, low(glide((0, 180), (a * 2, open_), (d * 0.5, open_ * 0.5), (d, 160)), 0.5))
    return drive(s, dirt) * env(d, a, r)[:, None]
def sub(m, d, r=0.06): t = tt(d); f = float(hz(m)); return drive(np.sin(2 * np.pi * f * t) + 0.18 * np.sin(4 * np.pi * f * t), 1.4) * env(d, 0.004, r)
def growl(m, d, rate, open_=900.0):
    """Two low saws that beat against each other, behind a filter that opens and shuts with the pulse."""
    n = int(d * SR); s = saw(np.full(n, hz(m - 0.14))) + saw(np.full(n, hz(m + 0.13))) + 0.6 * saw(np.full(n, hz(m + 12.05)))
    s = spectrum(drive(s, 1.2), low(lambda t: 130 + open_ * (0.5 - 0.5 * np.cos(2 * np.pi * np.clip(t, 0, d) * rate)) ** 2, 1.6), 1024)
    return drive(s, 2.2) * env(d, 0.01, 0.05)

def sweep(f0, f1, k, t): return 2 * np.pi * (f1 * t + (f0 - f1) * (1 - np.exp(-t * k)) / k)
def kick(v=1.0): t = tt(0.34); return drive(np.sin(sweep(210, 44, 36, t)) * np.exp(-t * 7), 2.2) * env(0.34, 0.0006, 0.05) * v + 0.16 * spectrum(noise(0.34), high(2000), 512) * np.exp(-t * 420)
def snare():
    t = tt(0.34); n = 0.6 * spectrum(noise(0.34), band(600, 4500), 512)
    return 0.7 * np.sin(sweep(250, 130, 50, t)) * np.exp(-t * 26) + n * (0.7 * np.exp(-t * 17) + sum(np.exp(-((t - d) * 480) ** 2) for d in (0, 0.012, 0.024)))
def taiko(m=38, d=1.3, v=1.0): t = tt(d); f = float(hz(m)); return drive(np.sin(sweep(f * 1.9, f, 22, t)) * np.exp(-t * 4.2) + 0.4 * np.sin(sweep(f * 3.1, f * 1.6, 30, t)) * np.exp(-t * 11), 1.7) * v + 0.5 * spectrum(noise(d), low(1900)) * np.exp(-t * 45)
def crash(d=2.4, dark=9000): t = tt(d); s = np.stack([noise(d), noise(d)], 1); return spectrum(s, lambda t_, f: high(2600)(t_, f) * low(glide((0, 8000), (d, dark * 0.25)))(t_, f)) * (np.exp(-t * 2.6) * env(d, 0.001, 0.3))[:, None]
def boom(f=36.0, d=2.6): t = tt(d); return drive(np.sin(sweep(f * 4.4, f, 10, t)) * np.exp(-t * 1.7), 2.2) * env(d, 0.001, 0.4) + 0.5 * spectrum(noise(d), low(1400)) * np.exp(-t * 8)

# the heart: two valves that shut, heard through a wall or with the ear on the chest
def lub(close=0.0):
    t = tt(0.5); s = np.sin(sweep(118, 43, 24, t)) * np.exp(-t * 9) + 0.4 * np.sin(sweep(205, 74, 40, t)) * np.exp(-t * 24)
    return drive(s, 2.0) + (0.10 + 0.5 * close) * spectrum(noise(0.5), band(120, 900)) * np.exp(-t * 34)
def dub(close=0.0):
    t = tt(0.36); s = np.sin(sweep(150, 60, 34, t)) * np.exp(-t * 15) + 0.3 * np.sin(sweep(260, 110, 50, t)) * np.exp(-t * 34)
    return drive(s, 1.8) + (0.08 + 0.4 * close) * spectrum(noise(0.36), band(160, 1300)) * np.exp(-t * 48)

# the liquid: a bubble is a sine that climbs as it dies, a splash is a slap and a few hundred of them
def bubble(f, d=0.12, up=0.8): t = tt(d); return np.sin(2 * np.pi * f * (t + up * t * t / (2 * d))) * np.exp(-t * 5.5 / d) * np.clip(t * 900, 0, 1)
def gulp(f=190.0, n=6, d=0.3):
    out = np.zeros(int((d + 0.3) * SR))
    for i in range(n):
        b = bubble(f * (1 + 0.35 * i) * (0.9 + 0.2 * rng.random()), 0.16 - 0.012 * i, 1.4); k = int(d * (i / n) ** 1.4 * SR); out[k:k + len(b)] += b * (0.9 - 0.09 * i)
    return out
def splash(d=2.2, big=1.0, many=170):
    t = tt(d); s = np.stack([noise(d), noise(d)], 1)
    s = spectrum(s, lambda t_, f: band(260, 9000)(t_, f) * low(glide((0, 11000), (0.12, 5200), (d, 900)))(t_, f)) * (np.exp(-t * 9) + 0.22 * np.exp(-t * 2.4))[:, None] * 0.8
    for _ in range(many):
        at = 0.03 + rng.exponential(0.34); f = 340 * 2 ** (rng.random() * 3.4) / big; b = two(bubble(f, 0.04 + 26 / f, 0.6 + rng.random())); k = int(at * SR)
        if k + len(b) < len(s): p = rng.random(); s[k:k + len(b)] += b * [p, 1 - p] * 0.5 * np.exp(-at * 1.3)
    return s
def whoosh(d, peak=0.7, lo=300, hi=7000, q=1.5):
    """Air: up to the moment something passes, and away."""
    s = np.stack([noise(d), noise(d)], 1); top = d * peak
    s = spectrum(s, lambda t, f: high(lo * 0.6)(t, f) * low(glide((0, lo), (top, hi * 0.55), (d, lo * 1.5)), q)(t, f))
    k = tt(d) / d; return s * np.where(k < peak, (k / peak) ** 2.6, np.clip((1 - k) / (1 - peak), 0, 1) ** 1.7)[:, None]
def climb(d, m0, m1, bright=6000):
    """The riser: a stack of saws that slides up, and air."""
    m0, m1, bright = m0 - 12, m1 - 12, bright * 0.45; t = tt(d); k = t / d; out = np.zeros((len(t), 2))
    for i, off in enumerate((0, 0.13, -0.12, 7, 12.05, 11.9)): out[:, i % 2] += saw(hz(m0 + (m1 - m0) * k ** 1.5 + off)); out[:, 1 - i % 2] += 0.4 * out[:, i % 2] * 0
    out = spectrum(out + 1.1 * np.stack([noise(d), noise(d)], 1) * k[:, None] ** 2, low(glide((0, 260), (d, bright)), 1.0))
    return out * (k ** 2)[:, None] * (0.72 + 0.28 * np.sin(2 * np.pi * np.cumsum(3 + 5 * k ** 2) / SR))[:, None]
def click(m=96, d=0.03): t = tt(d); return np.sin(2 * np.pi * hz(m - 12) * t) * np.exp(-t * 170) + 0.35 * spectrum(noise(d), high(2500), 256) * np.exp(-t * 420)
def ratchet(d, n=6):
    out = np.zeros(int((d + 0.05) * SR))
    for i in range(n): c = click(88 + i, 0.03); k = int(d * (i / n) ** 1.5 * SR); out[k:k + len(c)] += c * (0.5 + 0.5 * (i == n - 1))
    return out
def dust(x, bits=5, hold=9): y = np.repeat(x[::hold], hold, 0)[:len(x)]; return np.round(y * 2 ** bits) / 2 ** bits   # a poor digital copy

# ---------------------------------------------------------------- what it plays

Dm, Bb, F_, C_, Gm, A_, D_ = (38, (62, 65, 69, 74)), (34, (62, 65, 70, 74)), (41, (60, 65, 69, 72)), (36, (60, 64, 67, 72)), (43, (62, 67, 70, 74)), (33, (61, 64, 69, 73)), (38, (62, 66, 69, 74))
# The theme, in eighths: when, how long, which note. Two broad notes to a bar, and in the last two bars it climbs with the harmony.
THEME = [[(0, 4, 62), (4, 4, 65)], [(0, 4, 65), (4, 4, 70)], [(0, 6, 69), (6, 2, 67)], [(0, 8, 64)], [(0, 4, 65), (4, 4, 67)], [(0, 4, 69), (4, 4, 72)]]
E8 = BEAT / 2

pumps = []
def thump(at, v=1.0, deep=0.75): put("drums", kick(), at, 0.86 * v, 0, 0, 0.05); pumps.append((at, deep * min(1, v)))
def heart(at, v=1.0, close=0.0, where="near"):
    put(where, lub(close), at, v, -0.04, 0.10 * v, 0.2); put(where, dub(close), at + 0.24, 0.66 * v, 0.05, 0.10 * v, 0.2)
def blow(at, chord, v=1.0):
    """The whole orchestra at once."""
    root, ch = chord
    put("fx", boom(float(hz(root - 12)) if root > 36 else 38.0), at, 0.75 * v, 0, 0.12)
    put("lead", brass([root, root + 7, root + 12, *ch[:3]], 1.3, 2600, 0.015, 0.5, 2.0), at, 0.40 * v, 0, 0.35)
    put("drums", taiko(38), at, 0.70 * v, 0, 0.35); put("fx", crash(), at, 0.10 * v, 0, 0.2); pumps.append((at, 0.8))
def chords(at, d, chord, v=0.3, open_=(420, 1300), hall=0.35):
    """A slow breath of low saws."""
    s = wide(deep([chord[0] + 12, *chord[1]], 60), d); s = spectrum(s, low(glide((0, open_[0]), (d * 0.6, open_[1]), (d, open_[0])), 0.3)) * env(d, 0.12, 0.25)[:, None]
    put("music", s, at, v, 0, hall)
def lead(at, notes, v=0.3, up=0):
    """The theme on cellos and a horn."""
    d = max(a + b for a, b, _ in notes) * E8
    put("lead", bow([(a * E8, m + up - 12, 0.9) for a, _, m in notes], d + 0.25, glide_=0.07), at, v * 1.8, -0.25, 0.5, 0, 0.06)
    for a, n, m in notes:
        s = spectrum(wide([m + up - 12, m + up], n * E8 + 0.12, 0.08, 5), low(glide((0, 500), (0.18, 1900), (n * E8 + 0.12, 700)), 0.3)) * env(n * E8 + 0.12, 0.05, 0.14)[:, None]
        put("lead", s, at + a * E8, v * 0.62, 0.15, 0.40, 0, 0.06)
def engine(a, b, chord_at, v=1.0):
    """Drums and bass from a to b, at half speed: one step to each half of a bar. `chord_at(t)` tells the harmony."""
    for i in range(int(round((b - a) / S16))):
        t = a + i * S16; root = chord_at(t)[0]; root = root if root < 41 else root - 12
        if i % 16 == 0: thump(t, v, 0.55)
        if i % 16 == 10: thump(t, 0.45 * v, 0.25)
        if i % 16 == 8: put("drums", taiko(41, 1.1), t, 0.46 * v, 0.05, 0.30); put("drums", snare(), t, 0.16 * v, 0.03, 0.25, 0.2)
        if i % 8 == 0:
            d = min(2 * BEAT, b - t); put("bass", sub(root, d, 0.10), t, 0.66 * v); put("bass", growl(root, d, 1 / d, 420), t, 0.26 * v, 0, 0.05)
def runs(a, b, chord_at, v=0.12, open_=lambda k: 2400, up=12, order=(0, 2, 1, 3, 2, 0, 3, 1)):
    """Broken chords, one note to a beat."""
    n = int(round((b - a) / BEAT))
    for i in range(n):
        t = a + i * BEAT; ch = chord_at(t)[1]
        put("music", pluck(ch[order[i % len(order)] % len(ch)] + up, 0.9, open_(i / n)), t, v * 1.25, 0.55 * np.sin(i * 0.9), 0.30, 0, 0.12)

# ---- 0.0  the claim. It has to hold somebody in the first tenth of a second.
start, burst, code, artery, drop = one("start"), when("burst"), one("cells"), one("artery"), one("drop")
put("lead", brass([38, 45, 50, 57, 62], 0.55, 3400, 0.004, 0.3, 2.2), start, 0.44, 0, 0.5); put("drums", taiko(38), start, 0.7, 0, 0.3); put("fx", boom(37), start, 0.55)
put("fx", gulp(150, 7, 0.22), start + 0.01, 0.40, 0, 0.12); put("lead", glass(86, 1.4), start, 0.12, 0.3, 0.5, 0, 0.3); put("lead", piano(74, 2.0, 0.9), start, 0.24, 0.1, 0.4)
for i, at in enumerate(when("tick")):                       # a wheel turns, the liquid takes a new shape
    put("fx", ratchet(0.13), at, 0.34, 0.45, 0.06, 0.2); put("fx", gulp(230 + 70 * i, 5, 0.12), at + 0.02, 0.44, -0.15, 0.15)
    put("lead", pluck((74, 77, 81)[i], 0.4, 5200), at + 0.13, 0.36, 0.2 - 0.2 * i, 0.3, 0, 0.35); put("lead", piano((62, 65, 69)[i], 1.0, 0.9), at + 0.13, 0.26, -0.1, 0.3)
    put("drums", taiko(38 + 2 * i, 0.7), at + 0.13, 0.34, 0, 0.12)
put("bass", sub(38, burst[0] - 0.4, 0.3), start, 0.34); put("music", voices([38, 45, 50, 57], burst[0], WOOD, 0.3, 0.2), start, 0.40, 0, 0.5)   # one low string under all of it
land, lock, press, fall = one("land"), one("lock"), one("press"), [c for c in CUES if c["what"] == "fall"][0]
put("fx", ratchet(0.16, 7), land - 0.13, 0.36, 0.45, 0.06, 0.2); thump(land, 1.0); put("lead", brass([50, 57, 62, 65, 69, 74], 0.42, 4200, 0.004, 0.2, 1.8), land, 0.36, 0, 0.45); put("fx", gulp(170, 7, 0.2), land, 0.5, 0, 0.2); put("drums", taiko(36), land, 0.40, 0, 0.25)
for i in range(2): put("fx", glass(98 + 3 * i, 0.14, 0.2), lock + 0.07 * i, 0.13, 0.5, 0.1, 0, 0.2)
put("near", lub(0.4), press, 0.75, 0, 0.05, 0.3); put("fx", click(62, 0.05), press, 0.45, 0, 0, 0.4); put("near", dub(0.4), press + 0.14, 0.5, 0, 0.05, 0.3)
back(whoosh(fall["d"] + 0.12, 0.93, 200, 9000, 2.0), burst[0], "fx", 0.62, 0, 0.1); back(climb(fall["d"] + 0.1, 38, 62), burst[0], "fx", 0.30)
back((gulp(120, 9, 0.35)[::-1])[: int(0.4 * SR)], burst[0], "fx", 0.36)

# ---- 1.6  two blows, and the engine starts
blow(burst[0], Dm, 1.0); put("lead", voices([62, 69, 74, 77], 1.0, AH, 0.03, 0.4), burst[0], 0.42, 0, 0.5)
blow(burst[1], Bb, 0.95); put("lead", voices([65, 70, 74, 82], 1.0, AH, 0.03, 0.4), burst[1], 0.42, 0, 0.5)
early = lambda t: Dm if t < burst[1] else Bb
engine(burst[0], code, early, 0.95); runs(burst[0], code, early, 0.17, lambda k: 1800 + 2600 * k)
for c in [c for c in CUES if c["what"] == "chirp"]: put("fx", glass(93 + (0, 5, 7, 12, 17)[c["k"] // 2 % 5], 0.10, 0.2), c["at"], 0.09, 0.8 * (c["k"] / 4 - 1), 0.1, 0, 0.25)
back(whoosh(0.35, 0.9, 400, 9000), burst[1], "fx", 0.34, -0.3); back(crash(0.7)[::-1], code, "fx", 0.26)

# ---- 3.2  the picture falls apart into letters, and there is the file
word = [x for x in when("word")][0]; curl = [c for c in CUES if c["what"] == "curl"][0]
falls = lambda t: Dm if t < code + BAR else Bb
put("fx", boom(37, 1.6), code, 0.5, 0, 0.1); pumps.append((code, 0.7))
for i in range(18):                                         # glyphs, from left to right as they cross the picture
    k = i / 18; put("fx", dust(click(80 + int(rng.integers(0, 24)), 0.02 + 0.03 * rng.random())), code + 0.42 * k + 0.012 * rng.random(), 0.20 * (1 - 0.4 * k), 1.7 * k - 0.85, 0.05, 0.1)
put("lead", piano(50, 3.0, 0.8), word, 0.5, -0.1, 0.4); put("lead", piano(62, 3.0, 0.8), word, 0.34, 0.1, 0.4); put("lead", piano(69, 3.0, 0.7), word, 0.30, 0.1, 0.4); put("lead", piano(77, 2.6, 0.7), word + BEAT, 0.26, 0.2, 0.5); put("lead", piano(76, 2.6, 0.7), word + 1.5 * BEAT, 0.24, 0.2, 0.5)
put("fx", boom(37, 1.4), word, 0.34)
runs(code, artery, falls, 0.27, lambda k: 380 * 14 ** k, 0, (0, 2, 1, 3, 2, 3, 1, 2)); runs(code + BAR, artery, falls, 0.13, lambda k: 700 * 8 ** k)
put("music", voices([50, 57, 62, 65], BAR + 0.2, WOOD, 0.8, 0.3), code, 0.34, 0, 0.4); put("music", voices([46, 58, 62, 65, 70], BAR + 0.1, WOOD, 0.3, 0.2), code + BAR, 0.42, 0, 0.4)
t = code + 0.5
while t < curl["at"] + 0.9: put("fx", click(70 + int(rng.integers(0, 8)), 0.025), t, 0.11 * (0.6 + 0.6 * rng.random()), 1.2 * rng.random() - 0.6, 0.02, 0.15); t += 0.14 + 0.14 * rng.random()
for i in range(4): heart(code + BAR * 0.5 + i * 2 * BEAT, 0.55 + 0.05 * i, 0.2)
put("fx", whoosh(curl["d"], 0.97, 120, 6500, 2.2), curl["at"], 0.40, 0, 0.1); put("fx", climb(curl["d"], 38, 55, 3000), curl["at"], 0.20, 0, 0.1)
for i in range(3): put("drums", taiko(38), artery - (3 - i) * BEAT, 0.16 + 0.10 * i, 0.3 if i % 2 else -0.3, 0.1)

# ---- 6.4  down the artery
build = lambda t: Gm if t < artery + BAR else A_
rise = [c for c in CUES if c["what"] == "riser"][0]
blow(artery, Gm, 0.8)
for i, x in enumerate((0, 3, 4, 7, 8, 11, 12, 14, 15, 16)):   # drums made of skin, slow steps that come closer
    if x < 16: put("drums", taiko((36, 41)[i % 2], 1.2), artery + x * E8, 0.42 + 0.03 * i, 0.35 * (-1) ** i, 0.25)
    if x % 4 == 0 and x < 16: thump(artery + x * E8, 0.7, 0.4)
for j in range(4):
    root = build(artery + j * 2 * BEAT)[0]; root = root - 12 if root > 40 else root
    put("bass", growl(root, 2 * BEAT, (1.25, 1.25, 2.5, 2.5)[j], 480 + 180 * j), artery + j * 2 * BEAT, 0.42, 0, 0.04); put("bass", sub(root, 2 * BEAT, 0.05), artery + j * 2 * BEAT, 0.36)
put("music", voices([55, 62, 67, 70], BAR + 0.1, OO, 0.4, 0.2), artery, 0.50, 0, 0.6); put("music", voices([57, 64, 69, 73, 76], BAR, AH, 0.35, 0.05), artery + BAR, 0.60, 0, 0.6); put("music", voices([81, 85], BEAT * 2, AH, 0.3, 0.05), drop - 2 * BEAT, 0.34, 0, 0.6)
put("music", voices([43, 50, 58, 62], BAR + 0.1, WOOD, 0.1, 0.1), artery, 0.40, 0, 0.3); put("music", voices([45, 52, 57, 61, 69], BAR, WOOD, 0.1, 0.05), artery + BAR, 0.46, 0, 0.3)
put("fx", climb(rise["d"], 45, 81, 9000), rise["at"], 0.42, 0, 0.15); put("fx", whoosh(rise["d"], 0.98, 200, 11000, 1.2), rise["at"], 0.34, 0, 0.1)
for i in range(5): put("fx", gulp(90 + 16 * i, 5, 0.2), artery + 0.3 + 0.6 * i, 0.30, 0.8 * np.sin(i * 2.2), 0.3)
runs(artery, drop, build, 0.13, lambda k: 900 * 6 ** k)

# ---- 9.6  the gallery
shots = when("shot"); flick = when("flick"); quiet = [c for c in CUES if c["what"] == "silence"][0]
def gallery(t):
    k = (t - drop) / BAR + 1e-6
    return (Dm, Bb, F_, C_)[int(k)] if k < 4 else (Bb, C_, Dm, F_)[min(3, int((k - 4) * 2))]
blow(drop, Dm, 1.1); put("lead", voices([62, 69, 74, 77, 81], 1.4, AH, 0.03, 0.6), drop, 0.44, 0, 0.5)
engine(drop, flick[0], gallery); runs(drop, flick[0], gallery, 0.12, lambda k: 2600 + 1800 * k)
for i in range(12): chords(drop + i * 2 * BEAT, 2 * BEAT + 0.15, gallery(drop + i * 2 * BEAT), 0.30)
for i in range(4): put("music", voices(gallery(drop + i * BAR)[1], BAR + 0.2, WOOD, 0.12, 0.2), drop + i * BAR, 0.32, 0, 0.45)
for i in range(6): lead(drop + i * BAR, THEME[i], 0.36)
put("lead", voices([74, 77, 82], BAR, AH, 0.05, 0.1), drop + 4 * BAR, 0.34, 0, 0.5); put("lead", voices([74, 81, 86], BAR, AH, 0.05, 0.1), drop + 5 * BAR, 0.38, 0, 0.5)
for i, at in enumerate(shots[:7]):                          # a new picture: air before it, a stroke on it
    back(whoosh(0.34, 0.92, 500, 9000), at, "fx", 0.22, 0.5 * (-1) ** i, 0.1); put("fx", crash(1.2), at, 0.07, -0.3 * (-1) ** i, 0.1); put("drums", taiko(36, 1.2), at, 0.40, 0, 0.25)
for at in when("kick2"): put("drums", taiko(41, 1.0), at, 0.30, 0.2, 0.2)
rose, jelly, tree, moth, sea, galaxy, chaos = shots[:7]
put("fx", whoosh(0.5, 0.25, 700, 5000, 3.0), drop, 0.30)   # the iris
for i, m in enumerate((62, 65, 69, 74, 77, 81, 86, 89, 93, 98)): put("lead", piano(m, 1.2, 0.9), rose + 0.07 * i, 0.15, 0.16 * i - 0.8, 0.4)   # petals: a harp
for i in range(16): put("fx", bubble(300 * 2 ** (rng.random() * 2.2), 0.10, 1.2), jelly + 1.5 * i / 16 + 0.05 * rng.random(), 0.22, 1.6 * rng.random() - 0.8, 0.3)
for i in range(9): put("fx", pluck(50 + (0, 3, 5, 7, 10)[i % 5] + 12 * (i // 5), 0.3, 3000), tree + 0.8 * (i / 9) ** 0.8, 0.20, 0.8 * np.sin(i * 1.3), 0.2); put("fx", click(50 + i, 0.03), tree + 0.8 * (i / 9) ** 0.8, 0.16, 0.8 * np.sin(i * 1.3), 0.1, 0.2)
d = 0.75; w = spectrum(noise(d), band(500, 4200)) * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(curve(d, (0, 26), (d, 13))) / SR)) ** 3 * env(d, 0.01, 0.3); put("fx", w, moth, 0.36, 0.3, 0.2)
put("fx", whoosh(0.9, 0.45, 160, 3200, 0.4), sea - 0.05, 0.60, 0, 0.2)
for i in range(12): put("lead", glass(86 + (0, 3, 7, 10, 12)[int(rng.integers(0, 5))] + 12 * int(rng.integers(0, 2)), 0.8, 0.5), galaxy + 0.8 * rng.random(), 0.045, 1.8 * rng.random() - 0.9, 0.6, 0, 0.3)
for i in range(9): put("fx", dust(pluck(62 + (0, 1, 3, 6, 7, 10)[int(rng.integers(0, 6))] + 12 * int(rng.integers(0, 3)), 0.18, 5200), 5, 7), chaos + i / 11.5, 0.16, 1.8 * rng.random() - 0.9, 0.1)

# ---- 19.2  eight pictures on one long chord of A
d = len(flick) * E8
put("lead", brass([33, 45, 52, 57, 61, 64], d, 3000, 0.9, 0.03, 2.4), flick[0], 0.62, 0, 0.3); put("music", voices([45, 52, 57, 61, 64], d, AH, 0.5, 0.03), flick[0], 0.62, 0, 0.5)
put("bass", sub(33, d, 0.03), flick[0], 0.5); put("bass", growl(33, d, 2.5, 700), flick[0], 0.34, 0, 0.05)
for i, at in enumerate(flick): put("drums", taiko((36, 41)[i % 2], 0.8), at, 0.26 + 0.05 * i, 0.3 * (-1) ** i, 0.2)
put("fx", climb(len(flick) * S16 * 2, 57, 88, 11000), flick[0], 0.34)

# ---- 20.8  nothing. Then a heart, and what a hand can play next to it
beats = [c["at"] for c in CUES if c["what"] == "heart"]; suck = [c for c in CUES if c["what"] == "suck"][0]; race = [c for c in CUES if c["what"] == "race"][0]
after = np.zeros((N, 2))
t = tt(1.5); ring_ = np.sin(2 * np.pi * 6200 * t) * 0.0045 * np.exp(-t * 1.6) * np.clip(t / 0.05, 0, 1); i = int((quiet["at"] + 0.02) * SR); after[i:i + len(ring_)] += two(ring_)   # what the ear does after a bang
for i, at in enumerate(beats): heart(at, 1.12 + 0.03 * i, 0.9)
h = beats[0]
for at, m, v in ((0, 50, .50), (0, 57, .26), (0, 69, .46), (2, 74, .46), (3, 76, .38), (4, 46, .46), (4, 53, .26), (4, 77, .50), (6, 76, .44), (7, 74, .36), (8, 53, .42), (8, 60, .24), (8, 81, .56), (10, 79, .44), (11, 77, .40), (12, 45, .46), (12, 57, .26), (12, 76, .52)):
    put("near", piano(m, 3.4, 0.35), h + at * BEAT, v * 0.92, (m - 64) / 40, 0.50)
c = bow([(0, 50, 0.0), (0.05, 57, 0.75), (2 * BEAT, 58, 0.85), (4 * BEAT, 60, 0.9), (5 * BEAT, 62, 0.95), (6 * BEAT, 65, 1.0), (8 * BEAT, 64, 1.0)], 9.6 * BEAT, glide_=0.09, shake=0.2)
put("near", c, h + 4 * BEAT, 0.60, -0.3, 0.55)
put("music", voices([50, 57, 62], BAR, WOOD, 0.9, 0.5, 6, 0.08), h + 0.2, 0.18, 0, 0.6); put("music", voices([46, 58, 62, 65], BAR + 0.3, WOOD, 0.6, 0.5), h + BAR, 0.27, 0, 0.6); put("music", voices([41, 53, 60, 65, 69], BAR + 0.2, WOOD, 0.5, 0.4), h + 2 * BAR, 0.36, 0, 0.6)
put("music", voices([65, 69, 72, 77], BAR, OO, 0.8, 0.3), h + 2 * BAR, 0.30, 0, 0.7); put("music", voices([57, 61, 64, 69, 76], suck["d"], AH, 0.6, 0.02), suck["at"], 0.50, 0, 0.6)

# ---- 27.2  fast
finish = one("finish"); small = shots[7]; away = [c for c in CUES if c["what"] == "back"][0]; mass, crown, hit, flood = one("mass"), one("crown"), one("splash"), one("flood")
bar2 = race["at"] + BAR                                   # the engine drives one bar, and then the race is won
back(whoosh(suck["d"], 0.97, 150, 9000, 2.0), race["at"], "fx", 0.52, 0, 0.1); back(gulp(90, 14, 0.7)[: int(0.8 * SR)][::-1], race["at"], "fx", 0.5); back(climb(suck["d"], 45, 69, 8000), race["at"], "fx", 0.34)
blow(race["at"], Dm, 1.0); engine(race["at"], bar2, lambda t: Dm); runs(race["at"], bar2, lambda t: Dm, 0.17, lambda k: 1800 + 3400 * k)
for i in range(2): chords(race["at"] + i * 2 * BEAT, 2 * BEAT + 0.15, Dm, 0.28)
lead(race["at"], [(0, 4, 57), (4, 4, 62), (8, 5, 65)], 0.36)
d = race["d"]; k = tt(d) / d; s = np.stack([saw(hz(50 + 24 * k + o)) for o in (0, 0.12)], 1); s = spectrum(s, low(glide((0, 500), (d, 3200)), 1.4)) * (0.35 + 0.65 * k)[:, None] * env(d, 0.05, 0.01)[:, None]   # the front of the liquid
put("fx", s * np.stack([1 - 0.7 * k, 0.3 + 0.7 * k], 1), race["at"], 0.24, 0, 0.15); put("fx", spectrum(noise(d), low(glide((0, 300), (d, 5000)), 1.5)) * k ** 1.3 * env(d, 0.05, 0.01), race["at"], 0.22, 0.2)
for i in range(int(finish / E8) - int(race["at"] / E8)): put("fx", click(84 if i % 2 else 79, 0.04), race["at"] + i * E8, 0.20, -0.5, 0.05, 0.2)   # a stop watch
put("lead", glass(86, 1.6), finish, 0.30, 0.4, 0.5, 0, 0.3); put("lead", glass(93, 1.6), finish + 0.06, 0.22, 0.4, 0.5, 0, 0.3); put("fx", crash(1.0), finish, 0.18, 0.3, 0.1); put("drums", taiko(38, 1.4), finish, 0.6, 0, 0.35)
# the pause: the one that is done is silent, the clock of the others goes on, and there is time to read
put("fx", boom(38.9, 2.0), finish, 0.55, 0, 0.3); put("music", voices([46, 58, 62, 65], small - finish, WOOD, 0.5, 0.5, 6, 0.08), finish, 0.24, 0, 0.7)
for i in range(1, int(round((small - bar2) / BEAT))): put("fx", click(72 if i % 2 else 67, 0.05), bar2 + i * BEAT, 0.20, 0.5, 0.15, 0.3)
for i in range(1, 4): heart(bar2 + 2 * BEAT * i - BEAT, 0.55, 0.6)
for x, m, v in ((1, 77, .40), (2, 74, .36), (3, 70, .30), (5, 76, .38), (6, 72, .32)): put("near", piano(m, 3.0, 0.4), bar2 + x * BEAT, v, 0.2 - 0.06 * x, 0.6)

# ---- 32.0  light: a small drop, and a large one
put("fx", gulp(210, 6, 0.2), small, 0.75, 0, 0.35); put("fx", boom(44, 1.0), small, 0.50, 0, 0.1); put("near", piano(74, 2.4, 0.6), small, 0.55, 0, 0.6); put("near", piano(62, 2.4, 0.5), small, 0.36, 0, 0.6); put("near", piano(81, 2.0, 0.5), small + BEAT, 0.42, 0.2, 0.6)
for x, m, v in ((2, 77, .34), (3, 76, .30)): put("near", piano(m, 2.4, 0.45), small + x * BEAT, v, 0.1 * x - 0.3, 0.6)
heart(small + 2 * BEAT, 0.45, 0.6)
s = whoosh(away["d"] + 0.25, 0.68, 200, 7000, 2.5); put("fx", s, away["at"], 0.60, 0.2, 0.2); d = away["d"]; k = tt(d) / d
put("fx", spectrum(np.stack([saw(hz(74 - 41 * k ** 1.6 + o)) for o in (0, 0.15)], 1), low(glide((0, 5000), (d, 700)), 1.0)) * env(d, 0.05, 0.02)[:, None], away["at"], 0.20, 0, 0.15)
put("lead", brass([22, 29, 34, 41, 46], 1.5, 1500, 0.03, 0.6, 3.2), mass, 0.72, 0.25, 0.4); put("fx", boom(29.1, 2.2), mass, 0.95, 0.1, 0.2); put("drums", taiko(34, 1.4), mass, 0.8, 0.1, 0.4); pumps.append((mass, 0.8)); put("fx", gulp(70, 9, 0.4), mass + 0.03, 0.6, 0.4, 0.3)
put("lead", glass(98, 1.0, 0.4), mass + 2 * S16 + 0.1, 0.20, -0.7, 0.7, 0, 0.3)   # and there is the small one, still
for i in range(1, 4): heart(mass + 2 * BEAT * i - BEAT, 0.50, 0.6)
for x, m, v in ((2, 82, .36), (3, 81, .32), (4, 77, .34), (5, 74, .30)): put("near", piano(m, 3.0, 0.4), mass + x * BEAT, v, 0.25 - 0.08 * x, 0.6)
for i in range(2): put("drums", taiko(38, 1.0), crown - (2 - i) * BEAT, 0.22 + 0.08 * i, -0.4 + 0.25 * i, 0.2)
put("music", voices([46, 58, 62, 65, 70], crown - mass, WOOD, 0.4, 0.1), mass, 0.40, 0, 0.5)

# ---- 36.8  a drop lands, and time nearly stops
back(crash(0.6)[::-1], crown, "fx", 0.24); put("fx", splash(2.0, 0.8, 240), crown, 0.60, 0, 0.45); blow(crown, A_, 0.8)
put("music", voices([57, 64, 69, 73, 76, 81], hit - crown - 0.1, AH, 0.15, 0.25), crown, 0.44, 0, 0.8); put("music", voices([45, 57, 61, 64], hit - crown - 0.1, WOOD, 0.1, 0.2), crown, 0.62, 0, 0.5); put("bass", sub(33, hit - crown - 0.1, 0.3), crown, 0.34)
for i in range(28): k = i / 28; put("lead", glass((81, 85, 88, 93, 97, 100)[int(rng.integers(0, 6))], 1.2, 0.5), crown + (hit - crown - 0.4) * k ** 1.2, 0.07 * (1 - 0.4 * k), 1.8 * rng.random() - 0.9, 0.7, 0, 0.3)
for i in range(4): put("drums", taiko((36, 38)[i % 2], 1.1), hit - (4 - i) * BEAT, 0.20 + 0.09 * i, 0.3 * (-1) ** i, 0.3)
for i in range(3): heart(crown + 2 * BEAT * i, 0.6 - 0.08 * i, 0.3)
put("near", bow([(0, 69, 0.5), (2 * BEAT, 76, 0.75), (5 * BEAT, 81, 1.0)], hit - crown - 0.15, glide_=0.10, shake=0.2), crown + 0.1, 0.26, -0.2, 0.7)
d = 0.4; t = tt(d)                            # it falls
put("fx", np.sin(2 * np.pi * np.cumsum(glide((0, 1500), (d, 240))(t)) / SR) * env(d, 0.06, 0.02) * np.linspace(0.3, 1, len(t)), hit - d - 0.02, 0.20, 0, 0.4)

# ---- 40.4  the name: B flat, C, and D major
tail = T - hit
put("fx", splash(3.0, 1.3, 320), hit, 1.0, 0, 0.35); put("fx", gulp(85, 10, 0.4), hit + 0.02, 0.8, 0, 0.3); blow(hit, Bb, 1.15); put("bass", sub(34, flood - hit, 0.08), hit, 0.55)
put("lead", voices([58, 65, 70, 74, 77, 82], flood - hit + 0.1, AH, 0.04, 0.15), hit, 0.62, 0, 0.6); put("music", voices([46, 53, 58, 62, 65, 74], flood - hit + 0.1, WOOD, 0.03, 0.15), hit, 0.82, 0, 0.4)
put("fx", whoosh(0.8, 0.5, 200, 3000, 0.6), flood - 0.1, 0.42, 0, 0.2); put("fx", gulp(110, 16, 0.75), flood, 0.62, 0, 0.3)
for i in range(2): put("drums", taiko(36 + 2 * i, 1.0), flood - (2 - i) * BEAT, 0.30 + 0.12 * i, 0.4 * (-1) ** i, 0.2)
home = flood + 2 * BEAT
blow(flood, C_, 0.95); put("bass", sub(36, home - flood, 0.08), flood, 0.5); put("lead", voices([60, 67, 72, 76, 79, 84], home - flood + 0.1, AH, 0.04, 0.12), flood, 0.62, 0, 0.6); put("music", voices([48, 55, 60, 64, 67, 76], home - flood + 0.1, WOOD, 0.03, 0.12), flood, 0.82, 0, 0.4)
for i in range(1): put("drums", taiko(38, 1.0), home - BEAT, 0.44, 0.4 * (-1) ** i, 0.2)
blow(home, D_, 1.15); left = T - home
put("lead", voices([62, 69, 74, 78, 81, 86], left - 1.0, AH, 0.04, left * 0.62), home, 0.62, 0, 0.7); put("music", voices([50, 57, 62, 66, 69, 74, 78], left - 0.6, WOOD, 0.03, left * 0.66), home, 0.86, 0, 0.5); put("bass", sub(38, left - 0.8, left * 0.55), home, 0.46)
b = bow([(0, 77, 1.0), (flood - hit, 79, 1.0), (home - hit, 81, 1.0), (home - hit + 2 * BEAT, 86, 1.0), (home - hit + 6 * BEAT, 85, 0.6), (home - hit + 7 * BEAT, 86, 0.6)], home - hit + 11 * BEAT, glide_=0.05, shake=0.2)
put("lead", b, hit, 0.62, -0.1, 0.6, 0, 0.1); put("lead", spectrum(wide([65, 77], flood - hit, 0.1, 5), low(4200)) * env(flood - hit, 0.02, 0.08)[:, None], hit, 0.2, 0, 0.4)
for i, at in enumerate(when("pulse")): heart(at, 0.95 * 0.86 ** i, 0.5)
heart(flood, 0.9, 0.4)
for i, (at, m) in enumerate(zip([home + BEAT * x for x in (2, 3, 4, 6, 7, 8, 10)], (74, 76, 78, 81, 78, 76, 74))): put("near", piano(m, 3.4, 0.45), at, 0.42 - 0.02 * i, 0.2 - 0.05 * i, 0.6)
put("near", piano(38, 3.0, 0.4), home + 10 * BEAT, 0.42, -0.2, 0.5); put("near", piano(50, 3.0, 0.4), home + 10 * BEAT, 0.34, -0.1, 0.5); put("lead", glass(86, 1.6, 0.3), home + 10 * BEAT, 0.10, 0.3, 0.7)

# ---------------------------------------------------------------- the rooms, and the master

def room(x, d, dark, pre=0.018, k=5):
    """An echo chamber made of noise whose high tones die first."""
    n = int(d * SR); t = np.arange(n) / SR; out = np.zeros_like(x)
    size = 1 << int(np.ceil(np.log2(N + n + 4096)))
    for c in (0, 1):
        ir = spectrum(rng.standard_normal(n), lambda t_, f: np.exp(-np.maximum(t_, 0) * 6.9 / d * (1 + np.maximum(f, 0) / dark)) * high(150)(t_, f)) * np.clip(t / 0.006, 0, 1)
        for j in range(k): ir[int((0.004 + 0.052 * rng.random()) * SR)] += 1.4 * rng.choice((-1, 1)) * 0.8 ** j
        ir = np.concatenate([np.zeros(int(pre * SR)), ir / np.sqrt((ir ** 2).sum())])
        out[:, c] = np.fft.irfft(np.fft.rfft(x[:, c] * 0.85 + x[:, 1 - c] * 0.15, size) * np.fft.rfft(ir, size), size)[:N]
    return out
def pingpong(x, d, turns=5, back_=0.5):
    out = np.zeros_like(x); s = x.copy()
    for i in range(1, turns + 1):
        k = int(d * i * SR); s = s[:, ::-1] * back_; out[k:] += s[:N - k]
    return spectrum(out, band(500, 4200))
def gate(a, b, soft=0.004):
    """Silence from a to b, for every bus and for the rooms too."""
    t = np.arange(N) / SR; return 1 - np.clip((t - a) / soft + 1, 0, 1) * np.clip((b - t) / soft + 1, 0, 1)

duck = np.ones(N)
for at, deep in pumps:
    i, n = int(at * SR), int(0.27 * SR); m = min(n, N - i); k = np.arange(m) / n
    duck[i:i + m] = np.minimum(duck[i:i + m], 1 - deep * (1 - k) ** 1.7)
D = duck[:, None]
# under water with the jellyfish: the whole band goes behind a wall and comes back
i, j = int(jelly * SR), int(when("kick2")[1] * SR)
for name in ("music", "lead", "bass", "drums"): bus[name][i:j] = spectrum(bus[name][i:j], low(glide((0, 420), (0.45, 620), ((j - i) / SR, 9000)), 0.8))
mix = {"drums": bus["drums"], "bass": bus["bass"] * (0.35 + 0.65 * D), "music": bus["music"] * D, "lead": bus["lead"] * (0.35 + 0.65 * D), "fx": bus["fx"], "near": bus["near"],
       "hall": room(bus["hall"], 3.0, 5200) * (0.25 + 0.75 * D) * 0.62, "room": room(bus["room"], 0.5, 7000, 0.004) * 0.55, "echo": pingpong(bus["echo"], 3 * S16) * D * 0.7}
LEVEL = {"drums": 0.74, "bass": 0.72, "music": 1.75, "lead": 1.65, "fx": 0.86, "near": 0.72, "hall": 1.45, "room": 2.4, "echo": 6.0}
# Each bus has its own place in the picture: air for the strings and the choir, no mud under them, and a kick that also exists on a phone.
BOX = lambda f: 1 - 0.34 * np.exp(-(np.log2(np.maximum(f, 20) / 330) / 0.8) ** 2)   # low notes pile up here
AIR = lambda t, f: BOX(f) * (1 + 0.85 / (1 + (2600 / np.maximum(f, 1)) ** 2)) * high(70, 1)(t, f)
CLICK = lambda t, f: 1 + 0.60 * np.exp(-(np.log2(np.maximum(f, 20) / 2600) / 1.1) ** 2) + 0.90 / (1 + (6500 / np.maximum(f, 1)) ** 4) - 0.25 * np.exp(-(np.log2(np.maximum(f, 20) / 52) / 0.5) ** 2)
for k, eq in (("music", AIR), ("lead", AIR), ("hall", AIR), ("drums", CLICK), ("fx", CLICK)): mix[k] = spectrum(mix[k], eq)
# The hand on the fader. The loud parts are loud because of what comes before them.
RIDE = [(0, 0), (burst[0] - 0.01, 0), (burst[0], 0.5), (code - 0.02, 0.5), (code + 0.05, -4.5), (artery - 0.3, -2.0), (artery, -2.0), (artery + 0.4, -4.0), (drop - 0.2, -1.5), (drop, 2.4), (jelly - 0.02, 1.8), (tree, 2.2), (flick[0], 2.6), (flick[-1] + 0.2, 3.6),
        (quiet["at"] + 0.1, -4.0), (beats[4], -5.0), (suck["at"], -4.0), (race["at"] - 0.02, -1.5), (race["at"], 2.8), (finish + 0.05, 2.8), (finish + 0.6, -3.5), (small - 0.02, -3.5), (small, -2.5), (mass - 0.02, -1.0), (mass, 1.0), (mass + 1.0, -2.5), (crown - 0.02, -2.5), (crown, -1.5), (hit - 0.1, -3.0), (hit, 0.8), (home, 1.2), (home + 4 * BEAT, 0.0), (T, -2.0)]
ride = 10 ** (np.interp(np.arange(N) / SR, [a for a, _ in RIDE], [b for _, b in RIDE]) / 20)
hush = gate(drop - 0.11, drop - 0.002) * gate(quiet["at"], quiet["at"] + quiet["d"] - 0.004, 0.006) * gate(hit - 0.05, hit - 0.002)
out = sum(mix[k] * LEVEL[k] for k in mix) * (hush * ride)[:, None] + after

def loud(x):
    """Loudness as broadcasters measure it (BS.1770): in LUFS, quiet blocks left out."""
    f = np.fft.rfftfreq(len(x), 1 / SR); w = 2j * np.pi * f
    shelf = lambda s: (1.584864701130855 * s * s + 1.584864701130855 ** 0.5 * 1.0 * s * 2 * np.pi * 1681.97 / 0.7071 * 1.0 + (2 * np.pi * 1681.97) ** 2) / (s * s + s * 2 * np.pi * 1681.97 / 0.7071 + (2 * np.pi * 1681.97) ** 2)
    cut = lambda s: s * s / (s * s + s * 2 * np.pi * 38.1355 / 0.5003 + (2 * np.pi * 38.1355) ** 2)
    y = np.stack([np.fft.irfft(np.fft.rfft(x[:, c]) * shelf(w) * cut(w), len(x)) for c in (0, 1)], 1)
    e = np.concatenate([[0], np.cumsum((y ** 2).sum(1))]); n, h = int(0.4 * SR), int(0.1 * SR); b = (e[n::h] - e[:-n:h][:len(e[n::h])]) / n
    b = b[b > 10 ** ((-70 + 0.691) / 10)]; b = b[b > b.mean() / 10]
    return -0.691 + 10 * np.log10(b.mean())
def tame(x, ceiling):
    """Turns the level down a moment before a peak would pass the ceiling, and lets it come back."""
    n = 48; k = int(np.ceil(N / n)); p = np.abs(np.pad(x, ((0, k * n - N), (0, 0)))).max(1).reshape(k, n).max(1)
    g = np.minimum(1, ceiling / np.maximum(p, 1e-9)); g = np.lib.stride_tricks.sliding_window_view(np.pad(g, 5, mode="edge"), 11).min(1)
    for i in range(1, k): g[i] = min(g[i], g[i - 1] + (1 - g[i - 1]) * 0.018)
    g = np.convolve(np.pad(g, 3, mode="edge"), np.hanning(9)[1:-1] / np.hanning(9)[1:-1].sum(), "valid")
    return x * np.interp(np.arange(N), (np.arange(k) + 0.5) * n, g)[:, None]
def glue(x, level=0.24, ratio=1.6):
    """A slow hand on the fader: loud passages come down a little, so that the quiet ones can be near."""
    n = 480; k = N // n + 1; e = np.sqrt((np.pad(x, ((0, k * n - N), (0, 0))) ** 2).mean(1).reshape(k, n).mean(1)); s = np.zeros(k); a = e[0]
    for i in range(k): a += (e[i] - a) * (0.35 if e[i] > a else 0.05); s[i] = a
    g = np.minimum(1, (np.maximum(s, 1e-6) / level) ** (1 / ratio - 1)); return x * np.interp(np.arange(N), np.arange(k) * n, g)[:, None]

AIM, PEAK = -14.0, 10 ** (-1.75 / 20)
out = spectrum(out, high(26, 2), 4096); out = glue(out); g = 1.0
for _ in range(6):
    y = tame(np.tanh(out * g * 0.5) / 0.5, PEAK); g *= 10 ** ((AIM - loud(y)) / 20)
y = tame(np.tanh(out * g * 0.5) / 0.5, PEAK)
end = int(0.5 * SR); y[-end:] *= np.linspace(1, 0, end)[:, None] ** 1.4
def write(name, x):
    with wave.open(str(here / name), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x + (rng.random(x.shape) - rng.random(x.shape)) / 65536, -1, 1) * 32767).astype("<i2").tobytes())
write("score.wav", y)
if "stems" in sys.argv:
    for k in mix: write(f"stem_{k}.wav", np.tanh(mix[k] * LEVEL[k] * (hush * ride)[:, None] * g * 0.8))
print(f"score.wav: {T:.1f} s, {loud(y):.1f} LUFS, peak {20 * np.log10(np.abs(y).max()):.2f} dB, gain {g:.2f}")
