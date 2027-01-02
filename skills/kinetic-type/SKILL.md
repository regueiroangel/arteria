---
name: kinetic-type
description: Move type with purpose in Arteria using the embedded variable flex font (weight and width), per-letter choreography, stroke and strokeWidth hollow-to-solid reveals, masks, gradient fills, shadows and blend modes, reading times and beat-locked motion. Use when a film is type-led, when a headline must carry weight and authority, or when tuning text sizing, stagger and timing.
---

# Kinetic type

Type can be the main character. This skill covers how to set, animate, mask, light and grade text in Arteria, from variable weight changes to per-letter choreography, outlined-to-filled reveals and beat-reactive headlines. Every recipe is valid scene JSON; run `arteria check scene.json`, and see [SKILL.md](../../SKILL.md) for the complete schema.

Use it alongside [film-director](../film-director/SKILL.md) for the arc, [product-launch](../product-launch/SKILL.md) for product films, [motion-feel](../motion-feel/SKILL.md) for timing, and [sound-score](../sound-score/SKILL.md) for beat-driven scoring.

## Fonts and text fields

All fonts are built in; no font files are required.

| Font | Character | Use for |
|---|---|---|
| `display` | Wide and heavy | Poster titles, roughly 0.68 em per letter |
| `display-medium` | Wide and medium | Subheads in a display voice |
| `sans` / `sans-bold` | Neutral workhorse, roughly 0.55 em per letter | Interface labels, captions, body |
| `mono` / `mono-bold` | Fixed 0.6 em per letter | Kickers, code, data, telemetry |
| `flex` | Archivo variable: `weight` 100 to 900 and `width` 62 to 125, both animatable | Kinetic headlines and type-led motion |

**Axis reality check.** `flex` exposes exactly two variable axes: `weight` and `width`. There are no `opsz` or `slnt` fields in the schema; unknown fields are errors. Only `flex` is variable. Custom fonts through top-level `fonts` must be `.ttf`; `.otf` and emoji are not supported, and right-to-left or complex scripts are not shaped.

Core text fields:

- `font`, `size` (px per em, default 80), `color`, `align` (`left`, `center`, `right`; follows the anchor by default), `lineHeight` (default 1.2), `letterSpacing` in ems; `-0.02` to `-0.03` suits large titles.
- `weight` and `width` on `flex` only.
- `maxWidth` breaks lines between words; `fitWidth` shrinks text to fit. Use one when a line could approach the edge.
- `text` as a string with `\n`, or as inline pieces: `["Built in ", {"text": "red", "color": "#f00", "font": "mono"}]`.
- Counters: `{value}` animated through `animate.value`, with `decimals` and `"thousands": ","`. Digits keep equal widths. `{frame}` and `{time}` also exist.
- `letters` for per-letter motion, `mask`, `shadow`, `glow`, `blend`, `extrude`, `fill` gradients and `along` paths.

Set sizes for the delivery frame. At 1920x1080, titles should be 90 px or larger and readable labels 45 px or larger; inside a scaled group multiply by `1 / group.scale`. On `9:16` (1080x1920) the short side is still 1080, so the same minimums hold.

## Weight, width and tracking as motion

Animate `weight`, `width`, `letterSpacing`, `size` and `color` on the layer itself. Arrivals feel crisp when the main axis change settles with `out-expo` or `out-back` while a slower tracking pull continues.

```json
{
  "type": "text",
  "text": "SIGNAL",
  "font": "flex",
  "weight": 900,
  "width": 64,
  "size": 300,
  "letterSpacing": 0.02,
  "color": "paper",
  "x": 960,
  "y": 540,
  "animate": {
    "weight": [[0, 200], [0.8, 900, "out-cubic"]],
    "width": [[0, 62], [1.2, 118, "out-expo"]],
    "letterSpacing": [[0, 0.08], [1.1, -0.03, "out-cubic"]]
  }
}
```

