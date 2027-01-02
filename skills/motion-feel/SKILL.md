---
name: motion-feel
description: Timing, weight and depth craft for Arteria scenes: choose easing curves and reserve linear for steady drifts, set rhythmic stagger offsets, separate foreground and background in five passes, tune shutter motion blur, and keep camera movement continuous across cuts. Use when motion feels robotic, stiff, flat or generic, or when tuning entrances, transitions and camera moves.
---

# Motion feel

Two scenes can use the same colours and layout and feel completely different depending on how they move. This skill is the timing and depth desk for Arteria: which curve to use, how far apart arrivals should sit, how to build layers with real depth, how much shutter blur reads as film, and how to keep a camera move coherent across cuts.

The complete schema is in [SKILL.md](../../SKILL.md). Pair this with [art-direction](../art-direction/SKILL.md) for colour and type, [shot-book](../shot-book/SKILL.md) for ready compositions, and [sound-score](../sound-score/SKILL.md) for beat timing.

## The working rules

| Rule | What it fixes | How it is expressed in Arteria |
|---|---|---|
| **Use eased arrivals, not linear fades.** `out-expo` or `out-cubic` for the quick, decisive entrance; `spring` or `out-back` for small overshoot. Reserve `linear` for steady camera drifts, slow rotations, loops and constant travel. | Robotic slides and flat cross-fades | `animate`, `enter.ease`, `letters.animate` |
| **Stagger sibling arrivals by 3 to 6 frames.** That is 0.05 to 0.10 s at 60 fps. Per-letter or per-character staggers run 0.03 to 0.06 s; word groups run 0.06 to 0.10 s. Do not land three hero siblings on the same frame unless the hard lockup is the point. | Same-frame pileups and cheap slide-show reveals | `start`, `enter.stagger`, `letters.stagger`, keyframe offsets |
| **Keep something alive in every hold.** Give a held hero a slow drift, a breathing loop or a gated beat pulse. Inside a two-second shot, aim for a visual change every 0.4 to 0.8 s. | Static slides and lifeless holds | `animate` with `loop`, `wiggle`, `onBeat`, scene `energy` |
| **Build depth in passes.** Atmosphere, mid-depth, the sharp subject, type, and one finishing pass. | Flat scenes with one lonely object | See "Build depth in five passes" below |
| **Use shutter motion blur around 0.35 to 0.55.** Turn it off with `"motionBlur": 0` on counters, small travelling text and fast ticking labels. | Sterile CG sharpness, or unreadable moving digits | Top-level, scene or layer `motionBlur` |
| **Keep the camera continuous.** One smooth move per scene, matching the direction of any transition. Perspective around 900 to 1400. | Dizzying, competing zooms | Scene `camera` with `z`, `rotateX`, `rotateY`, `perspective` |
| **Keep one light direction.** Shadow `x` and `y` stay consistent across layers; glows share one source and stay rare. | Muddy sticker-collage depth | `shadow` with `x`, `y`, `blur`, `grow`, `color` |
| **Let motion follow the score.** Cuts land on beats, `onBeat` is gated with `minEnergy`, formulas use `beat`, `bar`, `hit` and `energy`, and key arrivals get one clear cue. | Effects dancing to their own random clock | Top-level `sound`, scene `energy`, layer `sound`, `onBeat`, formulas |
| **Make frame 0 and the first half second count.** Frame 0 already shows something, and something large moves before 0.5 s. Remember that `enter` is invisible at its `start`; use `animate` when frame 0 is the thumbnail. | Empty thumbnails and slow openings | `animate` from frame 0 instead of `enter` |
| **One idea per beat, one family plus mono, one accent meaning.** Remove any effect that does not serve the current beat. | Effect soup and generic gloss | `styles`, `colors`, storyboard discipline |

## Choosing a curve

