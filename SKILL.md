---
name: arteria
description: Make motion graphics videos (kinetic type, charts, 3D titles, particles, generative art from formulas, product films, screen captures with captions) from one JSON file. Use when someone asks for an animated video, a launch film, an intro, an animated chart or a social clip as an MP4, or for a single frame or contact sheet of one.
---

# arteria

You write one JSON file that describes a video. `arteria` draws it on every CPU core and hands it to ffmpeg. No browser, and no GPU needed. A single frame of a normal scene takes a few hundredths of a second, so look often.

The program is `bin/arteria` next to this file (build it with `./build.sh` if it is missing). On Windows it is `bin\\arteria.exe` (see Install in the README). It needs `ffmpeg` and `ffprobe` on `PATH`. Fonts are built in.

Examples to copy from: `examples/effects.json` (one effect in each scene), `examples/formulas.json` (points and pixels drawn by a formula, cells, tracking frames, glitches), `video/build_film.py` (the launch film: 26 scenes, most of them a formula, written as a script that makes `video/arteria.json`), `examples/tidepool/` (14 s for an app, with a phone and a chart, made by an agent that had read only this page), `examples/tour.json` (the basics).

## How to work

1. Write `scene.json`.
2. `arteria check scene.json`. It lists every mistake with the exact field (`scenes[1].layers[3].fill: expected a colour like "#ff3300", got "redd"`), then warns about text that leaves the frame, sits at its edge, is covered by a rect, picture or clip (not by a path or particles: look yourself), is too small for a phone or is gone too soon, and about clips that end before their layer does. Fix all errors. Fix each warning. When something is outside or covered on purpose, give that layer `"check": false`, so that 0 warnings keeps meaning something.
3. `arteria sheet scene.json -o sheet.png` and **open the picture**. Then look at full frames wherever something seems off: `arteria frame scene.json --at 3.2 -o f.png`.
4. Fix, and go back to 2. Look at the moments in the middle of a movement too, not only the settled ones.
5. `arteria render scene.json -o out.mp4`.

For a film somebody will publish, also read "Making a film that is worth watching" below before you start.

## Commands

| Command | What it does |
|---|---|
| `check scene.json` | errors (exit code 1) and warnings (exit code 0) |
| `frame scene.json --at 2.5 -o f.png` | one frame; `--frame 150` counts in frames |
| `sheet scene.json -o sheet.png` | 12 moments in one picture. `--at 0,1,2.5` or `--count 20` or `--every 0.5` picks them; `--scene ID` keeps to one scene; `--cols 4 --width 480` |
| `boxes scene.json --at 2.5` | the box of every visible layer in pixels, to line things up |
| `render scene.json -o out.mp4` | H.264 yuv420p, AAC sound. `--from 2 --to 5` renders a part; `--crf 20` (lower is better and larger; 16 to 24 make sense), `--preset medium`, `--gpu` (NVIDIA encodes), `--jobs N`, `--draw-only` to time the drawing, `--timings ms.json` to write how many milliseconds each frame took |

## A whole scene file

```json
{
  "size": [1920, 1080],
  "fps": 60,
  "background": "ink",
  "colors": {"ink": "#101418", "hot": "#ff4d2e"},
  "styles": {"title": {"type": "text", "font": "display", "size": 160, "letterSpacing": -0.02}},
  "audio": [{"src": "music.wav", "volume": 0.8, "fadeOut": 1, "duration": 5}],
  "scenes": [
    {
      "id": "open",
      "duration": 2.5,
      "layers": [
        {"style": "title", "text": ["Hello, ", {"text": "world", "color": "hot"}], "enter": {"type": "rise", "by": "char", "stagger": 0.03}},
        {"type": "rect", "y": 680, "w": 500, "h": 12, "radius": 6, "fill": "hot", "animate": {"w": [[0.3, 0], [1, 500, "out-expo"]]}}
      ]
    },
    {
      "id": "number",
      "duration": 2.5,
      "background": {"type": "linear", "angle": 60, "stops": ["#12203a", "#3a1230"]},
      "transition": {"type": "push-up", "duration": 0.5},
      "layers": [
        {"style": "title", "text": "{value}%", "size": 400, "decimals": 0, "animate": {"value": [[0.3, 0], [1.5, 87, "out-cubic"]]}}
      ]
    }
  ]
}
```

