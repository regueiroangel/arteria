#!/usr/bin/env python3
"""Writes the launch film, "One drop": arteria.json, from this script and the measured figures in data/.

  python3 build_film.py

There is no picture, no footage and no model file behind it. Every image is a `points` or a `pixels` layer: a formula that is
written in the JSON and worked out by the program for each frame.

Everything is on one clock: 150 beats a minute, so a beat is 0.4 s and 24 frames, a heartbeat is two beats. sound/score.py reads
the same clock from sound/cues.json, which this script writes too. Move something here and its sound moves with it."""
import functools, json, pathlib, re, subprocess, tempfile

here = pathlib.Path(__file__).resolve().parent
BIN = here.parent / "bin/arteria"
W, H, B = 1920, 1080, 0.4
BONE, INK, BLACK, RED, WHITE = "#f4ebdf", "#0a0708", "#050203", "#e3142b", "#ffffff"
FIRE = ["#2a0008", "#8c0a1c", RED, "#ff7a58", "#fff3ea"]
PRINT = ["#45030f", "#980b1d", RED, "#ff5a4a"]

# Every figure in the film was measured on this laptop and comes from a file. None is typed in here.
n = json.loads((here / "data/numbers.json").read_text())
runs = json.loads((here.parent / "bench/compare/results.json").read_text())
fast = {k: min(runs[k]) for k in ("arteria", "remotion", "moviepy", "draw")}

# ---------------------------------------------------------------- small helpers

cues = []
def cue(at, what, **more): cues.append({"at": round(at, 4), "what": what, **more})
def r(x): return round(x, 4)

@functools.lru_cache(None)
def boxes(text, size, weight, width, spacing=0.0):
    """How wide and high a text comes out: asked of the program, not guessed."""
    scene = {"scenes": [{"duration": 1, "layers": [{"type": "text", "text": text, "font": "flex", "weight": weight, "width": width, "size": size, "letterSpacing": spacing, "anchor": "top-left", "x": 0, "y": 0}]}]}
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f: json.dump(scene, f)
    out = subprocess.run([BIN, "boxes", f.name, "--at", "0"], capture_output=True, text=True, check=True).stdout
    pathlib.Path(f.name).unlink()
    w, h = re.search(r"\((\d+) x (\d+)\)", out).groups()
    return int(w), int(h)

def text(s, x, y, size, color, weight=800, width=100, anchor="center", **more):
    return {"type": "text", "text": s, "font": "flex", "weight": weight, "width": width, "size": size, "anchor": anchor, **({} if x is None else {"x": x, "y": y}), "color": color, **more}
def mono(s, x, y, size, color, anchor="left", **more):
    return {"type": "text", "text": s, "font": "mono-bold", "size": size, "anchor": anchor, "x": x, "y": y, "color": color, **more}
def points(count, colors, *formula, **more): return {"type": "points", "count": count, "colors": colors, **more, "formula": list(formula)}
def pixels(*formula, **more): return {"type": "pixels", **more, "formula": list(formula)}

scenes, clock = [], 0.0
def scene(name, beats, back, layers, eye=1700, camera=None, **more):
    """One shot. Returns the second it starts at."""
    global clock
    scenes.append({"id": name, "duration": r(beats * B), "background": back, "camera": {"perspective": eye, **(camera or {})}, **more, "layers": [{k: v for k, v in x.items() if v is not None} for x in layers if x]})
    at = clock
    clock += beats * B
    return at

def glow(bloom=0.35, hit=0.0, flare=0.0, vignette=0.25, **more):
    """How a dark shot is developed. `hit` splits the colours for the first moment after a cut, `flare` adds light for as long."""
    a = {}
    if hit: a["aberration"] = [[0, hit], [0.16, 0, "out-cubic"]]
    if flare: a["bloom"] = [[0, bloom + flare], [0.2, bloom, "out-cubic"]]
    return {"bloom": bloom, "bloomRadius": 44, "bloomFrom": 0.45, "vignette": vignette, **more, **({"animate": a} if a else {})}

def beats_of(count, at=0.0, step=2 * B, high=1.0):
    """A heart's double knock, `count` times: up fast, down, a smaller one, rest."""
    keys = [[r(at), 0]] if at == 0 else [[0, 0], [r(at), 0, "hold"]]
    for i in range(count):
        t = at + i * step
        keys += [[r(t + 0.07), high, "out-cubic"], [r(t + 0.24), 0.05, "in-out-sine"], [r(t + 0.31), 0.5 * high, "out-cubic"], [r(t + 0.6), 0, "in-out-sine"]]
        if i + 1 < count: keys.append([r(t + step), 0, "hold"])
    return keys

# ---------------------------------------------------------------- blood: one liquid, used for the drop and for the name

def liquid(*before, high, edge, step="2", ink=False):
    """Shades a wet surface. `high(p, q)` is its height, `edge(p, q)` the distance to its rim: functions of the formula. A soft box hangs above, a strip light stands at the right, and the paper below shines back. `ink` is the same liquid in black."""
    body = ["r = mix(0.20, 0.035, thick) * dif + shine * 0.9 + ground * 0.24 + rim * 0.20",
            "g = mix(0.15, 0.022, thick) * dif + shine * 0.9 + ground * 0.20 + rim * 0.18",
            "b = mix(0.15, 0.026, thick) * dif + shine * 0.9 + ground * 0.19 + rim * 0.18"] if ink else [
            "r = mix(0.96, 0.62, thick) * dif + shine + ground * 0.55 + rim * 0.18",
            "g = mix(0.10, 0.012, thick) * dif + shine * 0.94 + ground * 0.10 + rim * 0.10",
            "b = mix(0.13, 0.03, thick) * dif + shine * 0.92 + ground * 0.12 + rim * 0.11"]
    under = "r = mix(0.10, r, inside); g = mix(0.06, g, inside); b = mix(0.06, b, inside)" if ink else "r = mix(0.36, r, inside); g = mix(0.05, g, inside); b = mix(0.06, b, inside)"
    return [*before,
        f"h = {high}(x, y); e = {step}",
        f"nx = ({high}(x - e, y) - {high}(x + e, y)) / (2 * e); ny = ({high}(x, y - e) - {high}(x, y + e)) / (2 * e)",
        "l = 1 / length(nx, ny, 1); nx *= l; ny *= l; nz = l",
        "rx = 2 * nz * nx; ry = 2 * nz * ny; rz = 2 * nz * nz - 1; up = atan(-ry, rz); aside = atan(rx, rz)",
        "soft = smooth(0.46, 0.56, up) * smooth(1.80, 1.62, up) * smooth(0.74, 0.64, abs(rx + 0.12))",
        "strip = smooth(1.06, 1.14, aside) * smooth(1.52, 1.44, aside) * smooth(0.72, 0.50, abs(ry + 0.05))",
        "ground = smooth(0.7, 1.8, atan(max(ry, 0), rz)) * smooth(0, 0.6, ry) * 0.6; rim = 0.04 + 0.96 * pow(1 - nz, 4); shine = soft * 0.95 + strip * 0.60",
        "thick = 1 - exp(-h / 46); dif = 0.45 + 0.55 * sat(-ny * 0.75 - nx * 0.35 + nz * 0.35)",
        *body,
        # on the paper: a soft shadow, and inside it the light that came through
        f"inside = sat({edge}(x, y) * 0.8 + 0.5); far = {edge}(x - 10, y - 24); shade = 0.52 * max(exp(min(far, 0) / 24) - 0.04, 0)",
        under + "; a = max(inside, shade)"]

# ================================================================ 1  the claim, and a liquid that listens to it

def track(**more): return {"color": RED, "dotColor": RED, "labelColor": INK, "width": 3, "size": 26, "pad": 18, **more}

def roll(items, x, y, step, high, steps, make, w):
    """An odometer: `items` in a column behind a window that fades at its edges. `steps` = [(when, which one stands in the window, how long it takes)]."""
    keys = [[0, 0]]
    for when, k, secs in steps:
        keys += [[r(when), keys[-1][1], "hold"], [r(when + secs), -step * k, "out-back" if k == len(items) - 1 else "in-out-cubic"]]
    fade = {"type": "linear", "angle": 90, "stops": [[0, "#ffffff00"], [0.30, "#ffffff"], [0.70, "#ffffff"], [1, "#ffffff00"]]}
    return {"type": "group", "layers": [{"type": "group", "layers": [make(s, i, y + step * i) for i, s in enumerate(items)], "check": False, "animate": {"y": keys}}],
            "mask": {"type": "rect", "anchor": "left", "x": x - 40, "y": y, "w": w, "h": high, "fill": fade}}

