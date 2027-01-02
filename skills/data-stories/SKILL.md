---
name: data-stories
description: Animate numbers, counters, benchmark comparisons, charts and live telemetry in Arteria so figures land clearly and honestly. Use when a film must show a measured result, plot real data, compare options or keep a live readout on screen.
---

# Data stories

A number on screen is a claim. This skill covers how to animate counters, benchmark bars, plots and live telemetry in Arteria so a viewer can read the magnitude, the unit and the source at a glance. Every recipe is ordinary scene JSON and validates with `arteria check`; the complete field reference is [SKILL.md](../../SKILL.md).

Use it with [film-director](../film-director/SKILL.md) for the arc, [showreel-trailer](../showreel-trailer/SKILL.md) for fast capability cuts, [kinetic-type](../kinetic-type/SKILL.md) for big-number type, [art-direction](../art-direction/SKILL.md) for palette and contrast, and [sound-score](../sound-score/SKILL.md) for counter cues and beat timing.

## Show magnitude with length and position

When a viewer compares two values, give them the encoding the eye reads most accurately:

1. **Aligned position** — a `plot` line or points on one shared scale.
2. **Bar length** — a `rect` growing from a shared zero baseline, horizontally with `anchor: "left"` and animated `w`, or vertically with `anchor: "bottom"` and animated `h`.
3. **Angle or circle area only as decoration** — pies, rings and bubbles are hard to compare by eye, and circle area grows with the square of the radius. Do not use them to carry a comparison.

Keep these rules whenever a figure appears:

- **Start bars at zero.** A shared baseline is what makes bar lengths honest. If a plot zooms in to show variation, label both ends of the scale and say that the axis does not start at zero.
- **Use one shared scale for the whole comparison.** Convert values to pixels with a single factor so the bar lengths are proportional to the numbers.
- **Label the unit and the comparison.** Write "higher is better", "lower is better", the sample size and the machine or method in a short supporting line.
- **Show only measured values.** No placeholder numbers in a published film, no invented chart movement, no fake telemetry. If a value is illustrative, say so on screen or replace it before export.
- **Show the exact number at the endpoint.** Place the final value beside the bar tip or plot endpoint, and keep it readable as a still.

## Zero-jitter numerals

Digits that reflow while counting look like a broken display. Every counting figure and every live `{data.*}` readout gets the same treatment:

- Set `"tabular": true` on the text layer. Equal digit widths keep the number from shivering as digits change.
- Choose `"decimals"` intentionally for the unit:

| Figure | `decimals` | Example |
|---|---|---|
| Counts, requests, frames per second | `0` | `1,480 fps` |
| Multipliers and ratios | `1` | `10.7x` |
| Seconds and milliseconds | `2` | `9.42 s`, `11.31 ms` |

- Add `"thousands": ","` for large counts.
- Set `"motionBlur": 0` on the counter layer and on small live labels so every digit stays crisp.
- Anchor counters `left` at a shared `x` so gaining a digit grows to the right instead of shifting the centre.
- Finish every count-up **0.35 to 0.55 s before the cut**. The final value needs a held moment to be read; do not let the number land on the last frame.
- Use `out-cubic` or `out-expo` for the count so it settles decisively. Start it 0.15 to 0.3 s after the scene begins, so the frame is populated before motion starts.

## Counter cards

A single figure belongs on one card with one label and one honest note. The counter is anchored left, uses two decimals for seconds, and finishes 0.45 s before the cut.

### Recipe: animated counter card

A single figure belongs on one card with one label and one honest note. The counter is anchored left, uses two decimals for seconds, and finishes 0.45 s before the cut.