A reliable progression: start narrow and light (`weight` 200 to 300, `width` 62 to 70), land heavy and wide (`weight` 800 to 900, `width` 110 to 120). Move at most three or four axes at once; more competing morphs read as noise.

## Per-letter choreography

`letters` moves every letter independently, and neighbours make room when a letter changes width. It sits on a text layer:

- `by`: `char`, `word` or `line`.
- `stagger`: seconds between pieces (0.03 to 0.06 for characters, 0.06 to 0.10 for words).
- `from`: `start`, `end`, `center`, `edges`, `random`.
- `animate`: values for `x`, `y`, `z`, `scale`, `rotate`, `rotateX`, `rotateY`, `opacity`, `weight`, `width`. These add to the text's own values; `scale` and `opacity` multiply. Values accept keyframes.

```json
{
  "type": "text",
  "text": "ONE BEAT",
  "font": "flex",
  "weight": 800,
  "size": 230,
  "color": "paper",
  "x": 960,
  "y": 520,
  "letters": {
    "by": "char",
    "stagger": 0.05,
    "from": "center",
    "animate": {
      "y": [[0, 90], [0.65, 0, "out-expo"]],
      "opacity": [[0, 0], [0.35, 1]],
      "rotate": [[0, -8], [0.75, 0, "out-back"]]
    }
  }
}
```

For a rolling loop, give each letter a looping float and let `from: "edges"` or `"random"` create a wave:

```json
{
  "type": "text",
  "text": "RESTORE",
  "font": "flex",
  "weight": 900,
  "size": 260,
  "color": "paper",
  "letters": {
    "by": "char",
    "stagger": 0.04,
    "from": "random",
    "animate": {
      "y": {"keys": [[0, 0], [1.2, -18]], "loop": "pingpong", "wiggle": [2, 0.6]}
    }
  }
}
```

`enter` can also stagger per piece: `{"type": "rise", "by": "char", "stagger": 0.04, "duration": 0.55}`, or `up`, `down`, `left`, `right`, `fade`, `pop`, `zoom`, `wipe`, `wipe-up`, and `type` for letter-by-letter typing (great with `"cursor": true`). Remember that a layer with `enter` is invisible at its `start`; when frame 0 is the thumbnail, use `animate` instead.

For code reveals, use the text code mode: `"file": "scene.json"`, `"lines": [12, 20]` or `"lines": ["words to find", 9]`, `"highlight": "json"`, `"cursor": true` with `"enter": {"type": "type", "duration": 1.2}`.

## Masks

`mask` takes a layer; only what the mask covers stays visible. Put `"invert": true` inside it for the opposite. A text mask puts a picture inside a word, and the mask can move or animate.

A rect mask wiping a headline into view from the left:

```json
{
  "type": "text",
  "text": "REVEAL",
  "font": "flex",
  "weight": 900,
  "size": 280,
  "color": "paper",
  "x": 960,
  "y": 540,
  "mask": {
    "type": "rect",
    "x": 140,
    "y": 540,
    "w": 0,
    "h": 560,
    "anchor": "left",
    "fill": "#ffffff",
    "animate": {"w": [[0.2, 0], [1.0, 1640, "out-expo"]]}
  }
}
```

A photograph filling a word:

```json
{
  "type": "image",
  "src": "media/ink.jpg",
  "x": 960,
  "y": 540,
  "w": 1500,
  "h": 520,
  "fit": "cover",
  "mask": {
    "type": "text",
    "text": "FORM",
    "font": "flex",
    "weight": 900,
    "size": 380,
    "color": "#ffffff",
    "x": 960,
    "y": 540
  }
}
```

Pair a mask wipe with `"sound": "whoosh"` and the reveal becomes a designed moment. Avoid masking small labels; masks belong on large, deliberate type.

## Outlines and materialisation

Outlined type uses `"color": "#ffffff00"` together with `stroke` and `strokeWidth`. The fill and the stroke are two states of the same glyph, so animating colour, `strokeWidth`, `weight` and `width` gives one continuous materialisation instead of a cross-fade. Keep `strokeWidth` between 3 and 6 on display type of roughly 120 px and up; small labels stay solid.