def claim():
    """The first picture already says it all: the sentence, and a play button made of blood. Then the last word rolls through what AI made before, and the liquid takes the shape of each."""
    size, y, left = 150, 890, "An AI made this"
    a = boxes(left + " i", size, 780, 100)[0] - boxes("i", size, 780, 100)[0]
    b = boxes("film.", size, 900, 100)[0]
    x = round((W - a - b) / 2); slot = x + a
    turns = [(0.10, 1, 0.14), (0.28, 2, 0.14), (0.46, 3, 0.14), (0.64, 4, 0.20)]
    word = lambda s, i, y: text(s, slot, y, size, RED if i in (0, 4) else INK, 900 if i in (0, 4) else 780, anchor="left", **({"track": track(start=0.88, end=1.26, snap=0.14, pad=16)} if i == 4 else {}))
    into = lambda k: [[0, 0], [r(turns[k][0] - 0.02), 0, "hold"], [r(turns[k][0] + turns[k][2] + 0.04), 1, "out-back"]]
    kick = [[0, 0]]
    for when, _, secs in turns: kick += [[r(when), 0, "hold"], [r(when + 0.07), 1], [r(when + secs + 0.03), 0.25, "out-quad"]]
    kick += [[1.05, 0]]
    at = scene("claim", 4, BONE, [
        pixels(*liquid(
            # how far inside each shape a point is: a play button, three lines of text, a picture, the icon of an app
            "play(p, v) { a1 = ((272 - p) * 230 - v * 420) / 479; b1 = ((272 - p) * 230 + v * 420) / 479; return smin(smin(a1, b1, 70), p + 196, 70) + 16 }",
            "bar(p, v, c, d, k) = 52 - length(max(abs(p - c) - k, 0), v - d)",
            "lines(p, v) = 0 - smin(smin(0 - bar(p, v, 0, -150, 240), 0 - bar(p, v, 0, 0, 240), 26), 0 - bar(p, v, -80, 150, 160), 26)",
            "photo(p, v) = smin(smin(310 - abs(p), 222 - abs(v), 90) + 12, length(p - 150, v + 84) - 50, 24)",
            "icon(p, v) = 232 - pow(pow(abs(p), 5) + pow(abs(v), 5), 0.2)",
            "deep(p, q) { u1 = p / zoom; v1 = (q + 132) / zoom; o1 = atan(v1, u1); d1 = mix(mix(mix(mix(play(u1, v1), lines(u1, v1), m1), photo(u1, v1), m2), icon(u1, v1), m3), play(u1, v1), m4); return d1 + smooth(0, 150, length(u1, v1)) * (3 * sin(3 * o1 + t * 5) + 15 * kick * sin(4 * o1 - t * 40)) }",
            "M = mix(mix(mix(mix(150, 56, m1), 150, m2), 200, m3), 150, m4)",
            "rise(p, q) { s1 = 1 - sat(deep(p, q) / M); return 0.92 * M * pow(1 - s1 * s1, 0.6) * mix(1, 0.72, press) }",
            "brim(p, q) = deep(p, q) * zoom",
            high="rise", edge="brim", step="2 * max(1, zoom * 0.5)"),
            "r *= 1 - dark; g *= 1 - dark; b *= 1 - dark",
            skip=16, animate={"m1": into(0), "m2": into(1), "m3": into(2), "m4": into(3), "kick": kick, "press": [[0, 0], [1.02, 0, "hold"], [1.10, 1, "out-cubic"], [1.24, 0, "in-out-sine"]],
                              "zoom": [[0, 1.12], [0.12, 1, "out-cubic"], [0.64, 1, "hold"], [0.80, 1.14, "out-back"], [1.02, 1.12, "linear"], [1.11, 0.96, "out-cubic"], [1.24, 1.06, "in-out-sine"], [1.52, 9, "in-expo"], [1.6, 26, "linear"]],
                              "dark": [[0, 0], [1.36, 0, "hold"], [1.6, 0.85, "in-quad"]]}),
        {"type": "group", "pivot": [960, 420], "layers": [
            text(left, x, y, size, INK, 780, anchor="left"),
            roll(["film.", "text", "image", "app", "film."], slot, y, 300, 390, turns, word, 760),
        ], "animate": {"scale": [[0, 1.04], [0.4, 1, "out-expo"], [1.24, 1.01, "linear"], [1.56, 4.6, "in-expo"]], "opacity": [[0, 1], [1.5, 1, "hold"], [1.56, 0]]}},
    ], post={"animate": {"aberration": [[0, 0], [0.64, 0, "hold"], [0.66, 16], [0.84, 0, "out-cubic"], [1.3, 0, "hold"], [1.6, 26, "in-cubic"]]}})
    cue(at, "start")
    for i, (when, _, _) in enumerate(turns[:3]): cue(at + when, "tick", k=i)
    cue(at + 0.76, "land"); cue(at + 0.88, "lock"); cue(at + 1.04, "press"); cue(at + 1.2, "fall", d=0.4)

# ================================================================ 2  what it did without

BURST = ["k = floor(r3 * 5); R = 60 + 52 * k; a = r1 * tau; b = r2 * 2 - 1; q = sqrt(1 - b * b)",
         "x = q * cos(a) * R; y = b * R; z = q * sin(a) * R",
         "f = 0.0040; m = 250 * grow; T = t + seed",
         "for j in 5 { x += m * sin(y * f + T * 0.55 + j + k * 0.35); y += 0.8 * m * cos(z * f + 1.3 * j + T * 0.4); z += m * sin(x * f + 2.1 + T * 0.5); f *= 1.60; m *= 0.60 }",
         "s = 0.35 + 1.5 * grow; x *= s; y *= s; z *= s",
         "tone = 0.32 + 0.08 * k + 0.32 * noise(x / 300, y / 300, z / 300)"]
def without():
    """Two blows, black and paper: ink in water. The words are held by the marks of a camera tracker that has no camera."""
    lines = {"letters": {"stagger": 0.016, "from": "center", "animate": {"scale": [[0, 1.5], [0.16, 1, "out-expo"]], "rotate": [[0, -14], [0.2, 0, "out-expo"]], "opacity": [[0, 0], [0.04, 1]]}}}
    arc = {"along": "M250 500 Q960 720 1670 500", "progress": 0.5}
    grow = [[0, 0.10], [0.45, 0.72, "out-expo"], [0.8, 0.86, "linear"]]
    at = scene("camera", 2, BLACK, [
        points(900000, FIRE, *BURST, "light = 0.020 + 0.14 * smooth(0.05, 1.0, grow); size = 1.8", motionBlur=0, animate={"grow": grow, "rotateY": [[0, -30], [0.8, 14, "out-cubic"]], "seed": [[0, 0], [1, 0]]}),
        text("No camera.", None, None, 250, WHITE, 800, anchor="top", **arc, **lines, track=track(by="char", link=True, bow=60, start=0.10, stagger=0.02, snap=0.12, pad=8, width=2, size=24, label="{x}", color="#ff4a5c", labelColor=WHITE, dotColor="#00000000")),
    ], camera={"animate": {"z": [[0, 320], [0.25, 0, "out-expo"], [0.8, 60, "linear"]], "rotate": [[0, -5], [0.3, 0, "out-expo"]]}}, post=glow(0.45, 30, 1.2))
    cue(at, "burst"); [cue(at + 0.10 + 0.02 * i, "chirp", k=i) for i in range(0, 9, 2)]
    at = scene("footage", 2, BONE, [
        points(900000, ["#3a0610", "#8a0c1e", RED, "#ff5a4a"], *BURST, "light = 0.08 + 0.15 * smooth(0.05, 1.0, grow); size = 1.9", look="ink", motionBlur=0, animate={"grow": grow, "rotateY": [[0, 150], [0.8, 106, "out-cubic"]], "seed": [[0, 6], [1, 6]], "y": [[0, 540], [0.45, 660, "out-expo"], [0.8, 700, "linear"]]}),
        text("No footage.", 960, 540, 250, INK, 800, fitWidth=1640, **lines),
    ], camera={"animate": {"z": [[0, 320], [0.25, 0, "out-expo"], [0.8, 60, "linear"]], "rotate": [[0, 5], [0.3, 0, "out-expo"]]}}, post=glow(0, 30, 0, 0))
    cue(at, "burst", k=1)

# ================================================================ 3  what it is made of: this very file

def code():
    C, cw = 120, 27
    at = scene("code", 8, BLACK, [
        {**points(1, [RED, "#ff8a6a", WHITE],
            f"cu = max(curl, 0.004); R = {C} * {cw} / tau; th = (col - {C} / 2 + 0.5) / {C} * tau * cu; R1 = R / cu",
            "px = R1 * sin(th) + 640 * (1 - curl); pz = R1 * (cos(th) - 1); py = (row - 9) * 48 - go",
            "tip = lean * pi / 2; pz += R * lean; y = py * cos(tip) + pz * sin(tip); z = pz * cos(tip) - py * sin(tip); x = px; y -= 0",
            "size = 46", "tone = 0.1 + hash(row, 2) * 0.5 + 0.4 * hash(col, row)",
            "light = (0.95 - 0.72 * dim) * smooth(-9000, -1500, z) * smooth(1600, 900, z)",
            animate={"curl": [[0, 0], [1.3, 0, "hold"], [2.3, 1, "in-out-cubic"]], "lean": [[0, 0], [1.3, 0, "hold"], [2.3, 1, "in-out-cubic"]], "go": [[0, 0], [1.6, 900, "linear"], [3.2, 9500, "in-quad"]], "dim": [[0, 0], [0.4, 0, "hold"], [0.5, 1], [1.5, 1, "hold"], [1.7, 0]]}),
         "file": "arteria.json", "wrap": C, "font": "mono-bold", "count": None},
        text("One text file.", 960, 540, 190, WHITE, 800, start=0.4, end=1.6, enter={"type": "rise", "by": "word", "stagger": 0.06, "duration": 0.3}),
    ], transition={"type": "cells", "duration": 0.44, "from": "left", "size": 30, "look": "glyphs", "ground": BLACK, "ease": "linear"},
       camera={"animate": {"rotate": [[0, 0], [1.4, 0, "hold"], [3.2, 70, "in-cubic"]]}}, post={**glow(0.4, vignette=0), "animate": {"bloom": [[0, 0], [0.24, 0, "hold"], [0.5, 0.4]]}})
    cue(at, "cells", d=0.44); cue(at + 0.4, "word"); cue(at + 1.3, "curl", d=1.9)