## Rules that hold everywhere

- **Time is in seconds from the start of the scene the layer is in**, also inside groups and in `animate`. Overlay layers count from the start of the video.
- **Positions are pixels from the top left.** `x, y` place the layer's `anchor` point, which is its centre unless you say otherwise. Without `x` or `y` a layer sits in the middle of the frame. Groups are different, see below.
- **Layers are drawn in order**: later ones cover earlier ones.
- **Files** (`src`, `file`, `fonts`) are relative to the scene file.
- **Colours** are `"#rgb"`, `"#rrggbb"`, `"#rrggbbaa"` or a name from `colors`.
- Unknown fields are errors. Use `"note"` (or any field that starts with `//`) for comments.

## Top level

`size` (even numbers, default 1920x1080), `fps` (default 60), `background`, `colors`, `styles`, `fonts`, `data`, `audio`, `motionBlur`, `post`, `scenes`, `overlay` (layers above every scene, such as a logo or a progress bar).

- **styles**: `{"name": {any layer fields}}`. A layer with `"style": "name"` takes what it does not say itself. One style per layer.
- **fonts**: `{"mine": "fonts/Mine.ttf"}`, TrueType `.ttf` only. Built in: `display` (wide, heavy, for titles), `display-medium`, `sans` (default), `sans-bold`, `mono`, `mono-bold`, and `flex` (Archivo with a variable `weight` 100 to 900 and `width` 62 to 125, both of which can move: the best choice for kinetic type). All of them cover European Latin letters with their accents, common punctuation, `€ ° × ± ≈` and arrows; ✓ is only in `sans` and `sans-bold` (or draw it as a path). No emoji. `check` names every letter a font lacks.
- **data**: `{"ms": [3, 5, 4]}` or `{"ms": "timings.json"}`, a file with a list of numbers. For `plot` and for `{data.ms}` in a text, which writes the number of the current frame.
- **motionBlur**: 0 (default) to 1: how much of a frame the shutter is open. 0.5 looks like film. Also per scene and per layer; `"motionBlur": 0` on a counter or on small text that travels keeps it readable. Only what moves costs time.
- **audio**: a list of `{"src", "at", "from", "duration", "volume", "fadeIn", "fadeOut"}`. `at` is when it starts in the video, `from` where it starts in the file. `fadeOut` needs `duration`: it ends when the duration does. `volume` multiplies: 1 leaves the file as it is, 2 is 6 dB louder, 10 is the most. Quiet files stay quiet, so measure the result with `ffmpeg -i out.mp4 -af volumedetect -f null -`; a peak between -6 and -1 dB is a good level (for social media: `-af ebur128=peak=true`, about -14 LUFS and at most -1 dB). Sounds are added together, and a limiter keeps the sum from clipping.

## Scenes

`id`, `duration` (required), `background` (default: the one at the top), `transition`, `layers`, `camera`, `post`, `motionBlur`, `sort`.

The video lasts the sum of the durations. `transition` is how this scene comes in from the one before; it takes place in the first moments of this scene while the one before keeps playing. Write `"fade"` or `{"type": "fade", "duration": 0.5, "ease": "in-out-cubic"}`. Types: `cut`, `fade`, `zoom`, `push-left/right/up/down` (both move), `slide-left/right/up/down` (the new one covers the old), `wipe-left/right/up`, `iris` (a circle opens), `slant-left/right` (a slanted edge), `blinds-left/right`, `cells` (the picture breaks into a grid of marks and comes back as the new one; see Cells). The direction is always the way the movement goes: `push-up` comes from below, `wipe-left` uncovers from the right edge towards the left. `zoom` brings the new scene in from 1.3 times its size while it fades in; use it between simple pictures.

One scene can hold a whole film. That is the way to make things travel from one part to the next, instead of cutting: the liquid that opens `video/arteria.json` turns from a play button into bars, a picture and an app icon inside one scene.

## Fields every layer has