```json
{
  "type": "text",
  "text": "HOLLOW",
  "font": "flex",
  "weight": 260,
  "width": 68,
  "size": 280,
  "letterSpacing": 0.05,
  "color": "#ffffff00",
  "stroke": "#f4efe6",
  "strokeWidth": 5,
  "x": 960,
  "y": 540,
  "animate": {
    "color": [[0, "#ffffff00"], [0.8, "#f4efe6", "out-cubic"]],
    "strokeWidth": [[0, 5], [0.85, 0, "out-cubic"]],
    "weight": [[0, 260], [0.9, 900, "out-expo"]],
    "width": [[0, 68], [1.1, 118, "out-expo"]],
    "letterSpacing": [[0, 0.05], [1.0, -0.02, "out-cubic"]]
  }
}
```

For a draw-in variation, start with `strokeWidth: 0` and transparent colour, animate the outline first, then bring the fill in.

## Colour flips, gradient fills, blends and shadows

Animate `color` between named palette colours or hex values:

```json
{
  "type": "text",
  "text": "NOISE → SIGNAL",
  "font": "flex",
  "weight": 900,
  "width": 110,
  "size": 190,
  "fitWidth": 1640,
  "color": "ink",
  "x": 960,
  "y": 540,
  "animate": {
    "color": [[0, "ink"], [0.9, "hot", "out-cubic"], [1.8, "paper", "in-out-cubic"]],
    "weight": [[0, 200], [0.9, 900, "out-expo"]],
    "width": [[0, 62], [1.2, 120, "out-expo"]]
  }
}
```

`fill` takes a `linear`, `radial` or `conic` gradient over the whole text. A conic sweep makes a prismatic poster word; rotating the layer turns the sweep. Stops may be see-through.

```json
{
  "type": "text",
  "text": "PRISM",
  "font": "flex",
  "weight": 900,
  "size": 320,
  "letterSpacing": -0.03,
  "x": 960,
  "y": 520,
  "rotate": -4,
  "fill": {
    "type": "conic",
    "angle": 0,
    "cx": 0.5,
    "cy": 0.5,
    "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#6c5ce7", "#ff5a36"]
  },
  "shadow": {"blur": 46, "x": 0, "y": 18, "grow": 0, "color": "#000000b8"},
  "animate": {"rotate": [[0, -18], [2.4, 2, "out-cubic"]]}
}
```

Every layer type (text, rect, image, video, path, group, particles, points, pixels) accepts `shadow`: `{"blur", "x", "y", "grow", "color"}`. A dark offset shadow adds weight and a consistent light direction; a bright colour with `y: 0` becomes a glow. `glow` is also available as a number or `{"strength", "radius", "color"}`.

Blend modes are `normal`, `add`, `screen`, `multiply`, `difference`, `overlay`, `soft-light`, `lighten`, `darken`. Stack a second copy of a word in `overlay` or `soft-light` with a bright shadow to make light spill off the letterforms:

```json
{
  "type": "text",
  "text": "BLOOM",
  "font": "flex",
  "weight": 900,
  "size": 300,
  "color": "#ffd166",
  "x": 960,
  "y": 540,
  "blend": "overlay",
  "shadow": {"blur": 60, "x": 0, "y": 0, "grow": 4, "color": "#ff5a36cc"}
}
```

For a gradient backplate behind type, put a `rect` with a gradient `fill` underneath and a soft-light highlight layer over it. `multiply` and `darken` sit well on light editorial pages; `screen`, `add`, `overlay` and `soft-light` suit dark worlds.

## Space and depth

Give large type dimension with `extrude`, `rotateX`, `rotateY` and the scene `camera`. `extrude` on text, rect and path takes a depth number or `{"depth": ..., "color": ...}` and is shaded by the scene light. Turn the shape slightly or the depth is invisible.