# ================================================================ 4  down the artery

def artery():
    go, end = [[0, 0], [3.2, 46, "in-quad"]], [[0, 0], [1.8, 0, "hold"], [3.2, 1, "in-quad"]]
    at = scene("artery", 8, BLACK, [
        pixels(
            "px = x / 540; py = y / 540; s = 3; qx = px; qy = py",
            # the vessel bends: look for the depth at which this pixel meets its wall
            "for k in 5 { bx = 0.9 * (sin((s + go) * 0.21) - sin(go * 0.21) - 0.2 * s * cos(go * 0.21)); by = 0.7 * (sin((s + go) * 0.17 + 1) - sin(go * 0.17 + 1) - 0.16 * s * cos(go * 0.17 + 1)); qx = px - bx / s; qy = py - by / s; s = clamp(1.25 / max(length(qx, qy), 0.02), 0.4, 60) }",
            "a = atan(qy, qx); d = s + go",
            # its wall: soft folds across, swellings, small veins, and skin
            "wall(a, d) { ca = cos(a); sa = sin(a); f1 = sin(d * 2.6 + 2.2 * noise(ca * 1.4, sa * 1.4, d * 0.4)); return 0.34 * f1 * abs(f1) + 0.50 * noise(ca * 1.9, sa * 1.9, d * 1.1) + 0.16 * noise(ca * 5, sa * 5, d * 3.2) + 0.03 * noise(ca * 19, sa * 19, d * 13) }",
            "h = wall(a, d); ha = (wall(a + 0.03, d) - h) / 0.03; hd = (wall(a, d + 0.04) - h) / 0.04",
            "nx = -ha * 0.5; ny = -hd * 0.62; m = 1 / length(nx, ny, 1); nx *= m; ny *= m; nz = m",
            "lit = sat(0.30 + 0.55 * nz - 0.62 * ny - 0.20 * nx); wet = pow(sat(0.80 * nz - 0.56 * ny + 0.16 * nx), 26)",
            "vein = pow(1 - abs(noise(cos(a) * 2.6, sin(a) * 2.6, d * 0.9 + 4)), 26) + 0.6 * pow(1 - abs(noise(cos(a) * 5, sin(a) * 5, d * 1.9)), 26)",
            "far = exp(-s * 0.085); lamp = 1.25 / (0.55 + 0.16 * s); body = lit * lit * lamp",
            "r = 0.02 + 0.86 * body - 0.22 * vein * body; g = 0.003 + 0.17 * body * lit - 0.13 * vein * body; b = 0.008 + 0.16 * body * lit - 0.09 * vein * body",
            "r += wet * 0.62 * far; g += wet * 0.44 * far; b += wet * 0.40 * far",
            "f = 1 - exp(-s * s * (0.0011 + 0.05 * end * end)); r = mix(r, 1.0, f); g = mix(g, 0.16 + 0.80 * f * f, f); b = mix(b, 0.12 + 0.80 * f * f, f)",
            "f = smooth(0.80, 1, end); r += f; g += f; b += f; a = 1",
            every=3, animate={"go": go, "end": end}),
        # red blood cells: discs that are thin in the middle, each one tumbling on its own
        points(620000, ["#1c0004", "#8c0716", "#ff1f33", "#ffe9df"],
            "k = floor(u * 44); a = r1 * tau; q = sqrt(r2); side = r3 < 0.5 ? -1 : 1",
            "R = 104; e = sqrt(max(1 - q * q, 0.02)); w = 0.42 + 1.45 * q * q; lx = R * q * cos(a); lz = R * q * sin(a); ly = side * R * 0.34 * e * w",
            "slope = 0.34 * (2.9 * q * e - q * w / e); m = 1 / length(slope, 1); mx = -slope * cos(a) * m; my = side * m; mz = -slope * sin(a) * m",
            "w1 = hash(k, 1) * tau + t * (1 + 2 * hash(k, 2)); w2 = hash(k, 3) * tau + t * (0.6 + 1.6 * hash(k, 4)); c1 = cos(w1); s1 = sin(w1); c2 = cos(w2); s2 = sin(w2)",
            "ux = lx * c1 - ly * s1; uy = lx * s1 + ly * c1; vy = uy * c2 - lz * s2; vz = uy * s2 + lz * c2",
            "nx = mx * c1 - my * s1; uy = mx * s1 + my * c1; ny = uy * c2 - mz * s2; nz = uy * s2 + mz * c2",
            "cz = (hash(k, 5) * 7600 + go * 190 * (0.75 + 0.5 * hash(k, 6))) % 7600 - 6300; o = hash(k, 7) * tau; Q = 150 + 330 * sqrt(hash(k, 8))",
            "x = ux + Q * cos(o); y = vy + Q * sin(o); z = vz + cz",
            "lit = sat(-0.40 * nx - 0.60 * ny + 0.69 * nz); wet = pow(sat(-0.22 * nx - 0.33 * ny + 0.92 * nz), 30); back = pow(1 - abs(nz), 2.5)",
            "on = smooth(-6300, -4000, cz) * smooth(1250, 700, cz) * (1 - end); tone = sat(0.04 + 0.62 * lit * lit + 0.22 * back) + 0.6 * wet",
            "light = on; size = 3.6 * (on > 0)",
            look="ink", hide=40, animate={"go": go, "end": end}),
    ], camera={"animate": {"rotate": [[0, 0], [3.2, -38, "in-out-sine"]]}}, post=glow(0.3, 0, 0, 0.45))
    cue(at, "artery", d=3.2); cue(at + 0.8, "riser", d=2.4)

# ================================================================ 5  the gallery

overlay = []
def shot(name, line, beats, back, layers, **more):
    """A picture of the gallery with its museum label: what it is and, if there is time to read it, a line of the formula that draws it.
    Labels are in the overlay, so that they stay where they are whatever the camera does."""
    at = scene(name.lower(), beats, back, layers, **more)
    dark, when = back == BLACK, {"start": r(at), "end": r(at + beats * B)}
    overlay.append(text(name, 96, 922 if line else 984, 84, INK if back == BONE else WHITE, 760, anchor="left", **when))
    if line:
        assert any(line in x for y in layers for x in y.get("formula", [])), (name, line)
        overlay.append(mono(line, 98, 1004, 45, "#ff8f83" if dark else "#b30f21", **when))
    return at

def eye():
    at = shot("Eye", "rad = open + (440 - open) * s", 4, BLACK, [
        points(620000, ["#200006", RED, "#ff9a70", "#fff4e8"],
            "k = floor(r1 * 460); a = (k + hash(k) * 0.8) / 460 * tau; s = r2",
            "rad = open + (440 - open) * s",
            "w = 0.10 * noise(k * 0.7, s * 3, 1) + 0.05 * noise(cos(a) * 6, sin(a) * 6, s * 7 + open / 60)",
            "x = rad * cos(a + w); y = rad * sin(a + w); z = 60 * sin(s * pi) + 20 * hash(k, 5)",
            "tone = 0.22 + 0.62 * pow(1 - s, 1.5) + 0.38 * noise(cos(a) * 9, sin(a) * 9, s * 2)",
            "light = (0.10 + 0.34 * hash(k, 3) + 0.25 * smooth(0.10, 0, abs(s - 0.34))) * smooth(0, 0.04, s) * (1 - smooth(0.92, 1, s)); size = 1.9",
            gain=1.2, x=1090, y=490, animate={"open": [[0, 40], [0.16, 262, "out-expo"], [0.75, 205, "in-out-sine"], [0.8, 205], [0.92, 262, "out-expo"], [1.6, 190, "in-out-sine"]], "rotate": [[0, -14], [1.6, 6, "out-cubic"]], "rotateY": [[0, -16], [1.6, 12, "in-out-sine"]]}),
        # the window it looks at
        pixels("d1 = max(abs(x + 118 + y * 0.12) - 74, abs(y + 172) - 92); d2 = max(abs(x + 118 + y * 0.12) - 5, 0 - 1000); d3 = abs(y + 172) - 5; v = smooth(6, -6, d1) * smooth(-2, 4, abs(x + 118 + y * 0.12) - 5) * smooth(-2, 4, d3); r = 1; g = 0.96; b = 0.93; a = 0.82 * v", x=1090, y=490),
    ], camera={"animate": {"z": [[0, 520], [0.3, 60, "out-expo"], [1.6, 160, "linear"]]}}, post=glow(0.45, 30, 1.6))
    cue(at, "drop"); cue(at + 0.8, "kick2")

def rose():
    at = shot("Rose", "x = 520 * s * cos(a) * g", 4, BONE, [
        points(1400000, PRINT,
            "a = (4 + 20 * pow(r2, 1.15)) * pi; v = pow(r1, 0.62); p = pi / 2 * exp(-a / (8 * pi))",
            "m = 1 - (3.6 * a % tau) / pi; q = 1 - m * m * m * m / 2 + sin(15 * a) / 150",
            "e = 2 * (v * v - v) * (v * v - v) * sin(p); s = q * (v * sin(p) + e * cos(p)); k = q * (v * cos(p) - e * sin(p))",
            "g = grow", "x = 520 * s * cos(a) * g", "z = 520 * s * sin(a) * g; y = 190 - 520 * k * (0.55 + 0.45 * g)",
            "tone = 0.12 + 0.75 * pow(v, 5) + 0.25 * noise(x / 60, y / 60, z / 60)", "light = 0.05 + 0.34 * pow(1 - v, 2) + 0.55 * pow(v, 14) + 0.10 * r3; size = 2",
            look="ink", hide=14, gain=2.5, x=1080, y=520, rotateX=-52, animate={"grow": [[0, 0.25], [0.7, 0.94, "out-expo"], [1.6, 1.04, "linear"]], "rotateY": [[0, -100], [0.7, 0, "out-expo"], [1.6, 40, "linear"]]}),
    ], camera={"animate": {"z": [[0, 300], [0.3, 0, "out-expo"], [1.6, 60, "linear"]]}})
    cue(at, "shot", k=0)