| Motion | Curve | Notes |
|---|---|---|
| Element arriving on screen | `out-expo` (decisive hero) or `out-cubic` (softer, frequent) | 0.3 to 0.6 s; start the next thing before it stops |
| Element leaving | `in-cubic` or `in-out-cubic` | 0.25 to 0.45 s; end it early so no thin strip lingers |
| Element travelling across the frame | `in-out-expo` or `in-out-cubic` | Smooth acceleration and a clean landing |
| Playful overshoot or icon pop | `out-back`, `spring`, `spring-soft`, `spring-loose` | Keep the overshoot small; never on body copy |
| Letter or word cascade | `out-expo` or `out-cubic` per piece | Stagger 0.03 to 0.06 s for letters, 0.06 to 0.10 s for words |
| Camera push, slow drift, halo rotation | `linear` or `in-out-cubic` | The proper home for `linear` |
| Continuous breathing loop | `linear` with `"loop": "pingpong"` | Seamless when first and last values match |
| Glitch or shatter impact | `in-cubic` or `out-expo` in a short burst | One beat only, followed by calm |
| Number counters | `out-cubic` with `"motionBlur": 0` | Anchor counters left so digits do not shake when a place is added |

## Stagger in practice

Stagger is what makes three layers read as one gesture. Offset arrivals by a few frames and order them in the direction the eye should travel.

```json
{
  "type": "group",
  "pivot": [960, 540],
  "layers": [
    {"type": "rect", "x": 140, "y": 300, "w": 0, "h": 8, "radius": 4, "fill": "#ff5a36", "anchor": "left", "animate": {"w": [[0, 0], [0.5, 96, "out-expo"]]}},
    {"type": "text", "text": "LAUNCH", "font": "flex", "weight": 900, "size": 220, "color": "#f4efe6", "x": 960, "y": 520, "start": 0.05, "enter": {"type": "rise", "by": "char", "stagger": 0.04, "duration": 0.55}},
    {"type": "text", "text": "One JSON. One film.", "font": "flex", "weight": 300, "size": 64, "color": "#9fb0c9", "x": 960, "y": 660, "start": 0.12, "enter": {"type": "up", "by": "word", "stagger": 0.06, "duration": 0.45}}
  ]
}
```

Too much stagger turns a gesture into a queue. If the third item lands more than about 0.25 s after the first, viewers read separate events rather than one.

## Build depth in five passes

Look at any polished shot as an ordered set of passes. A shot missing several of them tends to look flat; a shot that has all five reads as a designed image.

1. **Atmosphere.** A live `pixels` shader at `every: 2` to `4` or a tonal `linear`, `radial` or `conic` gradient with slow motion. Keep it alive so frosted glass has something to refract.
2. **Mid-depth.** Soft `points`, drifting `particles`, a rotating conic ring with `blend: "screen"` and `blur`, or low-contrast shapes. Keep contrast low behind the subject so it can carry parallax from the camera.
3. **Sharp subject.** A frosted `backdropBlur` panel with translucent fill (`#ffffff1f`), hairline stroke and soft shadow, or real `image` and `video` media framed with `radius` and `shadow`, optionally tilted with `rotateX` and `rotateY`. This is the largest, sharpest object.
4. **Hero type.** One `flex` headline with real hierarchy: weight contrast (300 against 900), optional outlined counterpoint, per-letter motion if useful, 5 % margins, titles at least 90 px and labels at least 45 px at 1080p.
5. **Finish.** A top-level or scene `post`: `grade` around contrast 1.05 to 1.08 and saturation 1.03 to 1.08, gentle `vignette` 0.18 to 0.28, `grain` 3 to 5, restrained `bloom`. Optionally animate grade keys under `post.animate`.