```json
{
  "type": "text",
  "text": "DEPTH",
  "font": "flex",
  "weight": 900,
  "size": 260,
  "color": "paper",
  "x": 960,
  "y": 540,
  "rotateY": -16,
  "extrude": {"depth": 90, "color": "#7d0a18"},
  "animate": {"rotateY": [[0, -26], [2.0, -10, "out-cubic"]]}
}
```

`along` places text on an SVG path:

```json
{
  "type": "text",
  "text": "AROUND THE CURVE",
  "font": "flex",
  "weight": 800,
  "size": 64,
  "color": "paper",
  "along": "M 160 760 C 480 180 1440 180 1760 760",
  "animate": {"letterSpacing": [[0, 0.3], [1.2, 0.02, "out-cubic"]]}
}
```

## Counters and data type

Counters use `{value}` in `text` and animate `value`. Anchor them `left` so gaining a digit does not shift the centre. Add `decimals` and `thousands` for real figures.

```json
{
  "type": "text",
  "text": "{value}%",
  "font": "flex",
  "weight": 900,
  "size": 360,
  "color": "paper",
  "anchor": "left",
  "x": 240,
  "y": 540,
  "decimals": 0,
  "animate": {"value": [[0.2, 0], [1.5, 87, "out-cubic"]]}
}
```

With `"thousands": ","`, 48200 renders as 48,200. Keep `motionBlur` low or 0 on counters and fast small text so digits stay readable.

## Timing, reading time and the beat

- **Check optical sizing on the frame.** Display headlines want heavy `weight` (800 to 900), tight tracking (`-0.02` to `-0.03` em) and short line height. Labels and captions want lighter weight, looser tracking (`0` to `0.04` em) and a readable minimum size. On `flex`, narrowing `width` makes type taller and more condensed; widening it gives wide cinematic titles. Verify balance on rendered frames at delivery size rather than trusting numbers alone.
- **Budget reading time.** About 0.4 seconds plus one second for every 17 letters after arrival. A 32-letter headline needs roughly 2.3 seconds on screen.
- **Tie motion to tempo.** At 120 BPM one beat is 0.5 s and one bar is 2.0 s. Land entrances, cuts and colour flips on beat multiples; the score bends cuts to beats.
- **Use gated beat pulses.** `onBeat`: `{"scale": 0.03, "glow": 0.25, "minEnergy": 0.45, "power": 1.4}` adds a decaying pulse on every beat and stays idle while the music's energy is below `minEnergy`.
- **Formula type.** Inside `points` and `pixels` formulas, `beat`, `bar`, `hit` and `energy` are available (0 without music). `hit` suits sharp accents; `energy` suits long swells.
- **Curves.** `out-expo` and `out-cubic` for arrivals, `in-cubic` for exits, `out-back` and `spring` for playful overshoot, `spring-soft` and `spring-loose` for a softer settle, `in-out-expo` for travel. `linear` keeps loops seamless.
- **Keep it clean.** One headline at a time, aligned to a shared `x`, with 5 % free margin, a few colours with one meaning each, and one family in several weights plus mono for code.

## Grade the type with the world

Set `post` at the top or per scene: `bloom`, `vignette`, `aberration`, `grain`, and `grade` with `exposure`, `contrast`, `saturation`, `temperature`, `tint` and `gamma`. Keyframe grade values directly under `post.animate` for a light hit on the headline.

```json
{
  "post": {
    "bloom": 0.25,
    "vignette": 0.22,
    "grain": 3,
    "grade": {"contrast": 1.08, "saturation": 1.08, "temperature": -0.04},
    "animate": {
      "exposure": [[0, -0.35], [1.2, 0.08, "out-cubic"]],
      "saturation": [[0, 0.75], [1.4, 1.12, "out-cubic"]],
      "temperature": [[0, -0.25], [1.6, 0.08, "in-out-sine"]]
    }
  }
}
```

Animated grade values sit under `post.animate` directly, never inside `grade`. `tear` and `smear` are also available under `post.animate` for a lost-signal hit on a cut.

