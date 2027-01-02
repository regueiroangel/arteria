---
name: shot-book
description: Reusable Arteria visual compositions and transitions written as native JSON scenes: frosted glass sweeps with backdropBlur, outlined-to-filled type with stroke, tilted glass cards over conic light, product and CLI proof framing, beat-driven formula canvases, particles assembling a mark, colour-grade reveals and closing lockups. Use when planning shots, assembling a promo, or reaching for a ready-made composition and transition pairing.
---

# Shot book

This is a small library of compositions you can paste into a scene file and reshape. Each recipe is one ordinary scene object for `scenes[]`. Give it a unique `id`, replace placeholder media and example copy with real material, and check it with `arteria check scene.json`.

The complete field reference is [SKILL.md](../../SKILL.md). Use this skill with [film-director](../film-director/SKILL.md) for the arc, [motion-feel](../motion-feel/SKILL.md) for timing, [art-direction](../art-direction/SKILL.md) for palette and materials, and [sound-score](../sound-score/SKILL.md) for music and cues.

## How to use a recipe

1. Set the top-level world once: `size`, `fps`, `background`, `colors`, `styles`, `sound` and `post`. Keep one ground, one structural surface or ink, and one signature accent.
2. Paste the scene object into `"scenes": [...]`. Some recipes include a `transition`; a transition on the first scene is refused, so delete it from whichever scene opens the film and let the layer entrances carry the arrival instead.
3. Replace `media/app.png` and other placeholder paths with real files beside the scene, and replace example copy with real copy.
4. Recipes marked **needs music** rely on top-level `sound` being set to a mood other than `"none"`. Without music, `beat`, `bar`, `hit` and `energy` are all 0.
5. Validate with `arteria check scene.json`, then `arteria sheet scene.json -o sheet.png` and open the image. Open full frames with `arteria frame scene.json --at 1.2 -o f.png` wherever something looks questionable.

Delivery baseline used in the recipes: 1920x1080 at 60 fps, titles at least 90 px, labels at least 45 px, 5 % free margin at every edge, reading time around 0.4 seconds plus one second per 17 letters.

## 1. Glass sweep over a title

A large `flex` headline sits behind a frosted pane that sweeps across the frame using `backdropBlur`. The pane is a `rect` with translucent fill, a hairline stroke, a soft shadow and an animated `w`. Put a live conic ring or formula field behind it so the glass has something to refract; over a flat fill the pane reads as plain tint.

```json
{
  "id": "glass-sweep",
  "duration": 3.0,
  "background": {"type": "linear", "angle": 120, "stops": ["#12203a", "#3a1230"]},
  "energy": [[0, 0.6], [1.2, 0.95], [2.8, 0.75]],
  "layers": [
    {"type": "text", "text": "01 / FROSTED GLASS", "font": "mono-bold", "size": 46, "color": "#9fb0c9", "anchor": "left", "x": 140, "y": 150, "enter": {"type": "fade", "duration": 0.25}},
    {"type": "rect", "x": 960, "y": 560, "w": 860, "h": 860, "radius": 430, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "opacity": 0.55, "blend": "screen", "blur": 26, "animate": {"rotate": [[0, -18], [3.0, 42, "linear"]]}},
    {"type": "text", "text": "ARTERIA", "font": "flex", "weight": 900, "width": 112, "size": 300, "letterSpacing": -0.02, "color": "#f4efe6", "x": 960, "y": 540, "enter": {"type": "rise", "by": "char", "stagger": 0.04, "duration": 0.5}, "onBeat": {"scale": 0.02, "glow": 0.18, "minEnergy": 0.55, "power": 1.4}},
    {"type": "rect", "x": 960, "y": 540, "w": 0, "h": 430, "radius": 52, "backdropBlur": 34, "fill": "#ffffff1f", "stroke": "#ffffff55", "strokeWidth": 2, "shadow": {"blur": 70, "x": 0, "y": 30, "color": "#00000080"}, "animate": {"w": [[0.45, 0], [1.45, 1520, "out-expo"]]}, "sound": {"type": "shimmer", "at": 0.45, "volume": 0.55}}
  ]
}
```

