"""The score of the Arteria launch film, synthesised from nothing with numpy: no samples, no presets. Released as CC0.
120 beats a minute, a sound for everything that moves on the page. Run: python3 score.py"""
import pathlib, wave
import numpy as np

SR, T = 48000, 42
rng = np.random.default_rng(11)
N = T * SR
dry, wet, duck = np.zeros((N, 2)), np.zeros((N, 2)), np.ones(N)

def tt(d): return np.arange(int(d * SR)) / SR
def add(s, at, vol=1.0, pan=0.0, send=0.0):
    i = int(round(at * SR))
    if i >= N: return
    if i < 0: s, i = s[-i:], 0
    s = s[: N - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    for k, g in ((0, l), (1, r)):
        dry[i:i + len(s), k] += s * vol * g
        if send: wet[i:i + len(s), k] += s * vol * g * send
def filt(x, lo=None, hi=None):
    f, k = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR)
    if lo: f = f / np.sqrt(1 + (k / lo) ** 6)
    if hi: f = f * (k / hi) ** 3 / np.sqrt(1 + (k / hi) ** 6)
    return np.fft.irfft(f, len(x))
def noise(d): return rng.standard_normal(int(d * SR))
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def fall(f0, f1, k, t): return 2 * np.pi * (f1 * t + (f0 - f1) * (1 - np.exp(-t * k)) / k)

def lub(v=1.0):
    t = tt(0.42); s = np.sin(fall(120, 46, 26, t)) * np.exp(-t * 11)
    return np.tanh((s + 0.35 * np.sin(fall(210, 80, 40, t)) * np.exp(-t * 26)) * 1.7) * v + 0.10 * filt(noise(0.42), 900) * np.exp(-t * 60)
def dub(): t = tt(0.3); return np.tanh((np.sin(fall(150, 62, 34, t)) * np.exp(-t * 17)) * 1.5) + 0.06 * filt(noise(0.3), 1200) * np.exp(-t * 80)
def kick(): t = tt(0.36); return np.tanh(np.sin(fall(230, 47, 38, t)) * np.exp(-t * 8.5) * 1.8) + 0.3 * filt(noise(0.36), None, 2500) * np.exp(-t * 500)
def clap():
    t = tt(0.3); n = filt(noise(0.3), 6500, 1000)
    return n * (np.exp(-t * 19) * 0.8 + sum(np.exp(-((t - d) * 420) ** 2) for d in (0, 0.011, 0.023)))
def hat(o=False): d = 0.22 if o else 0.05; t = tt(d); return filt(noise(d), None, 8000) * np.exp(-t * (16 if o else 85))
def bass(m, d, bite=1.0):
    t = tt(d); f = hz(m); s = sum(np.sin(2 * np.pi * f * k * t) / k * np.exp(-t * (1.2 + k * 2.2 / bite)) for k in range(1, 14))
    return np.tanh(s * 1.5) * np.minimum(1, (d - t) * 80) * np.minimum(1, t * 400)
def stab(ms, d=0.7):
    t = tt(d); s = np.zeros(len(t))
    for m in ms:
        for det in (-0.09, 0.0, 0.1):
            f = hz(m + det); p = rng.random() * 6.28
            s += sum(np.sin(2 * np.pi * f * k * t + p * k) / k * np.exp(-t * (3.5 + 1.5 * k)) for k in range(1, 12))
    return np.tanh(s / len(ms) * 0.8) * np.minimum(1, (d - t) * 30)
def pluck(m, d=0.5): t = tt(d); f = hz(m); return sum(np.sin(2 * np.pi * f * k * t + k) / k ** 1.3 * np.exp(-t * (6 + 4 * k)) for k in range(1, 9))
def bell(m, d=1.6): t = tt(d); f = hz(m); return (np.sin(2 * np.pi * f * t + 1.6 * np.sin(2 * np.pi * f * 3.51 * t) * np.exp(-t * 5)) * np.exp(-t * 3.2))
def pad(ms, d, lo=900, a=0.4, r=0.6):
    t = tt(d); s = np.zeros(len(t))
    for m in ms:
        for det in (-0.12, -0.04, 0.05, 0.13): s += 2 * ((hz(m + det) * t + rng.random()) % 1) - 1
    return filt(s, lo) / len(ms) / 3 * np.minimum(1, t / a) * np.minimum(1, (d - t) / r)
def whoosh(d=0.6, peak=0.7, bright=5000):
    t = tt(d); k = t / d; n = noise(d); a, b = filt(n, 600), filt(n, bright, 1200)
    e = np.where(k < peak, (k / peak) ** 3, ((1 - k) / (1 - peak)) ** 1.6)
    return (a * (1 - k) + b * k) * e
def rise(d, f0, f1):
    t = tt(d); k = t / d; p = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** k) / SR
    return (np.sin(p) + 0.4 * np.sin(2 * p) + 0.6 * filt(noise(d), 7000, 1500) * k) * k ** 2.2