def jelly():
    at = shot("Jellyfish", "by = -250 * cos(lat)", 4, BLACK, [
        points(620000, FIRE,
            "part = r1 < 0.42 ? 0 : (r1 < 0.80 ? 1 : 2)",
            "a = r2 * tau; s = sqrt(r3); lat = s * 1.72; R = 330 * (1 - 0.18 * beat * s); rim = 1 + 0.045 * sin(a * 16) * smooth(0.7, 1, s)",
            "bx = R * sin(lat) * cos(a) * rim; bz = R * sin(lat) * sin(a) * rim", "by = -250 * cos(lat) * (1 + 0.16 * beat) + 24 * beat * s",
            "k = floor(r2 * 46); b = k / 46 * tau; h = r3; w = h * 900; sway = 26 * h * sin(w / 92 - t * 4 + k * 1.7) + 90 * h * noise(k * 3.1, w / 420 - t * 0.7, 2)",
            "tx = R * 0.96 * (1 - 0.34 * h) * cos(b) + sway * cos(b * 3); tz = R * 0.96 * (1 - 0.34 * h) * sin(b) + sway * sin(b * 3); ty = 40 + 24 * beat + w",
            "j = floor(r2 * 5); c = j / 5 * tau; f = r4 * 2 - 1; g = r3 * 640; fr = (30 + 46 * sin(g / 110)) * f; cu = g / 60 + j * 2 - t * 3",
            "ax = 74 * cos(c) + fr * cos(cu) + 22 * f * sin(g / 9 + j); az = 74 * sin(c) + fr * sin(cu); ay = -60 + g + 30 * beat",
            "x = part == 0 ? bx : (part == 1 ? tx : ax); y = (part == 0 ? by : (part == 1 ? ty : ay)) - 190; z = part == 0 ? bz : (part == 1 ? tz : az)",
            "rib = pow(abs(cos(a * 8)), 40)",
            "light = part == 0 ? 0.07 + 0.5 * pow(s, 9) + 0.30 * rib * s : (part == 1 ? 0.55 * (1 - h) * (1 - h) + 0.03 : 0.16 * (1 - g / 660))",
            "tone = part == 0 ? 0.52 + 0.4 * pow(s, 5) + 0.25 * rib : (part == 1 ? 0.85 - 0.6 * h : 0.50 + 0.3 * abs(f)); size = 1.8",
            gain=1.5, x=1080, rotateX=-14, scale=0.95, rotate=-14, animate={"beat": [[0, 1], [0.5, 0, "in-out-sine"], [0.8, 1, "out-cubic"], [1.4, 0, "in-out-sine"], [1.6, 0.4]], "y": [[0, 760], [0.5, 560, "out-expo"], [1.6, 470, "linear"]], "rotateY": [[0, -30], [1.6, 30, "linear"]]}),
    ], post=glow(0.4, 18, 0.6))
    cue(at, "shot", k=1); cue(at + 0.8, "kick2")

TREE = [
    "L = floor(pow(r1, 0.62) * 13); x = 0; y = 470; z = 0; dx = 0; dy = -1; dz = 0; len = 200; w = 34; last = 34; path = floor(r2 * 8192)",
    "for k in 13 {", "  on = k <= L; go = on * len * (k == L ? r3 : 1)",
    "  x += dx * go; y += dy * go; z += dz * go; last = on ? w * (1 - 0.32 * (k == L ? r3 : 1)) : last",
    "  me = path % pow(2, k + 1); s = floor(me / pow(2, k)) * 2 - 1",
    "  an = hash(me, k) * tau; tilt = s * (0.30 + 0.34 * hash(me, k, 3))",
    "  dx += cos(an) * tilt; dz += sin(an) * tilt; dy -= 0.03; m = 1 / length(dx, dy, dz)",
    "  dx *= m; dy *= m; dz *= m; len *= 0.80; w *= 0.68", "}",
    "o = r4 * tau; q = last * sqrt(hash(i)) * 0.5; x += q * cos(o); z += q * sin(o); y += q * 0.3 * sin(o)",
    "leaf = L >= 11; far = leaf * 58; x += far * (hash(i, 1) - 0.5); y += far * (hash(i, 2) - 0.5); z += far * (hash(i, 3) - 0.5)",
    "sway = (470 - y) / 900; x += 26 * sway * sway * sin(t * 2.2 + y / 190 + z / 300)",
    "tone = leaf ? 0.62 + 0.38 * r4 : 0.05; light = (leaf ? 0.42 : 0.6) * sat((grow * 14.4 - L - (L < 12) * r3) * 3); size = leaf ? 2.4 : 1.9"]
def tree():
    at = shot("Tree", "len *= 0.80; w *= 0.68", 4, BONE, [
        points(620000, ["#12060a", "#4a0510", RED, "#ff4438"], *TREE, look="ink", x=1130, y=570, animate={"grow": [[0, 0.30], [0.7, 1, "out-quad"]], "rotateY": [[0, -60], [0.7, 10, "out-expo"], [1.6, 40, "linear"]]}),
    ], camera={"animate": {"z": [[0, 160], [0.3, 0, "out-expo"], [1.6, 60, "linear"]]}})
    cue(at, "shot", k=2)

def butterfly():
    at = shot("Butterfly", None, 2, RED, [
        points(420000, [WHITE, WHITE],
            "a = u * 24 * pi", "R = exp(sin(a)) - 2 * cos(4 * a) + pow(abs(sin((2 * a - pi) / 24)), 5); s = pow(r1, 0.35); lines = pow(abs(cos(s * 22)), 12)",
            "px = R * sin(a) * s * 116; py = -R * cos(a) * s * 116 + 40; fl = 0.18 + 0.95 * flap", "x = px * cos(fl); z = abs(px) * sin(fl); y = py",
            "light = 0.02 + 0.16 * pow(s, 12) + 0.08 * lines; size = 1.8",
            gain=1.6, x=1080, y=530, rotateX=-16, animate={"flap": [[0, 1.1], [0.2, 0, "out-cubic"], [0.42, 0.62, "in-out-sine"], [0.6, 0, "in-out-sine"], [0.8, 0.3, "in-sine"]], "rotateY": [[0, -26], [0.8, 10, "out-cubic"]], "rotate": [[0, -14], [0.8, 6, "out-cubic"]]}),
    ])
    cue(at, "shot", k=3)

def sea():
    at = shot("Sea", None, 2, BLACK, [
        points(800000, FIRE,
            "px = (r1 - 0.5) * 5200; pz = 900 - r2 * r2 * 5200; h = 0; f = 0.0018; m = 120; q = px; w = pz - t * 900; c = 0",
            "for k in 5 {", "  h += m * (1 - 2 * abs(sin(q * f + t * 1.5 + 0.9 * sin(w * f * 1.2 + k))))", "  c = q * 0.8 - w * 0.6; w = q * 0.6 + w * 0.8; q = c; f *= 1.75; m *= 0.5", "}",
            "sun = r3 < 0.25; o = r1 * tau; Q = 1500 * sqrt(r2); x = sun ? Q * cos(o) : px; y = sun ? Q * sin(o) - 560 : 330 - h * 1.35; z = sun ? -5200 : pz",
            "tone = sun ? 0.50 + 0.10 * smooth(300, -1900, y) : smooth(-120, 250, h); light = sun ? 0.085 * smooth(-0.15, 0.1, sin(y / 74) + 1 - (y + 1700) / 1500) : 0.12 + 0.9 * pow(tone, 3); size = sun ? 24 : 3.4", gain=1.3, hide=60),
    ], camera={"animate": {"y": [[0, 130], [0.8, -40, "out-cubic"]]}}, post=glow(0.4, 18, 0.5))
    cue(at, "shot", k=4)

def galaxy():
    at = shot("Galaxy", None, 2, BLACK, [
        points(800000, FIRE,
            "q = pow(r1, 1.7); R = 40 + 900 * q; arm = floor(r2 * 2) * pi; n1 = r3 + hash(i, 5) + hash(i, 6) - 1.5; n2 = r4 + hash(i, 7) + hash(i, 8) - 1.5",
            "a = arm + log(R / 40) * 2.35 + n1 * (0.55 + 0.35 * (1 - q)) - t * 190 / (R + 90); core = r2 > 0.86",
            "x = core ? 130 * n1 : R * cos(a); z = core ? 130 * n2 : R * sin(a); y = core ? 70 * (hash(i, 9) + hash(i, 10) - 1) : 26 * n2 * (1 - 0.6 * q)",
            "tone = core ? 0.95 : 0.80 - 0.65 * q + 0.35 * noise(x / 90, z / 90, 1)", "light = (core ? 0.4 : 0.35) * (hash(i, 11) > 0.995 ? 14 : 1) * (0.4 + 0.6 * smooth(-0.3, 0.4, noise(x / 130, z / 130, 4))); size = 1.8",
            y=500, rotateX=-58, rotate=-18, animate={"rotateY": [[0, -30], [0.8, 24, "out-cubic"]]}),
    ], camera={"animate": {"z": [[0, 600], [0.36, 60, "out-expo"], [0.8, 100, "linear"]]}}, post=glow(0.4, 18, 0.6))
    cue(at, "shot", k=5)