Direction notes: sweep in the reading direction, or animate `backdropBlur` from 0 to 34 for a settle-in frost. Keep the pane inside the 5 % margin and use a generous radius, 48 to 56, so it reads as a slab rather than a bar.

## 2. Outline into solid

Outlined type uses `"color": "#ffffff00"` with `stroke` and `strokeWidth`. Flip it around `X`, thicken the variable weight, widen it and fill the colour while the outline recedes. Fill and stroke are two states of the same glyph, so the change reads as one materialisation rather than a cross-fade.

```json
{
  "id": "outline-solid",
  "duration": 2.8,
  "transition": {"type": "wipe-left", "duration": 0.4, "ease": "in-out-cubic"},
  "energy": [[0, 0.7], [1.1, 1.0], [2.6, 0.8]],
  "layers": [
    {"type": "text", "text": "02 / OUTLINE TO SOLID", "font": "mono-bold", "size": 46, "color": "#8b97ad", "anchor": "left", "x": 140, "y": 150},
    {"type": "text", "text": "SIGNAL", "font": "flex", "weight": 260, "width": 68, "size": 300, "letterSpacing": 0.06, "color": "#ffffff00", "stroke": "#f4efe6", "strokeWidth": 6, "x": 960, "y": 540, "animate": {"rotateX": [[0, 58], [0.9, 0, "out-expo"]], "color": [[0, "#ffffff00"], [0.95, "#f4efe6", "out-cubic"]], "strokeWidth": [[0, 6], [1.0, 0, "out-cubic"]], "weight": [[0, 260], [1.0, 900, "out-expo"]], "width": [[0, 68], [1.2, 118, "out-expo"]], "letterSpacing": [[0, 0.06], [1.1, -0.02, "out-cubic"]]}, "onBeat": {"scale": 0.028, "glow": 0.22, "minEnergy": 0.5, "power": 1.5}, "sound": {"type": "shimmer", "at": 0.75, "volume": 0.65}},
    {"type": "rect", "x": 140, "y": 760, "w": 0, "h": 10, "radius": 5, "fill": "#ff5a36", "anchor": "left", "animate": {"w": [[0.4, 0], [1.2, 1640, "out-expo"]]}}
  ]
}
```

Direction notes: use `strokeWidth` 3 to 6 on type of 180 px or larger; keep small text solid. For a draw-in effect, start with `strokeWidth: 0` and transparent colour, draw the outline first, then fill. Starting from the outlined state with `animate` rather than `enter` keeps frame 0 readable.

## 3. Tilted glass cards over conic light

Three frosted panels float in `rotateY` and `rotateX` space over a rotating conic ring. A slow camera push and a small stagger on the card arrivals give depth without any model or texture. The cards can hold real numbers, labels or product details.