```json
{
  "id": "depth",
  "duration": 3.0,
  "background": "#07090d",
  "motionBlur": 0.45,
  "energy": [[0, 0.6], [1.2, 1.0], [2.8, 0.8]],
  "post": {
    "bloom": 0.28,
    "vignette": 0.24,
    "grain": 4,
    "grade": {"contrast": 1.07, "saturation": 1.06, "temperature": -0.03}
  },
  "layers": [
    {
      "type": "pixels",
      "every": 3,
      "formula": [
        "d = length(x, y * 1.2) / 760",
        "wv = 0.5 + 0.5 * sin(d * 10 - t * 1.6 + beat * 1.2)",
        "p = pow(wv, 4) * (0.18 + 0.55 * energy) + 0.35 * pulse(d - 0.4 - 0.2 * hit, 0.1)",
        "r = 0.02 + 0.26 * p",
        "g = 0.03 + 0.12 * p",
        "b = 0.05 + 0.26 * p",
        "a = sat(p * 1.2)"
      ]
    },
    {"type": "rect", "x": 960, "y": 540, "w": 920, "h": 920, "radius": 460, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "opacity": 0.26, "blend": "screen", "blur": 30, "animate": {"rotate": [[0, -20], [3.0, 40, "linear"]]}},
    {
      "type": "group",
      "pivot": [960, 540],
      "rotateY": 10,
      "layers": [
        {"type": "rect", "x": 960, "y": 560, "w": 620, "h": 440, "radius": 40, "backdropBlur": 30, "fill": "#ffffff1f", "stroke": "#ffffff55", "strokeWidth": 2, "shadow": {"blur": 70, "x": 0, "y": 30, "color": "#00000090"}}
      ]
    },
    {"type": "text", "text": "MOTION", "font": "flex", "weight": 900, "size": 240, "letterSpacing": -0.02, "color": "#ffffff00", "stroke": "#f4efe6", "strokeWidth": 4, "x": 960, "y": 500, "enter": {"type": "rise", "by": "char", "stagger": 0.04, "duration": 0.55}, "onBeat": {"scale": 0.025, "glow": 0.2, "minEnergy": 0.55, "power": 1.4}},
    {"type": "text", "text": "with intent", "font": "flex", "weight": 300, "size": 88, "color": "#ff5a36", "x": 960, "y": 670, "start": 0.16, "enter": {"type": "up", "by": "word", "stagger": 0.06, "duration": 0.45}}
  ]
}
```

**Needs music** for the shader's `beat`, `hit` and `energy` values and for `onBeat`. Add a top-level `"sound"` object such as `"sound": {"music": "club", "tempo": 120, "key": "d minor", "motif": [0, 3, 7, 5]}`. Without music those values are 0; the scene still draws, just without beat life.

## Shutter blur

Start with `"motionBlur": 0.45` at the top of the file. The useful film range is 0.35 to 0.55; 0.5 reads like a 180-degree shutter. Raise it to 0.55 only for fast hero sweeps, and lower it to 0.35 for dense type scenes.

Per-layer exceptions matter more than the global value. Set `"motionBlur": 0` on counters, small travelling labels, tracking boxes and any fast text whose digits must stay crisp. Do not set 0 globally just to fix one counter.

## Camera discipline

One smooth move per scene: a slow push-in (`camera.z` rising 120 to 200 px over two to four seconds) or a gentle orbital drift (`rotateY` changing by roughly 4 to 10 degrees). Use `in-out-cubic` or `linear` for the drift and never ping-pong the camera on beats.

`perspective` between 900 and 1400 reads photographic; below 700 turns wild and fish-eyed, above 1600 flattens 3D cards into stickers. Depth of field through `focus` and `aperture` is seasoning: blur a background plane, never the hero product or the type.

If a subject travels across a cut, match the transition direction to its motion and keep speed and scale consistent on both sides. If the camera direction must change, use a deliberate cut on the beat rather than a whip transition.

```json
{
  "id": "camera-push",
  "duration": 2.8,
  "background": "#07090d",
  "motionBlur": 0.45,
  "camera": {
    "perspective": 1000,
    "animate": {
      "z": [[0, 0], [2.8, 180, "in-out-cubic"]],
      "rotateY": [[0, -4], [2.8, 2, "in-out-cubic"]]
    }
  },
  "layers": [
    {
      "type": "image",
      "src": "media/product.png",
      "x": 960,
      "y": 470,
      "w": 1180,
      "h": 620,
      "radius": 28,
      "fit": "cover",
      "shadow": {"blur": 70, "x": 0, "y": 32, "color": "#000000a8"},
      "animate": {"y": [[0, 530], [0.7, 470, "out-expo"]], "scale": [[0, 0.94], [0.7, 1, "out-expo"]]}
    },
    {
      "type": "text",
      "text": "Prove it, don't say it.",
      "font": "flex",
      "weight": 800,
      "size": 88,
      "fitWidth": 1560,
      "color": "#f4efe6",
      "x": 960,
      "y": 910,
      "start": 0.16,
      "enter": {"type": "rise", "by": "word", "stagger": 0.06, "duration": 0.5}
    }
  ]
}
```