def chaos():
    at = shot("Chaos", None, 2, BLACK, [
        points(700000, FIRE,
            "x = (r1 - 0.5) * 4; y = (r2 - 0.5) * 4; q = 0; w = 0; A = 1.4 + 0.10 * t; B = -2.3; C = 2.4 - 0.12 * t; D = -2.1",
            "for k in 7 {", "  q = sin(A * y) - cos(B * x); w = sin(C * x) - cos(D * y); x = q; y = w", "}",
            "tone = 0.45 + 0.28 * x; x *= 400; y *= 250; z = 160 * sin(x / 260); light = 0.10; size = 1.6", gain=2.4, y=520),
    ], camera={"animate": {"z": [[0, 240], [0.4, 0, "out-expo"]], "rotateY": [[0, -22], [0.8, 12, "out-cubic"]]}}, post=glow(0.4, 18, 0.6))
    cue(at, "shot", k=6)

def rush():
    """Eight pictures, half a beat each. All of them on black, so the frame does not flash."""
    lit = "lit = sat(-0.5 * nx - 0.6 * ny + 0.62 * nz); back = pow(1 - abs(nz), 3)"
    SHOTS = [
        ("shell", dict(hide=10, rotateX=20, animate={"rotateY": [[0, -50], [0.2, -20]], "rotate": [[0, -10], [0.2, 10]]}), 700000, [
            "a = (pow(r1, 0.55) - 1) * 6.2 * pi; g = exp(0.175 * a); b = r2 * tau; c = 225 * g; R = 375 * g",
            "x = (R + c * cos(b)) * cos(a); y = (R + c * cos(b)) * sin(a) - 20; z = c * sin(b); nx = cos(b) * cos(a); ny = cos(b) * sin(a); nz = sin(b)", lit,
            "rib = pow(0.5 + 0.5 * sin(a * 34 + 2 * sin(b)), 3); light = 0.03 + 0.4 * lit * lit + 0.2 * back + 0.1 * rib; tone = 0.25 + 0.5 * lit + 0.25 * rib; size = 2"]),
        ("moon", dict(hide=14, animate={"rotateY": [[0, -20], [0.2, 20]]}), 700000, [
            "nz = r2 * 2 - 1; q = sqrt(1 - nz * nz); a = r1 * tau; nx = q * cos(a); ny = q * sin(a)",
            "c = 0; f = 1.7; m = 1; for k in 5 { d = abs(noise(nx * f + 3, ny * f, nz * f + k)); c += m * (smooth(0.0, 0.16, d) - 1.3 * smooth(0.30, 0.12, d)); f *= 1.9; m *= 0.55 }",
            "R = 390 + 9 * c; x = nx * R; y = ny * R; z = nz * R; l = sat(-0.75 * nx - 0.35 * ny + 0.35 * nz); light = 0.01 + 0.62 * l * (0.55 + 0.20 * c); tone = 0.3 + 0.65 * l; size = 2"]),
        ("knot", dict(hide=16, animate={"rotateY": [[0, -40], [0.2, 0]], "rotate": [[0, 0], [0.2, 20]]}), 700000, [
            "a = r1 * tau; b = r2 * tau; P(k) = cos(3 * k) * 0.45 + 1; X(k) = P(k) * cos(2 * k) * 300; Y(k) = P(k) * sin(2 * k) * 300; Z(k) = sin(3 * k) * 150",
            "e = 0.01; tx = X(a + e) - X(a); ty = Y(a + e) - Y(a); tz = Z(a + e) - Z(a); m = 1 / length(tx, ty, tz); tx *= m; ty *= m; tz *= m",
            "ux = ty; uy = -tx; uz = 0; m = 1 / length(ux, uy); ux *= m; uy *= m; vx = ty * uz - tz * uy; vy = tz * ux - tx * uz; vz = tx * uy - ty * ux",
            "nx = ux * cos(b) + vx * sin(b); ny = uy * cos(b) + vy * sin(b); nz = uz * cos(b) + vz * sin(b); R = 74; x = X(a) + nx * R; y = Y(a) + ny * R; z = Z(a) + nz * R", lit,
            "light = 0.03 + 0.42 * lit * lit + 0.35 * back + 1.6 * pow(sat(-0.28 * nx - 0.33 * ny + 0.9 * nz), 40); tone = 0.2 + 0.55 * lit + 0.2 * back; size = 2"]),
        ("sunflower", dict(rotateX=-30, animate={"rotate": [[0, -16], [0.2, 10]]}), 420000, [
            "k = floor(u * 1400); a = k * 2.399963; R = 12.4 * sqrt(k); q = sqrt(r1) * (5 + 0.012 * k * 0.9); b = r2 * tau; h = sqrt(max(1 - r1, 0))",
            "x = R * cos(a) + q * cos(b); y = R * sin(a) + q * sin(b); z = 60 - R * R / 1900 + q * h; tone = 0.15 + 0.8 * h * (0.4 + 0.6 * hash(k)) ; light = 0.10 + 0.55 * pow(h, 3) * (0.5 + 0.5 * sin(k / 12 - t * 20)); size = 2"]),
        ("helix", dict(rotate=24, animate={"rotateX": [[0, 0], [0.2, 40]]}), 700000, [
            "k = floor(r1 * 34); bar = r2 < 0.42; c = (r3 - 0.5); s = r4 < 0.5 ? 0 : pi; x = bar ? (k - 16.5) * 62 : (r1 - 0.5) * 2200; a = x / 210; b = hash(i, 1) * tau; q = 24 * (bar ? 0.5 : 1)",
            "R = 250; y = bar ? R * 2 * c * cos(a) : R * cos(a + s); z = bar ? R * 2 * c * sin(a) : R * sin(a + s); x += q * cos(b); y += q * sin(b) * 0.8; z += q * sin(b) * 0.6",
            "tone = bar ? 0.35 + 0.5 * (c > 0) : 0.62 + 0.3 * cos(b); light = (0.16 + 0.3 * sat(cos(b + 2))) * smooth(-420, 260, z); size = 2"]),
        ("wave", dict(animate={"rotateX": [[0, -52], [0.2, -44]], "rotateY": [[0, -10], [0.2, 10]]}), 700000, [
            "x = (r1 - 0.5) * 2400; z = (r2 - 0.5) * 2000; R = length(x, z); y = 190 * cos(R / 46 - t * 16) * exp(-R / 420); tone = 0.42 + y / 260; light = (0.14 + 0.6 * sat(y / 150)) * smooth(1150, 300, R); size = 2.2"]),
        ("bloom", dict(rotateX=-46, animate={"rotateY": [[0, -10], [0.2, 26]]}, hide=12), 800000, [
            "a = r1 * tau; v = r2; k = floor(r3 * 6); R = (150 + 72 * k) * (0.55 + 0.45 * abs(cos(a * 2.5 + k * 0.63))) ; x = v * R * cos(a); z = v * R * sin(a); y = 60 - (330 - 52 * k) * pow(v, 1.7) + 30 * v * sin(a * 9 + k)",
            "tone = 0.22 + 0.34 * pow(v, 3) + 0.05 * k; light = 0.05 + 0.34 * pow(v, 6) + 0.08 * pow(abs(sin(a * 40)), 6); size = 2"]),
        ("star", dict(animate={"rotate": [[0, 0], [0.2, 14]]}), 800000, [
            "nz = r2 * 2 - 1; q = sqrt(1 - nz * nz); a = r1 * tau; nx = q * cos(a); ny = q * sin(a); s = fbm(nx * 2.2, ny * 2.2, nz * 2.2 + t * 2, 5); R = 150 + 900 * pow(sat(0.5 + s), 3) * pow(r3, 2.4) + 60 * r3",
            "x = nx * R; y = ny * R; z = nz * R; tone = 1.05 - R / 620; light = 0.16 * exp(-(R - 150) / 260) + 0.02; size = 1.8"]),
    ]
    for i, (name, more, count, formula) in enumerate(SHOTS):
        at = scene(name, 0.5, BLACK, [points(count, FIRE, *formula, gain=1.5, **more)], camera={"animate": {"z": [[0, 260], [0.2, 0, "out-cubic"]]}}, post=glow(0.4, 16, 0.5))
        cue(at, "flick", k=i)

# ================================================================ 6  the heart