def boom(): t = tt(2.2); return np.tanh(np.sin(fall(140, 34, 9, t)) * np.exp(-t * 2.1) * 2) + 0.5 * filt(noise(2.2), 1500) * np.exp(-t * 7)
def tick(m=96): t = tt(0.04); return np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 160) + 0.5 * filt(noise(0.04), None, 4000) * np.exp(-t * 300)

def beat(at, v=1.0): add(lub(), at, 0.95 * v); add(dub(), at + 0.25, 0.62 * v)
def pump(at, depth=0.55, d=0.24):
    i, n = int(at * SR), int(d * SR)
    duck[i:i + n] = np.minimum(duck[i:i + n], 1 - depth * (1 - np.arange(len(duck[i:i + n])) / n) ** 1.5)

music = np.zeros((N, 2))
def play(s, at, vol, pan=0.0, send=0.25):
    i = int(at * SR); s = s[: N - i]
    for k, g in ((0, np.cos((pan + 1) * np.pi / 4)), (1, np.sin((pan + 1) * np.pi / 4))):
        music[i:i + len(s), k] += s * vol * g * 1.414; wet[i:i + len(s), k] += s * vol * g * send

# Four chords, two seconds each: C, A minor, F, G, all night long.
C, Am, F, G = (36, [60, 64, 67, 71]), (33, [57, 60, 64, 67]), (29, [57, 60, 65, 69]), (31, [55, 59, 62, 67])
LOOP = [C, Am, F, G]
def marimba(m, d=0.6): t = tt(d); f = hz(m); return np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.28 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 22) + 0.10 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 60)
def snap(): t = tt(0.16); return filt(noise(0.16), 5000, 1500) * np.exp(-t * 34) * (1 - np.exp(-t * 900))
def tock(m=76): t = tt(0.12); return np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 45) + 0.3 * filt(noise(0.12), None, 3000) * np.exp(-t * 160)
def typing(a, b, v=0.05):
    t = a
    while t < b: add(tick(84 + int(rng.integers(0, 5))), t, v * (0.7 + 0.5 * rng.random()), rng.random() * 0.6 - 0.5); t += 0.034 + 0.018 * rng.random()