| Field | Meaning |
|---|---|
| `type` | `text`, `rect`, `image`, `video`, `path`, `particles`, `points`, `pixels` or `group` |
| `x`, `y`, `anchor` | place. Anchors: `top-left top top-right left center right bottom-left bottom bottom-right` |
| `scale`, `rotate`, `opacity` | 1, 0 degrees (clockwise) and 1 by default. They work around the anchor |
| `start`, `end` | when it exists. Default: the whole scene |
| `enter`, `exit` | an effect by name or as an object, see below |
| `animate` | keyframes, see below |
| `shadow` | rect, image, video: `{"blur": 40, "y": 16, "x": 0, "grow": 0, "color": "#00000080"}`. With a bright colour and `y` 0 it is a glow |
| `blur` | pixels |
| `glow` | a number, or `{"strength": 1, "radius": 30, "color": "#f00"}` |
| `blend` | `normal add screen multiply difference` |
| `mask` | a layer: only what it covers stays visible. `"invert": true` inside it does the opposite. A text as mask puts a picture inside a word. The mask can move |
| `z`, `rotateX`, `rotateY` | space, see below |
| `follow`, `progress` | `"follow": "M0 0 C..."` moves the layer along an SVG path in frame pixels, `progress` from 0 to 1. `{"path": "M...", "orient": true}` also turns it |
| `repeat` | copies, see below |
| `cells` | the layer as a grid of marks, see Cells |
| `track` | a frame around it that says where it is, see Track |
| `motionBlur` | its own amount |
| `check` | `false`: no warnings about this layer and what is in it |
| `style`, `id`, `note` | |

### animate

`{"x": [[0, 100], [0.6, 900, "out-expo"], [2, 900]]}`: a list of `[seconds, value, curve]`. The curve shapes the way **to** that key; without one it is `in-out-cubic`. Before the first key and after the last the value stays. Works for `x y z w h scale rotate rotateX rotateY opacity radius blur glow progress`; on texts also `value weight width letterSpacing color extrude`; on rects `color strokeWidth extrude`; on paths `color strokeWidth trimStart trimEnd dashOffset morph extrude`; with `cells` also `cells cellSize`. On `points` and `pixels` any other name becomes a value the formula can use. If a property is in `animate`, its plain value is ignored. (`color` on a rect or path is its fill, or its stroke when it has no fill.)

More than a list: `{"keys": [[0, 0], [1, 20]], "loop": "repeat", "wiggle": [6, 0.8]}`. `loop` is `repeat` or `pingpong`; the first key says when the cycle begins, and equal first and last values make it seamless. `wiggle` adds a soft random movement: how far, how many times a second.

Curves: `linear`, `hold` (jumps at the key), `in-`, `out-` and `in-out-` with `quad cubic quart expo sine back circ elastic`, `spring`, `spring-soft`, `spring-loose`, `bounce`, `ease`, `ease-in-out`, or four numbers as in CSS: `[0.2, 0, 0, 1]`. For things that arrive use `out-expo` or `out-cubic`; for a playful overshoot `out-back` or `spring`; `linear` for constant drift.

### enter and exit

`"enter": "up"` or `{"type": "up", "duration": 0.5, "ease": "out-cubic", "distance": 60}`.

| Type | |
|---|---|
| `fade` | |
| `up down left right` | moves in that direction while it fades, `distance` pixels |
| `pop` | grows from small with an overshoot |
| `zoom` | shrinks from large |
| `wipe`, `wipe-up` | uncovers from the left edge to the right, or from below |
| `rise` | text only: comes up from behind the line, like a mask |
| `type` | text only: letter by letter; `duration` is for the whole text |

On text, `"by": "word"` (or `"char"`, `"line"`) with `"stagger": 0.06` plays the effect piece by piece. `exit` ends at the layer's `end`, or at the end of the scene. A layer with `enter` is invisible at its `start`: if the first frame of the video matters (it is often the thumbnail), use `animate` with `scale` there instead.

## text