HEART = [
    "ball(x, y, z, a, b, c, R) = length(x - a, y - b, z - c) - R",
    # a tube that grows thinner, round at both ends
    "tube(x, y, z, ax, ay, az, bx, by, bz, R, Q) { ux = bx - ax; uy = by - ay; uz = bz - az; l = length(ux, uy, uz); px = x - ax; py = y - ay; pz = z - az; v = (px * ux + py * uy + pz * uz) / l; q = sqrt(max(px * px + py * py + pz * pz - v * v, 0)); s = (R - Q) / l; k = sat((v - q * s / sqrt(1 - s * s)) / l); return length(q, v - k * l) - mix(R, Q, k) }",
    "body(x, y, z) {",
    "  d = tube(x, y, z, -30, -44, -4, 70, 190, 16, 170, 66)",
    "  d = smin(d, tube(x, y, z, 62, -40, 44, 86, 140, 34, 134, 80), 60)",
    "  d = smin(d, ball(x, y, z, -132, -142, -14, 88), 72)",
    "  d = smin(d, ball(x, y, z, 124, -160, -40, 78), 70)",
    "  arch = y > -285 ? length(length(x + 6, y + 285) - 88, z + 14) : length(length(x + 6, y + 285) - 88, z + 14)",
    "  arch = max(arch - 41, y + 262)", "  d = smin(d, arch, 24)",
    "  d = smin(d, tube(x, y, z, -92, -280, -14, -70, -120, 6, 41, 44), 26)",
    "  d = smin(d, tube(x, y, z, 82, -280, -14, 96, -120, -60, 38, 34), 22)",
    "  d = smin(d, tube(x, y, z, 52, -120, 66, -4, -286, 50, 50, 42), 26)",
    "  d = smin(d, tube(x, y, z, -4, -286, 50, 96, -330, -20, 40, 30), 18)",
    "  d = smin(d, tube(x, y, z, -150, -180, -20, -160, -420, -16, 38, 34), 24)",
    "  d = smin(d, tube(x, y, z, -44, -350, -14, -62, -462, -14, 19, 16), 14)",
    "  d = smin(d, tube(x, y, z, 2, -366, -14, 4, -476, -14, 18, 15), 14)",
    "  d = smin(d, tube(x, y, z, 44, -350, -14, 70, -456, -14, 18, 15), 14)",
    "  return d }",
    # throw points into the space around it, keep those that fall near its skin, and let them down onto it
    "x = 0; y = 0; z = 0; d = 999; got = 0",
    "for k in 9 { px = (hash(i, k, 1) - 0.5) * 620; py = -120 + (hash(i, k, 2) - 0.5) * 790; pz = (hash(i, k, 3) - 0.5) * 470; pd = body(px, py, pz); hit = (1 - got) * (abs(pd) < 26); x = hit ? px : x; y = hit ? py : y; z = hit ? pz : z; got = max(got, hit) }",
    "e = 3; gx = 0; gy = 0; gz = 0; m = 0",
    "for k in 4 { d = body(x, y, z); gx = body(x + e, y, z) - d; gy = body(x, y + e, z) - d; gz = body(x, y, z + e) - d; m = 1 / length(gx, gy, gz); gx *= m; gy *= m; gz *= m; x -= gx * d; y -= gy * d; z -= gz * d }",
    # the coronary arteries: a trunk down the front, and branches that leave it at a slant and grow thin
    "low = smooth(-190, -60, y + 0.25 * x); side = gz > 0 ? 1 : -1; run = (y + 150) / 380; cx = 36 + 62 * run + 16 * sin(run * 7) - 60 * (side < 0); off = x - cx; o = abs(off)",
    "step_ = 96; v = y - o * (0.55 + 0.35 * noise(y / 130, side)) - 0.0016 * o * o + 20 * noise(x / 46, y / 90, side * 3) + 26 * noise(y / 90, 2 + side) + (off > 0 ? 40 : 0); near = abs(fract(v / step_) - 0.5) * step_",
    "wide = 8 - 0.026 * o; twig = o > 4 ? sat(1 - near / max(wide, 2)) * sat(1.7 - o / 105) : 0; trunk = sat(1 - abs(off) / (12 - 6 * run)); ring = sat(1 - abs(y + 112 + 0.25 * x + 14 * sin(x / 44)) / 9) * 0.8",
    "v2 = x * 0.8 + y * 0.5 + 12 * noise(x / 30, y / 30, 5); fine = pow(sat(1 - abs(fract(v2 / 37) - 0.5) * 37 / 2.6), 1) * smooth(0.1, 0.5, noise(x / 70, y / 70, side)) * 0.5",
    "vein = max(max(twig, trunk), max(ring, fine)) * low; vein = max(vein, ring); up = sqrt(sat(vein))",
    "fib = noise(x / 13 + y / 26, y / 60 - x / 40, z / 13); fat = smooth(0.1, 0.6, noise(x / 60, y / 60, z / 60 + 9)) * smooth(60, -120, y) * low",
    "x += gx * (up * 5.5 + fib * 2.2); y += gy * (up * 5.5 + fib * 2.2); z += gz * (up * 5.5 + fib * 2.2)",
    # the bump of the vessels and of the fibres turns the skin a little, so that it glitters
    "gx += 0.24 * noise(x / 9 + y / 20, y / 44, 1) + 0.3 * twig * sign(fract(v / step_) - 0.5) * low; gy += 0.24 * noise(x / 9 + y / 20, y / 44, 7) + 0.3 * twig * sign(fract(v / step_) - 0.5) * low; m = 1 / length(gx, gy, gz); gx *= m; gy *= m; gz *= m",
    # from here on it moves: the knock runs from the tip upwards, then the whole thing turns
    "bt = beat * (0.35 + 0.65 * smooth(-220, 160, y)); X = x * (1 - 0.095 * bt); Z0 = z * (1 - 0.095 * bt); Y = y + 118 - 20 * bt - 12 * beat",
    "c = cos(spin); s = sin(spin); x = X * c + Z0 * s; z = Z0 * c - X * s; y = Y; nx = gx * c + gz * s; nz = gz * c - gx * s; ny = gy",
    "lit = sat(-0.48 * nx - 0.36 * ny + 0.80 * nz); wet = pow(sat(-0.25 * nx - 0.19 * ny + 0.95 * nz), 90); back = pow(1 - abs(nz), 3) * sat(0.4 + nx); wet2 = pow(sat(0.62 * nx - 0.1 * ny + 0.78 * nz), 60)",
    "tone = 0.13 + 0.46 * lit + 0.10 * fib + 0.30 * vein + 0.10 * fat + 0.5 * wet + 0.05 * beat; light = got * (0.03 + 0.26 * lit * lit + 0.30 * back + 0.40 * wet + 0.4 * wet2 + 0.28 * vein * (0.3 + lit) + 0.03 * beat) * on; size = 2",
    # and then it lets go: everything turns and falls into one drop
    "f = sat(fall * 1.45 - 0.45 * r4); f = f * f * (3 - 2 * f); q = mix(1, 0.02, f); w = f * 4; X = x * q; Z0 = z * q; m = 46 * f / length(nx, ny, nz); x = X * cos(w) + Z0 * sin(w) + nx * m; z = Z0 * cos(w) - X * sin(w) + nz * m; y = y * q + ny * m",
    "light *= mix(1 + 14 * f * (1 - f), 0.05, smooth(0.75, 1, f)); tone = mix(tone, 0.3 + 0.4 * lit, f)",
]
def heart():
    first = 0.8
    spin = [[0, -0.9], [first, -0.75], [5.4, 0.55, "in-out-sine"], [6.4, 2.2, "in-cubic"]]
    lines = {"weight": 780, "anchor": "left", "enter": {"type": "rise", "by": "word", "stagger": 0.06, "duration": 0.35}, "exit": {"type": "fade", "duration": 0.2}}
    at = scene("heart", 16, BLACK, [
        # dust that hangs in the room; every knock drives a shell of it outwards
        points(160000, FIRE,
            "R = 300 + 1500 * pow(r1, 0.6); a = r2 * tau; v = r3 * 2 - 1; w = sqrt(1 - v * v); q = (t - 0.8) % 0.8; near = exp(0 - pow((R - 260 - q * 2300) / 110, 2)) * (t > 0.8) * (t < 5.6)",
            "R += 60 * near; x = R * w * cos(a + t * 0.05); y = R * v * 0.8; z = R * w * sin(a + t * 0.05) - 200; y += 14 * noise(x / 200, z / 200, t)",
            "tone = 0.25 + 0.55 * near; light = (0.06 + 0.9 * near * smooth(1700, 300, R)) * on; size = 2.4",
            y=550, x=590, animate={"on": [[0, 0], [first, 0, "hold"], [first + 0.4, 1], [5.4, 1, "hold"], [5.9, 0]]}),
        points(1000000, ["#1c0005", "#7d0818", RED, "#ff8468", "#fff6ef"], *HEART, hide=20, gain=1.1, y=550, scale=1.06,
            animate={"beat": beats_of(6, first), "spin": spin, "on": [[0, 0], [first - 0.02, 0, "hold"], [first + 0.05, 1.0], [first + 0.7, 0.62, "out-cubic"], [first + 0.82, 1]],
                     "fall": [[0, 0], [5.5, 0, "hold"], [6.25, 1, "in-out-quad"]], "x": [[0, 590], [5.4, 590, "hold"], [6.25, 960, "in-out-cubic"]]}),
    ], camera={"animate": {"z": [[0, -60], [5.4, 60, "in-out-sine"], [6.4, 200, "in-cubic"]]}}, post=glow(0.42, 0, 0, 0.3))
    overlay.append(text("1,000,000 points.", 1000, 480, 96, WHITE, start=r(at + first + 1.6), end=r(at + 5.6), **lines))
    overlay.append(text("One formula.", 1000, 600, 96, WHITE, start=r(at + first + 2.4), end=r(at + 5.6), **lines))
    cue(at, "silence", d=first)
    for i in range(6): cue(at + first + 0.8 * i, "heart", k=3 + i)
    cue(at + 5.6, "suck", d=0.8)

# ================================================================ 7  fast, light