```json
{
  "id": "glass-cards",
  "duration": 3.4,
  "background": {"type": "radial", "x": 0.5, "y": 0.45, "r": 0.8, "stops": [[0, "#16213a"], [1, "#07090d"]]},
  "energy": [[0, 0.65], [1.2, 0.95], [3.2, 0.8]],
  "camera": {"perspective": 1100, "animate": {"z": [[0, 0], [3.4, 120, "in-out-cubic"]]}},
  "layers": [
    {"type": "rect", "x": 960, "y": 540, "w": 920, "h": 920, "radius": 460, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "opacity": 0.9, "animate": {"rotate": [[0, 0], [3.4, 120, "linear"]]}},
    {"type": "rect", "x": 960, "y": 540, "w": 660, "h": 660, "radius": 330, "fill": {"type": "radial", "x": 0.5, "y": 0.45, "r": 0.75, "stops": [[0, "#1b2942"], [1, "#07090d"]]}},
    {"type": "rect", "x": 960, "y": 540, "w": 600, "h": 600, "radius": 300, "fill": {"type": "conic", "angle": 30, "stops": ["#2ee6c8", "#2b4bff", "#ff5a36", "#2ee6c8"]}, "blur": 80, "opacity": 0.42, "blend": "screen", "animate": {"rotate": [[0, 30], [3.4, -70, "linear"]]}},
    {
      "type": "group",
      "pivot": [960, 540],
      "rotateY": 14,
      "rotateX": -5,
      "animate": {"rotateY": [[0.2, 22], [1.5, 12, "out-expo"], [3.4, 8, "in-out-cubic"]]},
      "layers": [
        {"type": "rect", "x": 530, "y": 540, "w": 360, "h": 520, "radius": 34, "backdropBlur": 26, "fill": "#ffffff14", "stroke": "#ffffff40", "strokeWidth": 2, "shadow": {"blur": 56, "x": 0, "y": 26, "color": "#0000008c"}, "animate": {"y": [[0, 640], [0.75, 540, "out-expo"]], "opacity": [[0, 0], [0.35, 1]]}},
        {"type": "rect", "x": 960, "y": 540, "w": 360, "h": 520, "radius": 34, "backdropBlur": 26, "fill": "#ffffff1c", "stroke": "#ffffff55", "strokeWidth": 2, "shadow": {"blur": 56, "x": 0, "y": 26, "color": "#0000008c"}, "animate": {"y": [[0.06, 640], [0.81, 540, "out-expo"]], "opacity": [[0.06, 0], [0.41, 1]]}},
        {"type": "rect", "x": 1390, "y": 540, "w": 360, "h": 520, "radius": 34, "backdropBlur": 26, "fill": "#ffffff14", "stroke": "#ffffff40", "strokeWidth": 2, "shadow": {"blur": 56, "x": 0, "y": 26, "color": "#0000008c"}, "animate": {"y": [[0.12, 640], [0.87, 540, "out-expo"]], "opacity": [[0.12, 0], [0.47, 1]]}},
        {"type": "text", "text": "01", "font": "flex", "weight": 900, "size": 92, "color": "#f4efe6", "x": 530, "y": 540, "animate": {"opacity": [[0.35, 0], [0.75, 1]]}},
        {"type": "text", "text": "02", "font": "flex", "weight": 900, "size": 92, "color": "#f4efe6", "x": 960, "y": 540, "animate": {"opacity": [[0.41, 0], [0.81, 1]]}},
        {"type": "text", "text": "03", "font": "flex", "weight": 900, "size": 92, "color": "#f4efe6", "x": 1390, "y": 540, "animate": {"opacity": [[0.47, 0], [0.87, 1]]}}
      ]
    }
  ]
}
```

Direction notes: swap the numbers for real features, metrics or screenshots. Keep `rotateY` between 8 and 18 degrees so text stays sharp, and use `camera.perspective` between 900 and 1400. For two cards, remove the third card and its label and recentre the group.

## 4. Product push-in and terminal proof

Proof should be the largest, sharpest object on screen. There are two reliable framings.

### 4A. Real screenshot or clip with a camera push

```json
{
  "id": "product-push",
  "duration": 2.8,
  "background": {"type": "linear", "angle": 100, "stops": ["#101725", "#07090d"]},
  "energy": [[0, 0.7], [1.2, 0.95], [2.6, 0.85]],
  "motionBlur": 0.35,
  "camera": {"perspective": 1000, "animate": {"z": [[0, 0], [2.8, 190, "in-out-cubic"]], "rotateY": [[0, -5], [2.8, 3, "in-out-cubic"]]}},
  "layers": [
    {"type": "image", "src": "media/app.png", "x": 960, "y": 430, "w": 1240, "h": 640, "radius": 28, "fit": "cover", "focus": [0.5, 0.4], "shadow": {"blur": 74, "x": 0, "y": 34, "color": "#000000b0"}, "animate": {"y": [[0, 510], [0.7, 430, "out-expo"]], "scale": [[0, 0.94], [0.7, 1, "out-expo"]]}},
    {"type": "text", "text": ["One command. ", {"text": "Whole machine back.", "color": "#ff5a36"}], "font": "flex", "weight": 800, "size": 96, "fitWidth": 1640, "color": "#f4efe6", "x": 960, "y": 920, "enter": {"type": "rise", "by": "word", "stagger": 0.06, "duration": 0.5}, "sound": {"type": "impact", "at": 0.2, "volume": 0.7}}
  ]
}
```