## Reusable motion patterns

### Floating glass card

A slow pingpong drift plus a small beat breath, gated so it stays calm in quiet sections.

```json
{
  "type": "rect",
  "x": 960,
  "y": 540,
  "w": 900,
  "h": 420,
  "radius": 48,
  "backdropBlur": 32,
  "fill": "#ffffff1f",
  "stroke": "#ffffff55",
  "strokeWidth": 2,
  "shadow": {"blur": 70, "x": 0, "y": 30, "color": "#00000090"},
  "animate": {
    "rotate": {"keys": [[0, -1.5], [2.4, 1.5]], "loop": "pingpong"},
    "y": {"keys": [[0, 540], [2.4, 528]], "loop": "pingpong"}
  },
  "onBeat": {"scale": 0.015, "glow": 0.08, "minEnergy": 0.5, "power": 1.4}
}
```

### Atmosphere layer pair

A cheap `every: 4` formula shader and a slowly rotating conic ring. The ring uses `linear` correctly, for continuous rotation only.

```json
[
  {
    "type": "pixels",
    "every": 4,
    "formula": [
      "d = length(x, y * 1.3) / 780",
      "wv = 0.5 + 0.5 * sin(d * 11 - t * 1.8 + beat * 1.1)",
      "p = pow(wv, 4) * (0.16 + 0.5 * energy) + 0.4 * pulse(d - 0.42 - 0.2 * hit, 0.1)",
      "r = 0.02 + 0.24 * p",
      "g = 0.03 + 0.1 * p",
      "b = 0.06 + 0.28 * p",
      "a = sat(p * 1.25)"
    ]
  },
  {
    "type": "rect",
    "x": 960,
    "y": 540,
    "w": 960,
    "h": 960,
    "radius": 480,
    "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]},
    "opacity": 0.24,
    "blend": "screen",
    "blur": 32,
    "animate": {"rotate": [[0, -24], [4.0, 60, "linear"]]}
  }
]
```

### Variable type settle

Start light, narrow and outlined; land heavy, wide and solid. One idea, eased on every axis.

```json
{
  "type": "text",
  "text": "BUILD",
  "font": "flex",
  "weight": 250,
  "width": 66,
  "size": 280,
  "letterSpacing": 0.05,
  "color": "#ffffff00",
  "stroke": "#f4efe6",
  "strokeWidth": 5,
  "x": 960,
  "y": 540,
  "animate": {
    "weight": [[0, 250], [0.8, 900, "out-expo"]],
    "width": [[0, 66], [1.0, 118, "out-expo"]],
    "color": [[0, "#ffffff00"], [0.75, "#f4efe6", "out-cubic"]],
    "strokeWidth": [[0, 5], [0.9, 0, "out-cubic"]],
    "letterSpacing": [[0, 0.05], [0.9, -0.02, "out-cubic"]]
  }
}
```

### Beat-driven points ring

A `points` ring that reacts to `beat`, `hit` and `energy`. Needs top-level `sound`.

```json
{
  "type": "points",
  "count": 80000,
  "colors": ["#ff5a36", "#ffd166", "#f4efe6"],
  "formula": [
    "a = u * tau * 4 + beat * 0.25",
    "rr = 200 + 70 * hit + 40 * energy",
    "x = rr * cos(a)",
    "y = rr * sin(a) * 0.5",
    "light = 0.2 + 0.8 * hit * (0.4 + 0.6 * energy)",
    "size = 2 + 4 * hit"
  ],
  "onBeat": {"scale": 0.02, "minEnergy": 0.5}
}
```

### Arrival that matches a push cut

`push-left` moves both scenes leftward; the inner group starts slightly to the right and settles, so the cut and the content share one motion vector.