def race():
    """The same five seconds of video, made by three programs, and the wait is the real one: the front of each liquid moves as fast as that program worked."""
    done, x0, x1, R, rows, long = fast["arteria"], 560, 1452, 66, (452, 664, 876), 4.8
    at = scene("race", 12, BONE, [])                         # it is over after a third of it: then there is time to read, while the others are still at it
    layers = scenes[-1]["layers"]
    layers += [text("The same video, in real time.", 96, 186, 118, INK, 820, anchor="left", enter={"type": "rise", "by": "word", "stagger": 0.025, "duration": 0.2})]
    for y, name, key in zip(rows, ("Arteria", "Remotion", "MoviePy"), ("arteria", "remotion", "moviepy")):
        mine, end = key == "arteria", fast[key]
        go = min(1, long / end)
        front = [[0, 2 * R], [r(done if mine else long), r(2 * R + (x1 - x0 - 2 * R) * go), "linear"]]
        w = x1 - x0
        layers += [
            text(name, 96, y, 92, RED if mine else INK, 860 if mine else 700, anchor="left"),
            # the empty channel, then what runs in it
            {"type": "rect", "x": x0, "y": y - R, "w": w, "h": 2 * R, "radius": R, "fill": "#e3d6c6", "anchor": "top-left"},
            pixels(*liquid(
                f"L = {w / 2:.0f}; ripple(p) = 5 * sin(p / 44 - t * 11) * exp(-abs(p + L - front) / 210) + 9 * hit * sin((p + L) / 60 - t * 24)",
                f"deep(p, q) {{ c1 = front / 2 - L; return {R} - 3 - length(max(abs(p - c1) - (front / 2 - {R}), 0), q + 0.5 * ripple(p)) }}",
                f"rise(p, q) {{ s1 = 1 - sat(deep(p, q) / {R}); return 0.80 * {R} * pow(1 - s1 * s1, 0.6) }}",
                "brim(p, q) = deep(p, q)",
                high="rise", edge="brim", ink=not mine),
                x=x0 + w / 2, y=y, w=w + 220, h=2 * R + 180, skip=8, animate={"front": front, "hit": [[0, 0], [r(done), 0, "hold"], [r(done + 0.05), 1], [2.4, 0, "out-quad"]] if mine else [[0, 0], [1, 0]]}),
            # a stop watch that runs with it; the others show from the start how long they will need
            text("{value} s", 1824, y, 106, RED, 880, anchor="right", decimals=1, motionBlur=0, animate={"value": [[0, 0], [r(done), round(end, 1), "linear"]], "scale": [[0, 1], [r(done), 1, "hold"], [r(done + 0.06), 1.16, "out-cubic"], [r(done + 0.3), 1, "out-back"]]}) if mine else
            text(f"{end:.1f} s", 1824, y, 106, INK, 880, anchor="right")]
    scenes[-1]["camera"]["animate"] = {"z": [[0, 180], [0.3, 0, "out-expo"], [r(done), 0, "hold"], [r(done + 0.06), 46, "out-cubic"], [2.4, 20, "out-cubic"], [long, 36, "linear"]]}
    scenes[-1]["post"] = glow(0, 22, 0, 0)
    cue(at, "race", d=done); cue(at + done, "finish")

def weight():
    """Two drops, drawn to scale: the area of each is what the program weighs on the disk."""
    mine, other = n["program_mb"], n["remotion_mb"]
    k = (other / mine) ** 0.5
    R, big = 484 / k, 484
    go, there = 1.5, 2.0                                     # the small one has the page to itself, then the camera draws back
    zoom = [[0, r(300 / R)], [go, r(316 / R), "linear"], [there, 1, "in-out-expo"], [4.8, 0.975, "linear"]]
    move = lambda a, b: [[0, a], [go, a, "hold"], [there, b, "in-out-expo"]]
    blob = lambda name, X, Y, R, wob: [f"wide{name}(a) = {R:.1f} * (1 + {wob} * sin(3 * a + t * 2.2) + {wob * 0.7:.4f} * sin(5 * a - t * 3.1))",
        f"in{name}(p, q) {{ u1 = p / zoom - {X}; v1 = q / zoom - {Y}; return (wide{name}(atan(v1, u1)) - length(u1, v1)) * zoom }}",
        f"up{name}(p, q) {{ s1 = 1 - sat(in{name}(p, q) / ({R:.1f} * zoom)); return 0.9 * {R:.1f} * zoom * pow(1 - s1 * s1, 0.6) }}"]
    at = scene("weight", 12, BONE, [
        # both hang from the place of the small one, so that it stays where it is while the camera draws back
        pixels(*liquid(*blob("B", 1040, 0, big, 0.012), high="upB", edge="inB", ink=True), x=960, y=540, start=go, skip=16, check=False, animate={"zoom": zoom, "x": move(960, 330)}),
        pixels(*liquid(*blob("A", 0, 0, R, 0.02), high="upA", edge="inA"), x=960, y=540, skip=8, check=False, animate={"zoom": zoom, "x": move(960, 330), "y": move(430, 540)}),
        text(f"{mine:.1f} MB", 960, 900, 210, INK, 860, enter={"type": "rise", "by": "char", "stagger": 0.02, "duration": 0.24}, animate={"x": move(960, 330), "y": move(900, 690), "scale": move(1, 0.62)}),
        text("Arteria", 330, 400, 92, RED, 860, start=r(there - 0.14), enter={"type": "fade", "duration": 0.16}),
        text("Remotion and its browser", 1330, 738, 58, WHITE, 640, start=r(there - 0.1), enter={"type": "fade", "duration": 0.16}),
        text(f"{other:.0f} MB", 1330, 620, 152, WHITE, 860, start=r(there - 0.14), enter={"type": "pop", "duration": 0.24}),
        text("plus ffmpeg", 330, 800, 58, "#6d5a55", 640, start=r(there - 0.1), enter={"type": "fade", "duration": 0.16}),
        text("Drawn to scale.", 96, 984, 58, "#6d5a55", 640, anchor="left", start=there, enter={"type": "fade", "duration": 0.16}),
    ], post=glow(0, 22, 0, 0))
    cue(at, "shot", k=7); cue(at + go, "back", d=there - go); cue(at + there, "mass")

def crown():
    """A drop that lands, as the high-speed cameras of the 1930s saw it."""
    rate = int(300 / fast["draw"] / 10) * 10                 # the 300 frames of that same video, drawn and not encoded
    long = 3.2
    at = scene("crown", 8, BLACK, [
        points(1200000, ["#1c0002", "#8c0610", "#f0101c", "#ff7a50", "#fff4ea"],
            "N = 19; tip(a) = pow(0.5 + 0.5 * cos(N * a + 0.9 * sin(a * 3 + 1)), 1.6); tall(a) = up * (150 + 40 * sin(a * 2 + 2) + 150 * tip(a))",
            "ring(a, v) = wide * (1 + 0.26 * v * v + 0.55 * exp(-v * 11) + 0.05 * tip(a) * v)",
            "PX(a, v) = ring(a, v) * cos(a); PZ(a, v) = ring(a, v) * sin(a); PY(a, v) = -tall(a) * v * (1 - 0.12 * v)",
            "wave(R) = 26 * up * sin((R - wide * 1.5) / 34 - t * 5) * exp(-abs(R - wide * 1.7) / 300) * smooth(wide * 1.25, wide * 1.8, R)",
            "part = r4 < 0.40 ? 0 : (r4 < 0.80 ? 1 : 2); a = r1 * tau; e = 0.004",
            # the wall of the crown
            "v = pow(r2, 0.8); wx = PX(a, v); wy = PY(a, v); wz = PZ(a, v); ax = PX(a + e, v) - wx; ay = PY(a + e, v) - wy; az = PZ(a + e, v) - wz; bx = PX(a, v + e) - wx; by = PY(a, v + e) - wy; bz = PZ(a, v + e) - wz",
            "nx = ay * bz - az * by; ny = az * bx - ax * bz; nz = ax * by - ay * bx; m = 1 / max(length(nx, ny, nz), 0.00001); nx *= m; ny *= m; nz *= m",
            # the pool it stands in
            "R = 1400 * pow(r2, 0.72); qx = R * cos(a); qz = R * sin(a); qy = wave(R); sl = (wave(R + 2) - wave(R - 2)) / 4; pm = 1 / length(sl, 1)",
            # a bead on every point, and one that has already left it
            "k = floor(r1 * N * 2); j = k % N; b = (j - 0.05) / N * tau - 0.9 / N * sin(j / N * tau * 3 + 1); off = k >= N; S = (off ? 9 + 12 * hash(k, 3) : 17 + 9 * hash(k, 2)) * sat(up * 1.6); cy = r2 * 2 - 1; cr = sqrt(1 - cy * cy); o = r3 * tau; ox = cr * cos(o); oz = cr * sin(o)",
            "fly = off ? 50 + 190 * up * hash(k, 4) : 4; out = off ? 1 + 0.16 * up * hash(k, 5) : 1; tx = PX(b, 1) * out + S * ox; tz = PZ(b, 1) * out + S * oz; ty = PY(b, 1) - fly + S * cy",
            "x = part == 0 ? qx : (part == 1 ? wx : tx); y = part == 0 ? qy : (part == 1 ? wy : ty); z = part == 0 ? qz : (part == 1 ? wz : tz)",
            "nx = part == 0 ? -sl * pm * cos(a) : (part == 1 ? nx : ox); ny = part == 0 ? -pm : (part == 1 ? ny : cy); nz = part == 0 ? -sl * pm * sin(a) : (part == 1 ? nz : oz)",
            # look down at it a little, then light it
            "c = cos(lean); s = sin(lean); Y = y * c + z * s; z = z * c - y * s; y = Y; Y = ny * c + nz * s; nz = nz * c - ny * s; ny = Y; f = nz < 0 ? -1 : 1; nx *= f; ny *= f; nz *= f",
            "lit = sat(-0.42 * nx - 0.62 * ny + 0.66 * nz); wet = pow(sat(-0.22 * nx - 0.34 * ny + 0.915 * nz), 60); wet2 = pow(sat(0.55 * nx - 0.30 * ny + 0.78 * nz), 50); back = pow(1 - abs(nz), 3)",
            "tone = 0.10 + 0.50 * lit + 0.55 * wet + 0.12 * back; light = (part == 0 ? 0.55 * smooth(1400, 450, R) : 1) * (0.035 + 0.30 * lit * lit + 0.28 * back + 0.9 * wet + 0.5 * wet2); size = part == 0 ? 3 : 2",
            hide=16, gain=1.7, x=960, y=748, animate={"up": [[0, 0.12], [0.5, 0.86, "out-expo"], [long, 1.0, "linear"]], "wide": [[0, 150], [0.5, 300, "out-expo"], [long, 340, "linear"]], "lean": [[0, 0.5], [long, 0.36, "in-out-sine"]], "rotateY": [[0, -30], [long, 12, "out-cubic"]]}),
        text(f"Draws {rate} frames a second.", 960, 160, 128, WHITE, 820, fitWidth=1720, enter={"type": "rise", "by": "word", "stagger": 0.05, "duration": 0.26}),
    ], camera={"animate": {"z": [[0, 420], [0.4, 40, "out-expo"], [long, 90, "linear"]]}}, post=glow(0.4, 24, 1.0, 0.1))
    cue(at, "crown")