- `text`: `"Hello"`, with `\n` for a new line, or a list of pieces: `["Built in ", {"text": "red", "color": "#f00", "font": "mono"}]`.
- `font`, `size` (pixels per em, default 80), `color`, `align` (`left center right`; follows the anchor by default), `lineHeight` (1.2), `letterSpacing` (in ems; -0.02 suits big titles).
- `maxWidth` breaks lines between words. `fitWidth` makes the text smaller until it fits. Use one of them whenever a line could come near the edge.
- **Counters**: put `{value}` in the text and animate `value`. `decimals` sets how many, `"thousands": ","` writes 48,200. Digits keep equal widths so the number does not shake.
- `{frame}` and `{time}` write the frame number and the seconds.
- **Letters**: `"letters": {"by": "char", "stagger": 0.04, "from": "start", "animate": {...}}` moves every letter (`word`, `line`) by itself, for as long as you want, in `x y z scale rotate rotateX rotateY opacity weight width`. The values are added to the text's own (`scale` and `opacity` multiply). `from`: `start end center edges random`. Neighbours make room when a letter gets wider.
- `along`: an SVG path the text runs on. `fill`: a gradient over the whole text. `extrude`: see space.
- **Code**: `"file": "scene.json"` shows a file instead of `text`. `"lines": [12, 20]` picks lines, `"lines": ["words to find", 9]` picks 9 lines from the first that contains the words. `"highlight": "json"` colours JSON. `"cursor": true` adds a block cursor, for use with `type`.

The box of a text goes from the top of the capitals of its first line to the baseline of its last; the tails of g, j, p, q and y hang below it. So `center` looks centred, and `top` with `y: 100` puts the top of the capitals at 100.

In a typical sans font a letter is about 0.55 × `size` wide; `display` is wider, about 0.68; `mono` is exactly 0.6.

## rect

`w`, `h` (required), `fill`, `radius`, `stroke`, `strokeWidth` (drawn inside the edge). For a circle set `radius` to half of `w`. With `stroke` and no `fill` it is an outline.

A `fill` or `background` can be a gradient: `{"type": "linear", "angle": 90, "stops": ["#112", "#445"]}` (0 is left to right, 90 top to bottom) or `{"type": "radial", "x": 0.5, "y": 0.5, "r": 0.6, "stops": [[0, "#fff"], [1, "#fff0"]]}` with `x y r` as parts of the box. Stops may be see-through.

To grow a bar from the left, give it `"anchor": "left"` and animate `w`; from the bottom, `"anchor": "bottom"` and `h`.

## path

`{"type": "path", "d": "M0 0 L100 50 Z", "fill": "red"}` or with `"stroke"` and `"strokeWidth"`. Any SVG path. Without `x` and `y` its numbers are frame pixels; `x` and `y` move its 0, 0 there, and it scales and turns around its middle (or around `pivot`). With `anchor`, `w` or `h` it is placed like a picture.

- `trimStart`, `trimEnd` (0 to 1): how much of the line is drawn. Animate `trimEnd` to let it draw itself.
- `cap` (`round`, `flat`), `dash` ([on, off]), `dashOffset`, `taper` ([1, 1]: how thick it starts and ends).
- `to` and `morph` (0 to 1): turns into another path. Both look best with one closed shape each; begin them at a similar point and go the same way round.
- **Charts**: `"plot": {"data": "ms", "w": 1600, "h": 400, "min": 0}` instead of `d` draws the numbers as a line; `max`, `from`, `count` are optional. Give it `"anchor": "bottom-left"`. Bars are rects.
- `tip` puts a dot of that size at the moving end of any line that is drawn with `trimEnd`. It stays when the line is finished; to be rid of it, end that layer and start the same line without `tip`.
- `trimEnd` itself is not smeared by motion blur, but a layer that follows the same path is. Give that one `"motionBlur": 0` or it runs ahead of its line.

## particles

`{"type": "particles", "count": 300, "size": [6, 14], "colors": ["red", "#fff"], "shape": "dot", ...}` with one of these:

- `"burst": true`: out of the point `x, y`. `speed` [slow, fast] in pixels a second, `life` in seconds, `angle` and `arc` (-90 is up, 360 is all around), `gravity`, `drag`. With `rate` (a second) it keeps going, like a fountain.
- `"path": "M-100 540 H2020"`: a stream along a line. `speed` is in lengths of the path a second, `spread` how wide the stream is, `depth` how deep.
- `"form": {"text": "GO", "font": "flex", "weight": 900, "size": 500}`: scattered over `spread` ([w, h]) at `progress` 0, the text at 1. With `"grid": 14` inside `form` (at least 3) the text is filled with one particle every 14 pixels in straight rows, and `count` is left out.

`shape`: `dot cell glow square`. `swirl` makes them wander. `seed` picks another arrangement; the same file always gives the same picture.

## points

Up to 2,000,000 points of light or ink, each where a formula puts it. This is the layer for flowers, planets, oceans, galaxies, anatomy: anything you can describe with sums. A million of them, with the rest of their scene, take 0.12 to 0.3 s a frame on one core of a laptop.

```json
{"type": "points", "count": 300000, "colors": ["#2a0008", "#e3142b", "#fff3ea"], "rotateX": -28, "formula": [
  "x = (r1 - 0.5) * 2600; z = (r2 - 0.5) * 2000",
  "d = length(x, z)",
  "y = 150 * cos(d / 60 - t * 9) * exp(-d / 520)",
  "tone = 0.4 + y / 220; light = 0.5 * smooth(1250, 300, d); size = 2.2"
]}
```