For a clip, swap the image for `{"type": "video", "src": "media/demo.mp4", "x": 960, "y": 430, "w": 1240, "h": 640, "radius": 28, "fit": "cover", "from": 0, "speed": 1}`. The video layer ignores its own audio; add the file under top-level `audio` if the sound matters.

### 4B. Terminal proof pill

```json
{
  "id": "terminal-proof",
  "duration": 2.6,
  "transition": {"type": "push-left", "duration": 0.45, "ease": "in-out-cubic"},
  "energy": [[0, 0.75], [0.8, 1.0], [2.4, 0.8]],
  "layers": [
    {"type": "text", "text": "04 / BUILT FOR AGENTS", "font": "mono-bold", "size": 46, "color": "#8b97ad", "anchor": "left", "x": 140, "y": 150},
    {"type": "rect", "x": 960, "y": 540, "w": 1360, "h": 240, "radius": 34, "fill": "#0e121a", "stroke": "#ffffff24", "strokeWidth": 2, "shadow": {"blur": 70, "x": 0, "y": 30, "color": "#000000a0"}, "animate": {"scale": [[0, 0.94], [0.55, 1, "out-expo"]], "opacity": [[0, 0], [0.3, 1]]}},
    {"type": "rect", "x": 336, "y": 450, "w": 16, "h": 16, "radius": 8, "fill": "#ff5a36"},
    {"type": "rect", "x": 364, "y": 450, "w": 16, "h": 16, "radius": 8, "fill": "#ffd166"},
    {"type": "rect", "x": 392, "y": 450, "w": 16, "h": 16, "radius": 8, "fill": "#2ee6c8"},
    {"type": "text", "text": "$ arteria render film.json -o film.mp4", "font": "mono", "size": 48, "color": "#f4efe6", "anchor": "left", "x": 368, "y": 572, "cursor": true, "enter": {"type": "type", "duration": 1.1}, "sound": {"type": "typing", "at": 0.1, "duration": 1.1, "volume": 0.6}}
  ]
}
```

Direction notes: use `fit: "cover"` with `focus` rather than stretch. Keep captions clear of the product frame. For a code reveal from a real file, use `"file": "scene.json"`, `"lines": [12, 20]` and `"highlight": "json"` on a text layer.

## 5. Formula pulse canvas

A full-frame `pixels` shader on `every: 4` paints slow radial waves that pulse with `hit` and swell with `energy`, while a `points` ring orbits on `beat`. A headline above takes a gated beat pulse. This is a useful living background behind glass because its motion follows the score rather than a fixed loop.

**Needs music:** add a top-level `sound` object, for example `"sound": {"music": "club", "tempo": 120, "key": "d minor", "motif": [0, 3, 7, 5]}`.

```json
{
  "id": "pulse-canvas",
  "duration": 3.0,
  "background": "#07090d",
  "energy": [[0, 0.6], [1.2, 1.0], [2.8, 0.85]],
  "layers": [
    {
      "type": "pixels",
      "every": 4,
      "formula": [
        "d = length(x, y * 1.25) / 720",
        "wv = 0.5 + 0.5 * sin(d * 14 - t * 2.2 + beat * 1.7)",
        "p = pow(wv, 3) * (0.22 + 0.55 * energy) + 0.55 * pulse(d - 0.38 - 0.18 * hit, 0.09)",
        "r = 0.03 + 0.92 * p * (0.35 + 0.65 * hit)",
        "g = 0.04 + 0.36 * p * (0.35 + 0.65 * hit)",
        "b = 0.08 + 0.22 * p * (0.35 + 0.65 * hit)",
        "a = sat(p * 1.25)"
      ]
    },
    {
      "type": "points",
      "count": 90000,
      "colors": ["#ff5a36", "#ffd166", "#f4efe6"],
      "formula": [
        "a = u * tau * 3 + beat * 0.35",
        "rr = 250 + 80 * hit + 50 * energy",
        "x = rr * cos(a)",
        "y = rr * sin(a) * 0.52",
        "light = 0.22 + 0.78 * hit * (0.4 + 0.6 * energy)",
        "size = 2 + 4 * hit"
      ]
    },
    {"type": "text", "text": "FEEL THE BEAT", "font": "flex", "weight": 900, "size": 150, "fitWidth": 1520, "letterSpacing": -0.02, "color": "#f4efe6", "x": 960, "y": 540, "shadow": {"blur": 46, "x": 0, "y": 18, "color": "#000000b0"}, "enter": {"type": "rise", "by": "word", "stagger": 0.07, "duration": 0.55}, "onBeat": {"scale": 0.035, "glow": 0.25, "minEnergy": 0.55, "power": 1.4}}
  ]
}
```