```json
{
  "id": "counter-card",
  "duration": 3.0,
  "background": "#0b0d12",
  "energy": [[0, 0.6], [0.8, 0.9], [2.8, 0.7]],
  "layers": [
    {"type": "rect", "x": 960, "y": 540, "w": 1180, "h": 520, "radius": 40, "fill": "#161b24", "stroke": "#ffffff1f", "strokeWidth": 2, "shadow": {"blur": 60, "x": 0, "y": 28, "color": "#00000080"}},
    {"type": "text", "text": "MEDIAN RESTORE TIME", "font": "mono-bold", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 430, "y": 356, "letterSpacing": 0.03},
    {"type": "text", "text": "{value} s", "font": "flex", "weight": 900, "width": 112, "size": 230, "color": "#f4efe6", "anchor": "left", "x": 430, "y": 530, "decimals": 2, "tabular": true, "motionBlur": 0, "animate": {"value": [[0.3, 0], [2.55, 9.42, "out-cubic"]]}, "sound": {"type": "counter", "at": 0.3, "duration": 2.2, "volume": 0.6}},
    {"type": "text", "text": "Median of 20 runs on one laptop.", "font": "sans", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 430, "y": 680},
    {"type": "rect", "x": 430, "y": 735, "w": 0, "h": 8, "radius": 4, "anchor": "left", "fill": "#ff5a36", "animate": {"w": [[0.1, 0], [0.6, 180, "out-expo"]]}}
  ]
}
```

Direction notes: the count starts at `0.3` s, reaches `9.42` at `2.55` s, and holds for the remaining `0.45` s before the cut. Replace the label and note with the real metric, sample size and machine. If the value is a multiplier, switch to one decimal and the `x` suffix; if it is a count, use zero decimals and `"thousands": ","`.

## Benchmark and comparison bars

Bars are `rect` layers. Animate their `w` from `0` with `out-expo`, keep the left edge fixed at the zero baseline, and stagger the rows by 3 to 5 frames at 60 fps (`0.05` to `0.08` s). Highlight the winning bar in the accent colour, mute the baseline bars, and move each exact value label with its bar tip using the same timing and curve.

The scene below is a complete `scenes[]` object. Replace the example labels and values with measured results before publishing, and keep the same scale factor across all rows.

### Recipe: benchmark bars

```json
{
  "id": "benchmark-bars",
  "duration": 3.0,
  "background": "#0b0d12",
  "energy": [[0, 0.65], [0.6, 0.95], [1.3, 1.0], [2.8, 0.8]],
  "layers": [
    {"type": "text", "text": "REQUESTS PER SECOND / HIGHER IS BETTER", "font": "mono-bold", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 140, "y": 150, "letterSpacing": 0.02},
    {"type": "text", "text": "Throughput", "font": "flex", "weight": 900, "width": 108, "size": 108, "color": "#f4efe6", "anchor": "left", "x": 140, "y": 250, "letterSpacing": -0.02},
    {"type": "text", "text": "Example data. Replace with measured runs.", "font": "sans", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 140, "y": 900},
    {"type": "rect", "x": 680, "y": 360, "w": 4, "h": 480, "anchor": "top-left", "fill": "#ffffff26"},
    {"type": "text", "text": "Batch A", "font": "sans-bold", "size": 50, "color": "#8b97ad", "anchor": "right", "x": 650, "y": 420},
    {"type": "text", "text": "Batch B", "font": "sans-bold", "size": 50, "color": "#8b97ad", "anchor": "right", "x": 650, "y": 560},
    {"type": "text", "text": "New path", "font": "sans-bold", "size": 50, "color": "#f4efe6", "anchor": "right", "x": 650, "y": 700},
    {"type": "rect", "x": 680, "y": 420, "w": 0, "h": 80, "radius": 14, "anchor": "left", "fill": "#4b5568", "animate": {"w": [[0.45, 0], [1.25, 144, "out-expo"]]}},
    {"type": "rect", "x": 680, "y": 560, "w": 0, "h": 80, "radius": 14, "anchor": "left", "fill": "#4b5568", "animate": {"w": [[0.52, 0], [1.32, 372, "out-expo"]]}},
    {"type": "rect", "x": 680, "y": 700, "w": 0, "h": 80, "radius": 14, "anchor": "left", "fill": "#ff5a36", "animate": {"w": [[0.59, 0], [1.39, 888, "out-expo"]]}, "onBeat": {"scale": 0.03, "glow": 0.2, "minEnergy": 0.7, "power": 1.5}},
    {"type": "text", "text": "240", "font": "flex", "weight": 800, "size": 56, "color": "#8b97ad", "anchor": "left", "x": 704, "y": 420, "tabular": true, "motionBlur": 0, "animate": {"x": [[0.45, 704], [1.25, 848, "out-expo"]], "opacity": [[0.38, 0], [0.52, 1]]}},
    {"type": "text", "text": "620", "font": "flex", "weight": 800, "size": 56, "color": "#8b97ad", "anchor": "left", "x": 704, "y": 560, "tabular": true, "motionBlur": 0, "animate": {"x": [[0.52, 704], [1.32, 1076, "out-expo"]], "opacity": [[0.45, 0], [0.59, 1]]}},
    {"type": "text", "text": "1,480", "font": "flex", "weight": 800, "size": 56, "color": "#f4efe6", "anchor": "left", "x": 704, "y": 700, "tabular": true, "motionBlur": 0, "animate": {"x": [[0.59, 704], [1.39, 1592, "out-expo"]], "opacity": [[0.52, 0], [0.66, 1]]}}
  ]
}
```