- **What the formula starts with**: `i` (number of the point), `u` (the same from 0 to 1), `r1 r2 r3 r4` (random, 0 to 1, its own for ever), `t` (seconds in the scene), `p` (0 to 1 through the layer), `w h` (the frame), and every name of your own under `animate`.
- **What it sets**: `x y z` (pixels from the layer's place; `y` grows downwards, `z` towards the eye), `size` (pixels across), `light` (how bright, or how dense as ink), `tone` (0 to 1 through `colors`), `turn` (degrees, for letters). Leave out what you do not need.
- `look`: `light` (adds up and burns to white, for dark grounds) or `ink` (gets denser and keeps its colour, for light ones). `gain` multiplies the light of all of them: the first thing to change when a picture is too dark or burnt out.
- `hide`: points further than this many pixels behind others do not show, which turns a cloud into a solid thing. 10 to 40 for surfaces; 0, the default, shows everything.
- **Letters instead of dots**: with `text`, or `file` and `lines`, every point is one letter in a plain `font` such as `mono-bold`; `row` and `col` say which one, `wrap` breaks long lines. `size` is then the size of the letter.
- `shape` and `shapeBlur`: see pixels.
- It stands in space like any layer: `rotateX`, `rotateY`, `scale`, the scene's camera and its depth of field.

A surface looks solid when it has light: work out the direction it faces (`nx ny nz`), then `lit = sat(-0.5 * nx - 0.6 * ny + 0.6 * nz)`. Give the edge a little extra with `pow(1 - abs(nz), 3)`.

## pixels

A picture that a formula works out pixel by pixel: liquids, glass, tunnels, patterns, things that melt into each other.

- **It starts with** `x y` (pixels from the middle of the layer, `y` downwards), `t p w h` and your own names from `animate`.
- **It sets** `r g b` (0 to 1) and `a`, or `tone` (through `colors`), `light` (multiplies the colour) and `a`.
- `w`, `h`: the box it fills; without them, the whole frame. `every` (1 to 16): one value for so many pixels each way; 2 is a quarter of the work and hard to see in soft pictures. `skip` (such as 16): first looks at the corners of squares of that size and leaves out those where `a` is 0. Use it whenever most of the frame is empty, with nothing thinner than the squares.
- `shape`: a layer whose edge the formula can ask about. `shape(x, y)` is how many pixels a place is inside it (below 0: outside), `swell(x, y)` how high it stands there when it is blown up like a balloon. `shapeBlur` rounds it. That is how letters become liquid:

```json
{"type": "pixels", "skip": 16, "shapeBlur": 4, "shape": {"type": "text", "text": "wet", "font": "flex", "weight": 900, "size": 620}, "formula": [
  "nx = swell(x - 2, y) - swell(x + 2, y); ny = swell(x, y - 2) - swell(x, y + 2)",
  "l = 1 / length(nx, ny, 4); lit = sat((-0.5 * nx - 0.7 * ny + 2) * l); shine = pow(lit, 40)",
  "r = 0.35 + 0.55 * lit + shine; g = 0.02 + 0.07 * lit + shine; b = 0.04 + 0.12 * lit + shine",
  "a = smooth(-1, 1, shape(x, y))"
]}
```

To melt two things together, write each as "how far inside am I" and join them with `0 - smin(0 - one, 0 - other, 40)`.

## The formula language

A string, or a list of lines. Every line has one or more assignments with `;` between them. `check` reads it and names the line and the word it does not understand.

- `+ - * / %`, `< <= > >= == !=` (1 or 0), `&& || !`, `a ? b : c`, and `+= -= *= /=`.
- `sin cos tan atan(y, x) exp log pow sqrt abs sign floor round fract min max mix(a, b, k) clamp(x, lo, hi) sat(x)` (clamp to 0 and 1) `smooth(from, to, x)` (from may be the larger one) `step mod length(x, y[, z])`, `dot` (x, y, z of one arrow, then of the other); `pi` and `tau`. Angles are in radians.
- `noise(x[, y[, z]])` about -1 to 1, `fbm(x, y, z, 5)` (noise on noise, 1 to 8 layers), `hash(...)` 0 to 1 and always the same for the same numbers, `smin(a, b, k)` and `smax(a, b, k)` (soft minimum and maximum), `ease(x)` (0 to 1 with a soft start and end), `pulse(x, w)` (a bump of height 1 at 0 that is gone at `w`), `tri(x)` (up and down in straight lines, once for every whole number).
- `for k in 5 { ... }` with `break if x > 4`. A name that is set for the first time inside a loop is gone after it: give it a value before.
- Functions: `ring(a) = 300 + 20 * sin(a * 9)` or `wave(q, z) { d = length(q, z); return cos(d / 40) }`.

It is fast because it sorts itself out: what depends on neither the time nor the point is worked out once, what depends on the time once a frame, and what each point keeps (`r1`, a place that never moves) once for the whole video. So put the time in as late as you can.

## Cells

`"cells": 24`, or `{"size": 24, "look": "glyphs", "amount": 1, "from": "random", "ground": "#000", "seed": 1}`, on a layer or in `post` for the whole picture: it turns into a grid of marks.

- `look`: `glyphs` (signs from a dot to a full square), `dots`, `squares`, `bars`, `mosaic` (the plain colour). `ground` is what shows between them.
- Animate `cells` (0 to 1, how many have turned) and `cellSize`. `from` says where it begins: `random left right top bottom center edges`.
- As a transition: `{"type": "cells", "duration": 0.5, "size": 30, "look": "dots", "from": "center"}`.

## Track

`"track": true`, or an object: a thin frame around the layer with a label that says where it is, like tracking software. It follows the layer through space and stays sharp.

`by` (`all line word char`), `color`, `labelColor`, `dotColor`, `width` (2), `pad` (10), `size` (24, of the label), `label` (`"x: {x}  y: {y}"`; also `{w}` and `{h}`; `""` for none), `shape` (`box corners`), `link` (dashed lines from one to the next and from the last to the first) and `bow` (how far they bend), `start`, `end`, `snap` (seconds it takes to close in), `stagger`, `font`. With `by: "char"` keep the label short: `"{x}"`.

## repeat

`"repeat": {"count": 12, "x": 90, "rotate": 10, "delay": 0.05}` on any layer makes copies, each a step further than the one before; `delay` shifts all its times. `"scatter": {"x": 400, "y": 300}` adds a random amount up to that. Text may say `{n}`, the number of the copy.

## Space

`z` moves a layer towards the eye (above 0) or away, `rotateY` turns it around the vertical axis (above 0 the right side goes away), `rotateX` around the horizontal one (above 0 the top goes away). A group carries its layers with it. A phone that turns, 760 x 1500 in the middle of a 1920x1080 frame:

```json
{"type": "group", "pivot": [960, 540], "scale": 0.6, "rotateX": -8, "animate": {"rotateY": [[0, -60], [1.6, 24, "out-cubic"]]}, "layers": [
  {"type": "rect", "x": 960, "y": 540, "w": 760, "h": 1500, "radius": 110, "fill": "#2a2023", "extrude": {"depth": 90, "color": "#b3a5a4"}},
  {"type": "group", "z": 1, "x": 616, "y": -174, "clip": true, "w": 688, "h": 1428, "radius": 80, "layers": [
    {"type": "rect", "x": 344, "y": 714, "w": 688, "h": 1428, "fill": "#f4ebdf"},
    {"type": "text", "text": "Hello", "font": "flex", "weight": 800, "size": 150, "x": 344, "y": 300, "color": "#140a0c"}
  ]}
]}
```

- `extrude` on text, rect and path: how deep, or `{"depth": 120, "color": "#7d0a18"}` for the sides. They are shaded by the light by themselves. Turn it a little or nobody sees the depth.
- A scene's `"camera": {"x", "y", "z", "rotate", "rotateX", "rotateY", "perspective", "focus", "aperture", "fog": [near, far], "animate"}`. `z` goes into the picture. `perspective` is the distance of the eye (default about the width of the frame; smaller is wilder). With `aperture` above 0 what is far from the depth `focus` blurs.
- Layers are drawn in the order of the file, not by distance. `"sort": true` on a scene or group draws the farthest first.

## The finished picture

`"post": {"bloom": 0.5, "bloomRadius": 40, "bloomFrom": 0.55, "vignette": 0.3, "aberration": 4, "grain": 6}`, at the top or per scene. `bloom`, `aberration`, `tear`, `smear`, `cells` and `cellSize` can be in its `animate`. Grain makes the MP4 several times larger.

Two that look like a lost signal, for a few frames on a cut or a loud beat: `tear` pushes bands of the picture sideways, up to so many pixels; `smear` (0 to 1) holds one row, the one at `smearAt` (0 to 1 from the top), and pulls it over the rest. `"animate": {"tear": [[1, 0], [1.05, 160], [1.4, 0, "out-cubic"]]}`.

## image and video

`src`, `w`, `h`, `radius`, `fit` (`cover` fills the box and crops, `contain` fits inside, `stretch`). `"focus": [0.5, 0]` says which part `cover` keeps: 0 is left or top, 1 right or bottom, 0.5 the middle. Give only `w` or only `h` and the other follows. PNG, JPEG, WebP, GIF (first frame) and BMP. `"crisp": true` keeps pixel art sharp; leave it out when the picture moves or scales slowly, because hard pixels shimmer then.

Video also takes `from` (seconds into the file) and `speed` (2 is twice as fast). It plays from the layer's `start`; after its last frame that frame stays, and `check` says from when. `ffprobe -v error -show_entries format=duration -of csv=p=0 clip.mp4` prints how long a file is. Its sound is not used: add the file under `audio` if you want it.

## group

`{"type": "group", "layers": [...]}` moves, scales, turns and fades several layers together. Inside, positions are frame positions as usual, so wrapping layers in a group changes nothing by itself. `x, y` (default 0) shift everything; `pivot` (default the middle of the frame) is the point it scales and turns around. A slow camera move is a group with `"animate": {"scale": [[0, 1], [4, 1.08, "linear"]]}`. With `"clip": true, "w", "h"` only what falls in that box, from the group's 0, 0, is shown. `"radius"` rounds that box. `w` and `h` can move: growing `w` from 0 uncovers what is inside from the left. As in any group, `pivot` and the layers inside count from the group's own 0, 0, which is why `x, y` moves it all: give a card or a screen its own small coordinates and place it with `x, y`. A group fades as one picture, and `blur`, `glow`, `blend` and `mask` treat it as one too.

## What makes the result good

- Most people watch on a phone with the sound off. In a 1920x1080 video keep titles above 90 and everything that must be read above 45 pixels in `size`. What is inside a group with a scale of 0.7 needs 1 / 0.7 times that.
- One idea at a time. Allow about 0.4 s plus one second for every 17 letters after a text has arrived.
- Something should be on screen in frame 0, and something should move in the first half second.
- Keep 5 % of the frame free at every edge. Align things to a few shared `x` values.
- Movements of 0.3 to 0.8 s feel quick and clear. Start the next thing before the last one has stopped. `out-expo` for what arrives, `in-cubic` for what leaves, `in-out-expo` for what travels across the page.
- Hold the last scene for a second and a half.

## Making a film that is worth watching

What was learned from more than thirty rounds of the films in `video/`.

1. **Write what it has to explain first**, as a table: time, what is on screen, what it is for. 30 to 45 seconds for a product, 10 to 15 for one thought: what it does, seen working, the name. Take out whatever is only there to impress. Effects are cheap here, so the first version always has too many.
2. **Find one object that carries the film** and let it travel, instead of cutting between slides. In `video/arteria.json` it is a drop of blood: it opens the film as a play button, runs through an artery, grows into everything the engine can draw, and lands as the name.
3. **Say plain things.** "The video is a JSON file." works; "Motion, reinvented." does not. One headline at a time, always in the same place.
4. **Few colours, one meaning each.** A page colour, an ink and one accent that always marks the same thing. One family of type in several weights, and a mono for code.
5. **Show, then name.** Change a line of the file and, a quarter of a second later, the picture. Examples should look like something a person would publish (a button, a phone, a chart with real numbers), not like a test of the feature.
6. **Every figure on screen is measured.** Say on what machine, show what it is compared with, and give charts a scale. Let a script write it into the scene (`video/build_film.py` does), so it cannot get old. `--timings` gives the milliseconds of each frame of the film itself.
7. **Put the movements on a beat.** At 150 beats a minute that is every 0.4 s. Make the sound with a script (`video/sound/score.py`: numpy only, nothing sampled) and let the script that writes the scene file also write when things happen (`video/sound/cues.json`), so that moving one moves the other. Leave silence before the loudest moments: it is what makes them loud.
8. **The first second decides.** Frame 0 already shows the thing and says what it is, and something large changes every 0.2 to 0.4 s until the viewer has the idea. Then let it breathe.
9. **End with the name, one line that says what it is, and what to do next.** Never a dead link.
10. **Look at it like a stranger.** `video/review.sh` cuts the MP4 into full frames, a sheet at phone size and 12-frame strips of each cut. Without that script: `ffmpeg -ss 2.9 -i out.mp4 -vf "fps=30,scale=480:-2,tile=4x3" -frames:v 1 strip.png`. Look at the strips: that is where text half way out, blurred digits and lone slivers of colour show. Then give those pictures, without your explanation, to a reviewer who has not seen the film (a new agent will do) and ask for problems that would stop a professional from publishing it. Fix and repeat until several new reviewers in a row find none.

Small things that cost a round each: a counter anchored in its centre shakes when it gets a digit more (anchor it left); a label beside a peak ends up on the next peak when the data changes; a panel that leaves with `out-expo` shows a thin strip for a long time (end it sooner); two bright cards in a row look like one.

## Size and speed of the MP4

`--gpu` encodes on an NVIDIA card: about a third sooner and 1.7 times as big for the same quality. Use it for drafts; deliver without it. It fails with a clear message when there is no such card. The drawing is the same either way.

The default (`--crf 20`, x264 tuned for drawn pictures) is as good as the eye can tell for flat graphics and about a third smaller than `--crf 16`. Flat colours are almost free; grain, large particle fields and full-screen footage are what weighs. Use `--crf 23` for a chat, `--crf 16` for a master that will be cut again.

Drawing costs most in points by the million, pixels over the full frame with loops in them, motion blur of large layers (each one is drawn up to 28 times when it moves fast), large blurs and full-screen particles. Points and grain also make the MP4 large: the noise in them is real detail. `--timings` shows which frames are slow.

## What it does not do

Clips are unpacked while the program works, into a folder next to the output file that goes away afterwards: allow up to 190 MB for each second of a full-screen clip at 60 fps.

No templates: for layers that differ in more than `repeat` can say, write the JSON with a small script. 3D means flat sheets and extruded shapes in space: no models, textures on sides, or shadows between them. No sound synthesis. Right-to-left and complex scripts are not shaped. `.otf` fonts are refused, and only `flex` has a variable weight.