Direction notes: put time and beat terms late in the formula so Arteria can hoist constant work. Use `every` 2 to 4 for soft backgrounds and `skip: 16` when most of the frame is empty. Around 60k to 120k points and 90k or more pixels at `every: 4` stay fast on CPU.

## 6. Particles assemble a mark

Scattered `particles` gather along an SVG path into a brand mark as `progress` moves from 0 to 1. A bar draws in over the mark and pulses on each beat. The move from chaos to a fixed mark gives a scene a clear landing point.

**Needs music** for the bar's `onBeat` pulse to fire.

```json
{
  "id": "mark-assembly",
  "duration": 3.2,
  "background": {"type": "radial", "x": 0.5, "y": 0.5, "r": 0.8, "stops": [[0, "#141a24"], [1, "#07090d"]]},
  "energy": [[0, 0.55], [1.3, 0.95], [3.0, 0.75]],
  "layers": [
    {"type": "rect", "x": 960, "y": 520, "w": 720, "h": 720, "radius": 360, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "opacity": 0.22, "blend": "screen", "blur": 40, "animate": {"rotate": [[0, 0], [3.2, 90, "linear"]]}},
    {"type": "particles", "count": 720, "size": [3, 9], "colors": ["#ff5a36", "#ffd166", "#f4efe6"], "shape": "dot", "form": {"path": "M-230 200 L0 -250 L230 200 L0 120 Z"}, "swirl": 0.4, "animate": {"progress": [[0.2, 0], [1.5, 1, "out-expo"]]}, "sound": {"type": "whoosh", "at": 0.15, "duration": 1.3, "volume": 0.6}},
    {"type": "rect", "x": 960, "y": 610, "w": 0, "h": 14, "radius": 7, "fill": "#ff5a36", "animate": {"w": [[0.9, 0], [1.6, 420, "out-expo"]]}, "onBeat": {"scale": 0.08, "glow": 0.3, "minEnergy": 0.6, "power": 1.5}},
    {"type": "text", "text": "SYNTH", "font": "flex", "weight": 900, "size": 120, "letterSpacing": 0.08, "color": "#f4efe6", "x": 960, "y": 830, "start": 0.9, "enter": {"type": "fade", "duration": 0.4}, "onBeat": {"scale": 0.02, "minEnergy": 0.6}}
  ]
}
```

Direction notes: keep `form.path` centred near `0 0`; the path is drawn about 10 px thick. For a logo silhouette use `"form": {"src": "media/logo.png"}`, or add `"grid": 14` inside `form` for an on-grid fill. Hold the assembled mark for about 1.5 seconds before cutting.

## 7. Colour grade bloom

The scene opens muted and cool, then `post.animate` raises saturation, exposure and temperature while a rotating conic ring blooms behind type. Because grading runs on the whole drawn frame before the transition, the ring, type shadow and background warm together as one image.

```json
{
  "id": "grade-bloom",
  "duration": 3.2,
  "background": {"type": "linear", "angle": 135, "stops": ["#111827", "#2a1220"]},
  "energy": [[0, 0.45], [1.4, 0.95], [3.0, 0.75]],
  "post": {
    "bloom": 0.32,
    "bloomRadius": 42,
    "bloomFrom": 0.6,
    "vignette": 0.24,
    "grain": 4,
    "grade": {"exposure": 0, "contrast": 1.08, "saturation": 1.05, "temperature": 0},
    "animate": {
      "exposure": [[0, -0.4], [1.3, 0.08, "out-cubic"]],
      "saturation": [[0, 0.0], [1.5, 1.14, "out-cubic"]],
      "temperature": [[0, -0.32], [1.6, 0.1, "in-out-sine"]]
    }
  },
  "layers": [
    {"type": "rect", "x": 960, "y": 540, "w": 780, "h": 780, "radius": 390, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "shadow": {"blur": 80, "x": 0, "y": 0, "color": "#ff5a3660"}, "animate": {"rotate": [[0, -30], [3.2, 70, "linear"]]}},
    {"type": "rect", "x": 960, "y": 540, "w": 620, "h": 620, "radius": 310, "fill": "#0b0d12"},
    {"type": "text", "text": "BLOOM", "font": "flex", "weight": 900, "width": 112, "size": 200, "fitWidth": 520, "letterSpacing": -0.02, "color": "#f4efe6", "x": 960, "y": 540, "enter": {"type": "rise", "by": "char", "stagger": 0.04, "duration": 0.5}, "onBeat": {"scale": 0.02, "minEnergy": 0.6}}
  ]
}
```