Direction notes: the scale here is 0.6 px per request per second (240, 620 and 1,480 become 144, 372 and 888 px). Keep the gap between the bar tip and its value constant — animate the value's `x` with the same key times and curve as the bar's `w`. If the bars fit a vertical layout, anchor them `bottom` on a shared horizontal baseline and animate `h` instead.

## Live plot curves and data series

Put the measured series under top-level `data`, either inline as a list of numbers or as a path to a JSON file that holds a list:

```json
{"data": {"ms": [11.42, 11.18, 10.94, 10.71]}}
```

A `path` layer with a `plot` object draws the series as a line:

- `data` names the series; `w` and `h` are the plot box in pixels.
- Set `min` and `max` explicitly so the scale is fixed and honest. Without them the plot fits the smallest and largest value in the window.
- `from` and `count` pick a slice of the series when needed.
- Drive the draw-on with `trimEnd` from `0` to `1`. Add `tip` for a dot at the moving end. Use `linear` when the curve is synchronized to a per-frame readout; use `out-cubic` for a decorative reveal.
- `{data.name}` in a text writes the current frame's value for that series, formatted with the layer's `decimals` and `thousands`. It clamps on the last value after the series ends, so match the series length to the scene frame rate when the readout should track the tip.
- Keep axes and baselines uncluttered: one hairline baseline, one range label at each end, no dense grid. Put the live value in large type with `"tabular": true` and `"motionBlur": 0`.

The following is a complete scene file. At 60 fps the 60 samples span one second of drawing, then the finished curve and final value hold for the rest of the scene. Replace the series with real timings.

### Recipe: live plot and readout