## Full type-led scene file

Two scenes, one world, built-in music, and type snapping on the beat:

```json
{
  "size": [1920, 1080],
  "fps": 60,
  "background": "ink",
  "colors": {"ink": "#0b0d12", "paper": "#f4efe6", "hot": "#ff5a36", "dim": "#8b97ad"},
  "sound": {"music": "club", "tempo": 120, "key": "d minor", "motif": [0, 3, 7, 5]},
  "styles": {
    "kicker": {"type": "text", "font": "mono-bold", "size": 42, "color": "dim", "anchor": "left", "x": 140, "y": 150}
  },
  "scenes": [
    {
      "id": "ascend",
      "duration": 2.4,
      "energy": [[0, 0.5], [1.0, 0.95], [2.2, 1.0]],
      "layers": [
        {"style": "kicker", "text": "01 / TYPE THAT MOVES"},
        {
          "type": "text",
          "text": "ASCEND",
          "font": "flex",
          "weight": 900,
          "width": 64,
          "size": 300,
          "color": "paper",
          "x": 960,
          "y": 520,
          "shadow": {"blur": 44, "x": 0, "y": 18, "color": "#000000b0"},
          "onBeat": {"scale": 0.025, "glow": 0.2, "minEnergy": 0.55, "power": 1.5},
          "enter": {"type": "rise", "by": "char", "stagger": 0.04, "duration": 0.55},
          "animate": {
            "weight": [[0, 200], [0.8, 900, "out-cubic"]],
            "width": [[0, 62], [1.2, 118, "out-expo"]],
            "letterSpacing": [[0, 0.08], [1.0, -0.03, "out-cubic"]]
          },
          "sound": {"type": "impact", "at": 0.2, "volume": 0.8}
        },
        {
          "type": "rect",
          "x": 140,
          "y": 760,
          "w": 0,
          "h": 10,
          "radius": 5,
          "fill": "hot",
          "anchor": "left",
          "animate": {"w": [[0.3, 0], [1.1, 1640, "out-expo"]]}
        }
      ]
    },
    {
      "id": "colour",
      "duration": 2.6,
      "transition": {"type": "wipe-left", "duration": 0.4},
      "energy": [[0, 0.85], [1.4, 1.0], [2.4, 0.75]],
      "layers": [
        {"style": "kicker", "text": "02 / WEIGHT + COLOUR", "start": 0.15, "enter": {"type": "fade", "duration": 0.25}},
        {
          "type": "text",
          "text": "NOISE → SIGNAL",
          "font": "flex",
          "weight": 900,
          "width": 110,
          "size": 190,
          "fitWidth": 1640,
          "color": "ink",
          "x": 960,
          "y": 540,
          "animate": {
            "color": [[0, "ink"], [0.9, "hot", "out-cubic"], [1.8, "paper", "in-out-cubic"]],
            "weight": [[0, 200], [0.9, 900, "out-expo"]],
            "width": [[0, 62], [1.2, 120, "out-expo"]]
          },
          "sound": {"type": "shimmer", "at": 0.8, "volume": 0.6}
        }
      ]
    }
  ]
}
```

## Before delivery

- [ ] `arteria check scene.json` reports 0 errors and 0 warnings.
- [ ] `arteria sheet scene.json -o sheet.png` has been opened and reviewed; tricky frames opened with `arteria frame`.
- [ ] Titles are at least 90 px and labels at least 45 px at 1080p, with scaled groups accounted for; 5 % edge margin is respected.
- [ ] Every line stays on screen long enough: about 0.4 s plus one second per 17 letters.
- [ ] No `opsz`, `slnt` or other nonexistent fields; only `weight` and `width` on `flex`.
- [ ] Frame 0 is populated when it is the thumbnail, with no `enter`-only hero text hiding it.
- [ ] Colour flips land on the beat; `onBeat` is gated with `minEnergy` where it should hold back.
- [ ] Grading and blend layers keep the type readable on actual rendered frames.