# ================================================================ 8  the name

def name():
    weight, width = 900, 110
    size = round(300 * 1640 / boxes("ARTERIA", 300, weight, width)[0])
    wide, art = boxes("ARTERIA", size, weight, width)[0], boxes("ART", size, weight, width)[0]
    left = -wide / 2; mid = left + art / 2; big = r(1500 / art)
    hit, more, up = 0.4, 1.6, 110
    knock, still = [[0, 0]], 2.6
    word = {"type": "text", "text": "ARTERIA", "font": "flex", "weight": weight, "width": width, "size": size}
    zoom = [[0, big], [more, r(big * 1.02), "linear"], [more + 0.6, 1, "in-out-cubic"]]
    WAVE = "wx = 7 * noise(x / 150, y / 150, t * 0.6); wy = 7 * noise(x / 150 + 9, y / 150, t * 0.6)"
    for i in range(8):
        t0 = hit + 0.02 if i == 0 else more + 0.8 * (i - 1)
        knock += [[r(t0), 0, "hold"], [r(t0 + 0.08), 1, "out-cubic"], [r(t0 + 0.6), 0, "in-out-sine"]]
    at = scene("name", 20, BONE, [
        # ART: out from the place where the drop fell. It is a word of its own, so that nothing of the next letter shows
        pixels(*liquid(WAVE,
            "gone(p, q) = front - length(p * 0.9, q * 0.7) + 46 * noise(p / 74, q / 74, 3)",
            f"high(p, q) {{ p1 = (p + wx) / zoom; q1 = (q + {up} + wy) / zoom; top = swell(p1, q1) * pow(sat(gone(p1, q1) / 90), 0.6); return top * (1 + 0.10 * knock) + 2.6 * knock * sin(length(p1, q1) / 17 - t * 26) * sat(top / 26) }}",
            f"edge(p, q) {{ p2 = (p + wx) / zoom; q2 = (q + {up} + wy) / zoom; return min(shape(p2, q2), gone(p2, q2)) * zoom }}",
            high="high", edge="edge"),
            start=r(hit - 0.02), end=more, skip=16, shape={**word, "text": "ART"}, shapeBlur=4,
            animate={"front": [[0, -60], [hit - 0.02, -60, "hold"], [hit + 0.42, 520, "out-quad"], [more, 560, "linear"]], "knock": knock, "zoom": zoom}),
        # ERIA: the blood runs on through the gate after the T
        pixels(*liquid(WAVE, f"MX = {mid:.0f}; EDGE = {left + art + 10:.0f}",
            "gone(p, q) = EDGE + gate - p + 60 * sat(gate / 100) * noise(p / 74, q / 74, 3)",
            f"high(p, q) {{ p1 = (p + wx) / zoom + ox; q1 = (q + {up} + wy) / zoom; top = swell(p1, q1) * pow(sat(gone(p1, q1) / 90), 0.6); return top * (1 + 0.10 * knock) + 2.6 * knock * sin(length(p1 - MX, q1) / 17 - t * 26) * sat(top / 26) }}",
            f"edge(p, q) {{ p2 = (p + wx) / zoom + ox; q2 = (q + {up} + wy) / zoom; return min(shape(p2, q2), gone(p2, q2)) * zoom }}",
            high="high", edge="edge"),
            start=more, end=still, skip=16, shape=word, shapeBlur=4,
            animate={"gate": [[0, 0], [more, 0, "hold"], [more + 0.8, 1500, "in-out-quad"]], "knock": knock, "zoom": zoom, "ox": [[0, r(mid)], [more, r(mid), "hold"], [more + 0.6, 0, "in-out-cubic"]]}),
        # the same once it has filled the word: less to work out
        pixels(*liquid(WAVE, f"MX = {mid:.0f}",
            f"high(p, q) {{ p1 = p + wx; q1 = q + {up} + wy; top = swell(p1, q1); return top * (1 + 0.10 * knock) + 2.6 * knock * sin(length(p1 - MX, q1) / 17 - t * 26) * sat(top / 26) }}",
            f"edge(p, q) = shape(p + wx, q + {up} + wy)",
            high="high", edge="edge"),
            start=still, skip=16, shape=word, shapeBlur=4, animate={"knock": knock}),
        # the drop that falls out of the heart, and what it throws up when it lands
        pixels(*liquid(
            f"top_(p, q) {{ v = q + {up}; h2 = R > 1 ? 0.92 * pow(max(R * R - p * p - v * v, 0), 0.5) : 0; for k in 15 {{ o = k / 15 * tau + 0.5 * hash(k); D = out * (330 + 420 * hash(k, 1)); S = bead * (9 + 26 * hash(k, 2) * hash(k, 2)); h2 = max(h2, 0.9 * pow(max(S * S - pow(p - D * cos(o), 2) - pow(v - D * 0.72 * sin(o), 2), 0), 0.5)) }}; return h2 }}",
            f"rim_(p, q) {{ v = q + {up}; e2 = R - length(p, v); for k in 15 {{ o = k / 15 * tau + 0.5 * hash(k); D = out * (330 + 420 * hash(k, 1)); S = bead * (9 + 26 * hash(k, 2) * hash(k, 2)); e2 = max(e2, S - length(p - D * cos(o), v - D * 0.72 * sin(o))) }}; return e2 }}",
            high="top_", edge="rim_"),
            end=1.2, skip=16, animate={"R": [[0, 2400], [hit - 0.02, 96, "out-quad"], [hit + 0.06, 0, "linear"]], "out": [[0, 0], [hit, 0, "hold"], [hit + 0.8, 1, "out-expo"]], "bead": [[0, 0], [hit, 0, "hold"], [hit + 0.02, 1], [hit + 0.3, 1, "hold"], [hit + 0.85, 0, "in-quad"]]}),
        text("Motion graphics from a JSON file.", 960, 780, 92, INK, 740, start=3.2, enter={"type": "rise", "by": "word", "stagger": 0.05, "duration": 0.4}),
        text("Free and open source.", 960, 894, 64, "#6d5a55", 600, start=4.8, enter={"type": "rise", "by": "word", "stagger": 0.04, "duration": 0.4}),
    ])
    cue(at + hit, "splash"); cue(at + more, "flood"); cue(at + 3.2, "line"); cue(at + 4.8, "line")
    for i in range(1, 7): cue(at + more + 0.8 * i, "pulse", k=i)

for part in (claim, without, code, artery, eye, rose, jelly, tree, butterfly, sea, galaxy, chaos, rush, heart, race, weight, crown, name): part()

# ---------------------------------------------------------------- written so that people can read it

def flat(x, deep=0, wide=118):
    """JSON for people: a line is filled before the next one starts, and each statement of a formula has its own."""
    line = json.dumps(x, ensure_ascii=False)
    if len(line) + deep <= wide or not isinstance(x, (dict, list)): return line
    pad, rows = " " * (deep + 2), []
    alone = isinstance(x, list) and isinstance(x[0], str)
    for part in ([f"{json.dumps(k)}: {flat(v, deep + 2)}" for k, v in x.items()] if isinstance(x, dict) else [flat(v, deep + 2) for v in x]):
        if rows and not alone and "\n" not in part and "\n" not in rows[-1] and len(rows[-1]) + len(part) + 2 <= wide - deep: rows[-1] += ", " + part
        else: rows.append(part)
    a, b = "{}" if isinstance(x, dict) else "[]"
    return a + "\n" + ",\n".join(pad + row for row in rows) + "\n" + " " * deep + b

film = {"//": "One drop. Written by build_film.py", "size": [W, H], "fps": 60, "motionBlur": 0.5, "audio": [{"src": "sound/score.wav"}], "scenes": scenes, "overlay": overlay}
(here / "arteria.json").write_text(flat(film) + "\n")
(here / "sound/cues.json").write_text(json.dumps({"beat": B, "length": r(clock), "cues": sorted(cues, key=lambda c: c["at"])}, indent=0) + "\n")
print(f"{len(scenes)} scenes, {clock:.1f} s, {round(clock * 60)} frames")