Direction notes: grade keys (`exposure`, `contrast`, `saturation`, `temperature`, `tint`, `gamma`) go directly under `post.animate`, never inside `grade`. Keep `grain` at 3 to 5 for a compact file, and avoid lifting exposure above +0.2 unless the shot is meant to blow out.

## 8. Closing lockup

A symmetric end card with a simple mark, a heavy wordmark, one lightweight promise line, a single action pill and a real URL. The energy curve falls towards the last second while a chime and a soft impact settle the ending. After all the movement, the viewer wants stillness and one clear next step.

**Needs music** if you want the beat pulse and sonic release.

```json
{
  "id": "closing-lockup",
  "duration": 4.0,
  "background": {"type": "radial", "x": 0.5, "y": 0.42, "r": 0.78, "stops": [[0, "#141c2c"], [1, "#07090d"]]},
  "energy": [[0, 0.85], [1.4, 0.7], [3.8, 0.45]],
  "layers": [
    {"type": "rect", "x": 960, "y": 250, "w": 136, "h": 136, "radius": 38, "fill": "#ffffff00", "stroke": "#ff5a36", "strokeWidth": 10, "animate": {"scale": [[0, 0.86], [0.55, 1, "out-expo"]], "opacity": [[0, 0], [0.3, 1]]}},
    {"type": "rect", "x": 960, "y": 250, "w": 46, "h": 46, "radius": 23, "fill": "#ff5a36", "animate": {"scale": [[0.15, 0], [0.7, 1, "out-back"]]}, "onBeat": {"scale": 0.06, "minEnergy": 0.6}},
    {"type": "text", "text": "TIDEPOOL", "font": "flex", "weight": 900, "width": 116, "size": 200, "letterSpacing": -0.02, "color": "#f4efe6", "x": 960, "y": 470, "enter": {"type": "rise", "by": "char", "stagger": 0.045, "duration": 0.55}, "sound": {"type": "impact", "at": 0.12, "volume": 0.8}},
    {"type": "text", "text": "Backups that explain themselves", "font": "flex", "weight": 300, "size": 58, "color": "#9fb0c9", "x": 960, "y": 620, "start": 0.25, "enter": {"type": "fade", "duration": 0.4}},
    {"type": "rect", "x": 960, "y": 770, "w": 640, "h": 112, "radius": 56, "fill": "#f4efe6", "shadow": {"blur": 46, "x": 0, "y": 20, "color": "#00000090"}, "animate": {"y": [[0.55, 840], [1.1, 770, "out-expo"]], "opacity": [[0.55, 0], [0.85, 1]]}},
    {"type": "text", "text": "Start building", "font": "sans-bold", "size": 52, "color": "#0b0d12", "x": 960, "y": 770, "animate": {"y": [[0.55, 840], [1.1, 770, "out-expo"]], "opacity": [[0.55, 0], [0.85, 1]]}},
    {"type": "text", "text": "tidepool.dev", "font": "mono", "size": 46, "color": "#9fb0c9", "x": 960, "y": 930, "start": 0.75, "enter": {"type": "fade", "duration": 0.35}, "sound": {"type": "chime", "at": 0.35, "volume": 0.55}}
  ]
}
```

Direction notes: replace the mark with the real logo, the wordmark and promise with real copy, the action with the real next step and the URL with a live destination. Keep everything on the vertical centre line; the pill is the only accent surface. Hold the final card for about 1.5 seconds.