```json
{
  "id": "match-cut",
  "duration": 2.4,
  "transition": {"type": "push-left", "duration": 0.45, "ease": "in-out-cubic"},
  "energy": [[0, 0.75], [1.0, 1.0], [2.2, 0.8]],
  "layers": [
    {
      "type": "group",
      "pivot": [960, 540],
      "animate": {"x": [[0, 120], [0.55, 0, "out-expo"]]},
      "layers": [
        {"type": "rect", "x": 960, "y": 540, "w": 880, "h": 300, "radius": 32, "fill": "#0e121a", "stroke": "#ffffff24", "strokeWidth": 2},
        {"type": "text", "text": "Next beat", "font": "flex", "weight": 800, "size": 120, "color": "#f4efe6", "x": 960, "y": 540}
      ]
    }
  ]
}
```

### Grade lift with bloom

Opens cool and near-monochrome, then lifts saturation, exposure and temperature. Grade keys sit directly under `post.animate`, not inside `grade`.

```json
{
  "post": {
    "bloom": 0.3,
    "bloomRadius": 40,
    "bloomFrom": 0.58,
    "vignette": 0.22,
    "grain": 4,
    "grade": {"exposure": 0, "contrast": 1.07, "saturation": 1.04, "temperature": 0},
    "animate": {
      "exposure": [[0, -0.35], [1.2, 0.08, "out-cubic"]],
      "saturation": [[0, 0.0], [1.4, 1.12, "out-cubic"]],
      "temperature": [[0, -0.3], [1.6, 0.08, "in-out-sine"]]
    }
  }
}
```

## Fixes for common tells

- **Linear fade-ins or linear slides on type and interface.** Replace with `out-expo`, `out-cubic` or `spring`; keep `linear` for camera drift, halo rotation and seamless loops.
- **Siblings landing on the same frame.** Offset with `start` or `enter.stagger` by 0.05 to 0.10 s; letters by 0.03 to 0.06 s.
- **Flat colour behind frosted glass.** Glass over a flat fill is just a tint. Put pixels, a gradient or a conic ring behind it.
- **Every effect switched on at once.** `cells`, `tear`, `smear`, bloom, glitch and particles in one beat read as noise. Pick one hero device per beat.
- **Whip zooming and bouncing every layer.** One camera move, one light direction, one accent.
- **Default purple-blue gradient or decorative rainbow.** Use a curated palette from [art-direction](../art-direction/SKILL.md).
- **Tiny or fast text.** Titles at least 90 px, labels at least 45 px, 5 % margins, about 0.4 s plus one second per 17 letters.
- **Uniform blur of 0 or 1.0 everywhere.** Keep 0.35 to 0.55 globally; set 0 only on counters and small fast text.
- **Dead frame 0 or dead holds.** Something visible at frame 0, something moving within 0.5 s, ambient life in every hold.
- **Music-unaware formulas or ungated beat pulses.** Gate `onBeat` with `minEnergy`; remember beat values are 0 without top-level music.
- **Fields that do not exist.** Arteria's `flex` has only `weight` (100 to 900) and `width` (62 to 125); there is no `opsz` or `slnt`.

## Before delivery

- [ ] No hero or interface entrance uses `linear`; `linear` appears only on camera drifts, rotations or loops.
- [ ] Sibling arrivals are staggered 0.05 to 0.10 s; letter staggers are 0.03 to 0.06 s.
- [ ] Every shot builds depth in ordered passes and has ambient motion in every hold.
- [ ] `motionBlur` is 0.35 to 0.55 globally, and 0 on counters and small fast text.
- [ ] One smooth camera move per scene, direction matching the transition, perspective 900 to 1400.
- [ ] One light direction across shadows; glow appears on at most one focal element.
- [ ] `onBeat` uses `minEnergy`, and formulas only depend on beat values when music is present.
- [ ] Frame 0 is populated and something moves within 0.5 s.
- [ ] `arteria check scene.json` reports 0 errors and 0 warnings; the contact sheet and tricky frames have been opened and reviewed.
- [ ] A fresh reviewer has seen the rendered frames without explanation and found nothing that blocks publishing.