```json
{
  "size": [1920, 1080],
  "fps": 60,
  "background": "#0b0d12",
  "colors": {"ink": "#0b0d12", "paper": "#f4efe6", "hot": "#ff5a36", "dim": "#8b97ad"},
  "data": {"ms": [11.42, 11.18, 10.94, 10.71, 10.58, 10.66, 10.84, 11.02, 11.31, 11.65, 12.04, 12.38, 12.71, 12.93, 13.08, 13.12, 12.96, 12.64, 12.28, 11.92, 11.61, 11.38, 11.22, 11.14, 11.09, 11.06, 11.04, 11.02, 10.98, 10.92, 10.84, 10.76, 10.68, 10.62, 10.58, 10.56, 10.55, 10.57, 10.63, 10.71, 10.82, 10.94, 11.08, 11.21, 11.34, 11.46, 11.55, 11.62, 11.66, 11.68, 11.67, 11.65, 11.62, 11.58, 11.53, 11.48, 11.43, 11.38, 11.34, 11.31]},
  "sound": {"music": "ambient", "tempo": 84, "key": "D minor", "motif": ["D4", "A4", "F4", "E4"], "drums": 0.55, "bass": 0.85, "lead": 1.0, "fx": 0.9, "reverb": 1.15},
  "post": {"vignette": 0.22, "grain": 4, "grade": {"contrast": 1.06, "saturation": 1.04, "temperature": -0.03}},
  "scenes": [
    {
      "id": "trace",
      "duration": 2.6,
      "energy": [[0, 0.45], [0.9, 0.75], [2.4, 0.55]],
      "layers": [
        {"type": "text", "text": "FRAME TIME / LAST 60 FRAMES", "font": "mono-bold", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 160, "y": 150, "letterSpacing": 0.02},
        {"type": "text", "text": "{data.ms} ms", "font": "flex", "weight": 900, "width": 110, "size": 170, "color": "#f4efe6", "anchor": "left", "x": 160, "y": 270, "decimals": 2, "tabular": true, "motionBlur": 0},
        {"type": "rect", "x": 160, "y": 800, "w": 1600, "h": 2, "anchor": "top-left", "fill": "#ffffff2e"},
        {"type": "path", "plot": {"data": "ms", "w": 1600, "h": 420, "min": 0, "max": 16}, "anchor": "bottom-left", "x": 160, "y": 800, "stroke": "#ff5a36", "strokeWidth": 8, "tip": 22, "animate": {"trimEnd": [[0, 0], [1.0, 1, "linear"]]}},
        {"type": "text", "text": "0 ms", "font": "mono", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 160, "y": 872},
        {"type": "text", "text": "16 ms", "font": "mono", "size": 44, "color": "#8b97ad", "anchor": "right", "x": 1760, "y": 872},
        {"type": "text", "text": "Measured per frame on one laptop.", "font": "sans", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 160, "y": 960}
      ]
    }
  ]
}
```

Direction notes: if you only need a non-live highlight of the series, animate `trimStart` with `trimEnd` to isolate a window. Keep the plot line thick enough to read on a phone (`strokeWidth` 6 to 10), and keep `tip` large enough to see (18 to 26). If the scene is longer than the series, the final value stays on screen; make that hold intentional and leave time for the viewer to read it.

## Review and checklist

1. **Check.** `arteria check scene.json` reports 0 errors and 0 warnings. Use `"check": false` only on a layer that is deliberately clipped or covered.
2. **Sheet.** `arteria sheet scene.json -o sheet.png` and open it. Every bar tip, final number and plot endpoint should be readable as a still.
3. **Frames.** `arteria frame scene.json --at 1.2 -o f.png` at the middle of a count-up and near the landing; check that digits do not jump and the final value is held.
4. **Boxes.** `arteria boxes scene.json --at 1.8` when numbers beside a bar tip need alignment with other rows.
5. **Sound.** `arteria sound scene.json -o sound.wav` to confirm counter cues land with the count and do not overlap other cues.

- [ ] Every figure is measured, sourced and given a unit and a comparison baseline.
- [ ] Bars start at a shared zero baseline and use one scale factor; the winner is the accent bar and its exact value sits at the tip.
- [ ] `plot` layers have explicit `min` and `max`, draw with `trimEnd`, and show only real data.
- [ ] Every counter and live `{data.*}` readout sets `"tabular": true` and `"motionBlur": 0`, with `"decimals"` chosen for its unit.
- [ ] Count-ups finish 0.35 to 0.55 s before the cut and the final value is held.
- [ ] No pie, ring or bubble is used to carry a magnitude comparison.
- [ ] `arteria check` reports 0 errors and 0 warnings; the sheet and tricky frames have been opened and reviewed.