## Pairing shots with transitions

Match the transition's direction to the motion vector of the subject, and use one transition idea per cut. Arteria's transition types: `cut`, `fade`, `zoom`, `push-left/right/up/down`, `slide-left/right/up/down`, `wipe-left/right/up`, `iris`, `slant-left/right`, `blinds-left/right`, `cells`.

| From | Into | Try | Reason |
|---|---|---|---|
| Glass sweep title | Outline into solid | `cut` on the beat, or `zoom` 0.35 s | Type-to-type wants rhythm; a hard beat cut is decisive, a short zoom softens a continuation of the same idea. |
| Glass sweep title | Tilted glass cards | `push-left` or `wipe-left` 0.45 s | Continues the left-to-right sweep of the glass reveal into the next panel layout. |
| Tilted glass cards | Product push-in / terminal proof | `iris` 0.45 s or `zoom` 0.4 s | Focus-in: iris opens onto the product, zoom brings proof forward. |
| Product proof | Formula pulse canvas | `cells` 0.4 s or `push-up` 0.5 s | `cells` gives a technical hit on a drop; `push-up` lifts the product into the full-frame canvas. |
| Formula pulse canvas | Particles assemble a mark | `iris` 0.45 s or `push-up` 0.5 s | Both converge towards the centre; iris closes around the assembling mark. |
| Particles assemble a mark | Colour grade bloom | `fade` 0.5 s or `iris` 0.45 s | A soft dissolve lets the colour change carry the transition. |
| Colour grade bloom | Closing lockup | `fade` 0.6 s or `push-up` 0.55 s | The energy releases; a gentle vertical arrival lifts the lockup into place. |
| Fast social cutdown | Next beat | `cut`, `cells` or `push-left` 0.35 s | Short attention windows reward downbeat cuts, glitch hits and lateral pushes. |
| Editorial or lighter reel | Next beat | `slide-*`, `blinds-*`, `slant-*` 0.45 s | Graphic covers feel printed and deliberate; keep the slant or blind direction consistent if repeated. |
| Any shot | Closing lockup | `fade`, `push-up` or `iris` | Avoid `cells` or wild pushes into the end card; the ending should feel settled. |

Rules of thumb:

- **Direction is real movement.** `push-up` comes from below; `wipe-left` uncovers from the right edge towards the left. Write the vector in your shot table first.
- **One transition idea per cut.** Do not stack `cells`, `tear`, `smear` and glitch on the same moment unless it is one deliberate impact.
- **Fit the beat.** At 120 BPM one beat is 0.5 s and one bar is 2.0 s. Keep transition duration between 0.35 and 0.6 s so it completes inside the first beat.
- **Carry the subject.** If one object crosses a cut, carry its position and velocity across with a `push` or `slide`, or keep both beats inside one scene.
- **Know the default sound.** Every transition except `cut` and `fade` brings an automatic whoosh; `cells` brings a glitch. Override it with a scene `sound` cue only when you need a specific effect.

```json
{"type": "push-left", "duration": 0.45, "ease": "in-out-cubic"}
```

## Shot checklist

- [ ] Each shot has one job and one hero object, not a pile of effects.
- [ ] Frame 0 already shows something, and something moves within the first half second.
- [ ] Glass sits over live content (gradient, conic ring, pixels), never a flat fill.
- [ ] Outlined type is large (120 px or more) with `strokeWidth` 3 to 6; small labels stay solid.
- [ ] Every media `src` is a real file, every number is measured, every link is live.
- [ ] `onBeat` pulses are gated with `minEnergy`, and music-driven formulas only rely on beat values when top-level `sound` is present.
- [ ] Scene `energy` curves rise and release; the closing lockup holds about 1.5 seconds.
- [ ] `arteria check scene.json` reports 0 errors and 0 warnings; `"check": false` is used only on deliberately clipped or covered layers.
- [ ] `arteria sheet scene.json -o sheet.png` and full-size frames at mid-move moments have been opened and reviewed.
- [ ] A fresh reviewer has seen the shots without explanation and found nothing that blocks publishing.