RIFF = [0, 2, 1, 3, 2, 0, 3, 1]
def groove(a, b, drums=True, bass_on=True, riff=0.2, high=False):
    for n in range(int(round((b - a) * 8))):
        t = a + n / 8; root, ch = LOOP[int(t // 2) % 4]
        if drums and n % 4 == 0: add(kick(), t, 0.62); pump(t, 0.4)
        if drums and n % 8 == 4: add(snap(), t, 0.5, 0, 0.3)
        if drums and n % 2: add(hat(), t, 0.05, 0.25)
        if bass_on and n % 8 in (0, 3, 6): play(bass(root, 0.32, 0.6), t, 0.30, 0, 0)
        if riff and n % 8 in (0, 2, 3, 5, 6): play(marimba(ch[RIFF[n % 8]] + 12), t, riff * (1 if n % 8 == 0 else 0.7), -0.35 if n % 2 else 0.35, 0.45)
        if high and n % 8 in (1, 4, 7): play(marimba(ch[(n * 3) % 4] + 24), t, riff * 0.4, 0.6, 0.6)
def chord(at, d, v=0.2, lo=1500): _, ch = LOOP[int(at // 2) % 4]; play(pad(ch, d, lo, 0.05, 0.3), at, v, 0, 0.6)
def move(at, v=0.28, d=0.7, pan=0.0): add(whoosh(d, 0.55, 3500), at - d * 0.5, v, pan, 0.2)

# 0-2.6 the title. Then it shrinks into the page, and the beat starts.
chord(0, 2.2, 0.30); play(marimba(72, 1.2), 0, 0.42, 0, 0.8); play(marimba(67, 1.2), 0.25, 0.26, -0.3, 0.8); play(marimba(76, 1.2), 0.5, 0.30, 0.3, 0.8)
groove(0.5, 2.5, drums=False, bass_on=False); add(kick(), 0, 0.5); move(3, 0.4, 0.9)
typing(3.1, 4.1); groove(3, 9.5)
for s in (3, 5, 7): chord(s, 2.0, 0.16)
# Every edit of the file is one note, the change in the picture its answer.
for i, m in enumerate((76, 79, 84)): add(tock(m), 5 + i, 0.30, -0.3, 0.3); play(marimba(m + 12, 0.9), 5.25 + i, 0.24, 0.4, 0.7)
move(9, 0.4, 0.9)
# 9.5-20 what it draws: one step up for each. The drums leave room for the chart.
groove(9.5, 12.5); groove(12.5, 14.5, drums=False); groove(14.5, 20, high=True, riff=0.24)
for i, s in enumerate((9.5, 11, 12.5, 15.5, 17, 18.5)):
    move(s + 0.05, 0.30, 0.45, 0.4); add(tock(72 + [0, 2, 4, 7, 9, 12][i]), s, 0.34, 0.2, 0.4); chord(s, 1.5, 0.16)
play(marimba(91, 0.8), 17.5, 0.22, 0.3, 0.7)
add(rise(0.7, 220, 520), 11.15, 0.05, 0.2, 0.3); play(marimba(88, 0.9), 11.85, 0.26, 0.3, 0.7); play(marimba(91, 0.9), 11.93, 0.22, 0.3, 0.7)
for i in range(20): add(marimba(72 + [0, 4, 7, 12][i % 4] + 12 * (i // 10), 0.3), 12.7 + i / 16, 0.05 + 0.004 * i, 0.4, 0.5)
for i in range(28): add(marimba([72, 76, 79, 84, 88][int(rng.integers(0, 5))] + 12, 0.3), 18.6 + 0.95 * i / 28, 0.05, rng.random() * 1.4 - 0.7, 0.8)
# 20-26 the check: less beat, a wrong note, then the right ones.
move(20.3, 0.4, 0.9); add(kick(), 20, 0.8); add(tock(72), 20, 0.3, 0, 0.4); groove(20.5, 23, drums=False, riff=0.12); chord(20.5, 1.5, 0.14); chord(22, 2, 0.14); typing(20.4, 20.7, 0.07)
for m in (63, 66): play(marimba(m, 0.9), 20.85, 0.34, 0, 0.5)
typing(22.25, 22.55, 0.07); add(tock(84), 22.75, 0.3, 0.3, 0.4); typing(23.25, 23.55, 0.07); groove(23, 26); chord(24, 2, 0.16)
for i, m in enumerate((76, 79, 84)): play(marimba(m + 12, 1.0), 24 + 0.08 * i, 0.30, 0.2, 0.7)
# 27-30 how fast: two figures count, and land one after the other.
move(26.25, 0.4, 0.8)
for i in range(18): add(tock(60 + i), 27 + 1.5 * i / 18, 0.10 + 0.006 * i, 0.2, 0.2)
play(marimba(84, 0.9), 28, 0.28, -0.4, 0.7)
add(rise(1.5, 110, 440), 27, 0.10, 0, 0.3); add(kick(), 28.5, 0.9); pump(28.5); chord(28.5, 1.4, 0.30, 2200)
for i, m in enumerate((72, 79, 84, 88)): play(marimba(m, 1.4), 28.5 + 0.03 * i, 0.30, 0.3 * (i - 1.5), 0.8)
groove(28.5, 37.5, high=True); move(29.95, 0.38, 0.8); chord(30, 2, 0.16)
# 30.4-33.3 the other tools: each bar stops on its own note.
for s, m in ((30.5, 91), (30.8, 84), (31.9, 67)): play(marimba(m, 1.0), s, 0.32, 0.2, 0.7)
move(33.65, 0.38, 0.8); chord(32, 1.5, 0.16)
for i, s in enumerate((34, 34.5, 35.5)): add(tock((72, 76, 79)[i]), s, 0.32, -0.2, 0.4)
chord(34, 2, 0.16); chord(36, 1.6, 0.16)
# 37.5-42 the name.
move(37.85, 0.42, 0.9); add(kick(), 38, 0.95); pump(38); play(pad([48, 55, 60, 64, 67, 71], 4.0, 1900, 0.02, 1.8), 38, 0.42, 0, 0.8); play(bass(36, 1.2, 0.6), 38, 0.36, 0, 0)
for i, m in enumerate((72, 76, 79, 83, 84, 88, 91)): play(marimba(m, 1.6), 38 + 0.06 * i, 0.32, 0.12 * (i - 3), 0.9)
groove(38.5, 40, drums=False, bass_on=False, riff=0.14)
add(tock(84), 39.5, 0.34, 0, 0.5); play(marimba(96, 1.4), 39.5, 0.26, 0, 0.9); play(marimba(84, 2.0), 40, 0.24, 0, 0.9)

# One room for everything: a second and a half of decaying noise.
t = tt(1.7); out = music * duck[:, None] + dry
for k in (0, 1):
    ir = filt(rng.standard_normal(len(t)), 5200, 250) * np.exp(-t * 4.2); ir /= np.sqrt((ir ** 2).sum())
    size = 1 << int(np.ceil(np.log2(N + len(ir))))
    out[:, k] += np.fft.irfft(np.fft.rfft(wet[:, k], size) * np.fft.rfft(ir, size), size)[:N] * 0.5
# About -14 LUFS, with the loudest peaks rounded off under -1.5 dB, which leaves room for what the encoder adds.
out *= 0.90
out = np.tanh(out * 1.05) / np.tanh(1.05) * 0.665
end = np.ones(N); n = int(0.35 * SR); end[-n:] = np.linspace(1, 0, n) ** 1.5
out *= end[:, None]
with wave.open(str(pathlib.Path(__file__).parent / "score.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
