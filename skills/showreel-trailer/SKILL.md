---
name: showreel-trailer
description: Direct fast, high-impact capability trailers and sizzle reels in Arteria where every feature is demonstrated live on screen rather than listed. Use for capability reels, launch trailers, sizzle cuts and short high-energy promos built from native JSON.
---

# Showreel and capability trailers

A capability trailer is not a feature list with music over it. It is a proof: every cut shows the engine doing the thing while the caption names it. This skill covers how to pace, cut and score a fast showreel in Arteria so each beat lands on the music and reads clearly even when paused. The complete field reference is [SKILL.md](../../SKILL.md).

Use it with [film-director](../film-director/SKILL.md) for overall discipline, [shot-book](../shot-book/SKILL.md) for ready compositions, [motion-feel](../motion-feel/SKILL.md) for timing and curves, [art-direction](../art-direction/SKILL.md) for palette and type, [data-stories](../data-stories/SKILL.md) for benchmark figures, and [sound-score](../sound-score/SKILL.md) for the score and cues.

## Show, never just tell

Every claim must be running live in the frame behind or inside its caption. A caption that says "frosted glass" sits on a frosted pane sweeping over a live gradient; a caption that says "conic light" sits inside a rotating conic ring; a caption that says "particles" plays while the particles gather into a mark; a caption that says "speed" sits beside animated bars or a plotted curve. The viewer should be able to mute the film and still see the feature working.

| Claim | What runs live in the same shot |
|---|---|
| Frosted glass | A `backdropBlur` rect sweeping or settling over a moving conic ring, gradient or `pixels` field, with translucent fill, hairline stroke and soft shadow |
| Conic light | A rotating conic gradient fill on a rect, optionally `blend: "screen"` with soft `blur`, behind the caption |
| Outlined type | A `flex` word with `stroke` and `strokeWidth` animating to solid fill while the weight and width move |
| Particles | A `particles` form gathering into a path, text or picture while the caption enters |
| Colour grade | A scene whose `post.animate` lifts exposure, saturation and temperature live behind the title |
| Speed and benchmarks | Bars growing from a shared baseline or a `plot` drawing with a live `{data.*}` readout beside the claim |

Rules that keep the proof honest:

- **Put the feature in the same frame as the claim.** Do not cut from a static text card to a separate demo. The claim and the live evidence share one shot.
- **Keep captions short.** Two to four words or a short headline. The feature carries the detail; the caption names it.
- **Use one hero device per cut.** A glass sweep, a conic ring, a particle assembly or a number punch. Two competing effects blur the proof.
- **Show real values and real files.** Replace example copy, metrics and media with real material before rendering.

## Trailer pacing and escalation

A short capability reel has a clear shape: hook, establish, rapid-fire montage, breath, title drop. The whole arc can fit in 10 to 20 seconds.

1. **Cold open hook, first 1.5 to 2.0 s.** Frame 0 already shows the strongest live visual and the first line or number. Something large moves within the first half second. Use `animate` from frame 0 rather than `enter` when frame 0 is the thumbnail.
2. **Establishing beats, 2.0 to 2.5 s each.** Early scenes show the subject clearly, let the viewer register the capability, and build the world. Energy rises from around 0.65 to 0.9.
3. **Rapid-fire montage, 0.8 to 1.4 s per cut.** Peak energy. Each cut demonstrates one capability live, with a short caption or a big number. Keep transitions fast (0.2 to 0.4 s) or cut hard on the downbeat. One idea per beat.
4. **Quiet breath, 0.3 to 0.5 s.** A sudden dip right before the final title: low energy, almost no motion, no new copy, one small held shape or a single frame of darkness. This contrast is what makes the finale land.
5. **Final title impact, 2.5 to 3.5 s.** The drop lands exactly on the downbeat after the breath. The wordmark arrives large and sharp, one plain line explains what this is, and the card holds for at least 1.5 s before the end.

Lock the structure to the score. Set top-level `sound` with `music: "epic"` or `"club"` and a `tempo` between 120 and 132. At 120 BPM one beat is 0.5 s and one bar is 2.0 s; at 132 BPM one beat is about 0.455 s and one bar is about 1.82 s. Scene boundaries are downbeats in the built-in score, so choose scene durations and cue times on beat or bar multiples:

- Establishing beats at 2.0 or 2.5 s fit exactly on one bar or five beats at 120 BPM.
- Montage cuts at 1.0 s (two beats) or 1.5 s (three beats) stay inside the 0.8 to 1.4 s guideline or just above it while landing on beats.
- The breath is one beat: 0.5 s at 120 BPM, about 0.45 s at 132 BPM.
- The final title and its impact cue start on the downbeat after the breath.
- Set per-scene `energy` to shape the arc: establish around 0.65 to 0.9, montage at 1.0, breath near 0.05 to 0.15, finale at 1.0 easing down to around 0.8 for the hold.
- Use `onBeat` with `minEnergy` on hero elements during the loud sections, and turn it off or gate it high in the quiet breath.
- Let transitions finish inside one beat: 0.2 to 0.45 s. A transition longer than the cut smears two beats together.

## Numbers as rhythm

Pair rapid capability cuts with big, high-contrast headline numbers. A number is concrete and travels faster than a sentence. Format each punch like a poster:

- Use `flex` at `weight: 900`, `width` between 100 and 120, and a `size` of 240 to 360 px at 1080p.
- Set `"tabular": true` and `"motionBlur": 0` on every counting number and live readout.
- Pick `"decimals"` deliberately: `0` for counts and fps, `1` for multipliers such as `10.7x`, `2` for seconds or milliseconds.
- Keep the unit or caption to two to four words, in a second line or beside the number. For example `10.7x` with `FASTER RESTORES`, or `1,480` with `REQUESTS PER SECOND`.
- Anchor the counter `left` at a shared `x`, or use `fitWidth` when centring, so the line does not drift as digits change.
- Finish the count 0.35 to 0.55 s before the cut to the next shot. The last value needs a held moment to be read.
- Alternate number punches with live visual demonstrations so the reel has both rhythm and proof. Give the source or sample note in small type when the figure is a benchmark.

## Recipes

Each JSON block validates as scene JSON. The first two are scene objects for `scenes[]`; the third is a complete scene file showing the breath and the final drop. Replace example copy and values with real material before publishing.

### Recipe: rapid capability cut with transition

One live capability, one caption, two beats at 120 BPM. The frosted pane sweeps over a moving conic ring and a large word, so the claim and the evidence share the frame. Paste it into `scenes[]` after an earlier scene; if it becomes the opening scene, remove `transition` and use `animate` instead of `enter` for the caption.

```json
{
  "id": "cap-glass",
  "duration": 1.0,
  "transition": {"type": "push-left", "duration": 0.25, "ease": "in-out-cubic"},
  "background": {"type": "linear", "angle": 120, "stops": ["#12203a", "#3a1230"]},
  "energy": 1.0,
  "layers": [
    {"type": "rect", "x": 960, "y": 540, "w": 900, "h": 900, "radius": 450, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "opacity": 0.6, "blend": "screen", "blur": 20, "animate": {"rotate": [[0, 0], [1.0, 90, "linear"]]}},
    {"type": "text", "text": "GLASS", "font": "flex", "weight": 900, "width": 112, "size": 240, "color": "#f4efe6", "x": 960, "y": 540, "enter": {"type": "rise", "by": "char", "stagger": 0.02, "duration": 0.2}},
    {"type": "rect", "x": 960, "y": 540, "w": 0, "h": 360, "radius": 44, "backdropBlur": 34, "fill": "#ffffff1f", "stroke": "#ffffff55", "strokeWidth": 2, "shadow": {"blur": 56, "x": 0, "y": 24, "color": "#00000080"}, "animate": {"w": [[0.15, 0], [0.55, 1420, "out-expo"]]}, "sound": {"type": "shimmer", "at": 0.15, "volume": 0.6}},
    {"type": "text", "text": "FROSTED GLASS", "font": "flex", "weight": 800, "size": 50, "color": "#f4efe6", "anchor": "left", "x": 140, "y": 900, "enter": {"type": "fade", "duration": 0.12}}
  ]
}
```

Direction notes: keep the transition at or under 0.3 s so the cut completes inside the first beat. The caption sits inside the 5 % margin and stays readable as a still. If the caption text is longer, give it more time or shorten it rather than shrinking it below 45 px.

### Recipe: beat-locked number punch

Three beats at 120 BPM. The count runs from `0.1` s to `1.0` s, lands on beat two, and holds for the last 0.5 s before the cut. The punch pulse is gated behind `minEnergy` so it fires only in the loud section.

```json
{
  "id": "number-punch",
  "duration": 1.5,
  "transition": {"type": "wipe-left", "duration": 0.25, "ease": "in-out-cubic"},
  "background": {"type": "radial", "x": 0.5, "y": 0.42, "r": 0.82, "stops": [[0, "#16213a"], [1, "#07090d"]]},
  "energy": [[0, 0.85], [0.9, 1.0], [1.4, 0.85]],
  "layers": [
    {"type": "text", "text": "SAME SCENE / MEDIAN", "font": "mono-bold", "size": 44, "color": "#8b97ad", "anchor": "left", "x": 140, "y": 150, "letterSpacing": 0.02},
    {"type": "text", "text": "{value}x", "font": "flex", "weight": 900, "width": 112, "size": 300, "color": "#f4efe6", "anchor": "left", "x": 140, "y": 470, "decimals": 1, "tabular": true, "motionBlur": 0, "animate": {"value": [[0.1, 0], [1.0, 10.7, "out-cubic"]]}, "onBeat": {"scale": 0.025, "glow": 0.22, "minEnergy": 0.55, "power": 1.5}, "sound": {"type": "impact", "at": 1.0, "volume": 0.85}},
    {"type": "rect", "x": 140, "y": 650, "w": 0, "h": 10, "radius": 5, "anchor": "left", "fill": "#ff5a36", "animate": {"w": [[0.2, 0], [0.9, 520, "out-expo"]]}, "onBeat": {"scale": 0.04, "minEnergy": 0.6, "power": 1.6}},
    {"type": "text", "text": "FASTER RESTORES", "font": "flex", "weight": 800, "size": 64, "color": "#f4efe6", "anchor": "left", "x": 140, "y": 740, "enter": {"type": "rise", "by": "word", "stagger": 0.05, "duration": 0.25}}
  ]
}
```

Direction notes: the label and unit stay short so the viewer reads the figure in the 0.5 s hold. Finish the count at least 0.35 s before the cut; if the reel uses 132 BPM, place the count end on the nearest beat multiple and leave the same hold. Use one accent rule or one glow, not both, on the number.

### Recipe: tension dip to finale drop

The complete file below sets an `epic` score at 120 BPM. The `breath` scene is exactly one beat of near-silence with a single shrinking mark. The `finale` enters with a hard cut on the next downbeat, the title is already present on frame 0 of the cut and lands with an impact, and the closing line holds for the rest of the card. Put this after your montage scenes and match the top-level palette and sound to the earlier scenes.

```json
{
  "size": [1920, 1080],
  "fps": 60,
  "background": "#07090d",
  "colors": {"ink": "#07090d", "paper": "#f4efe6", "hot": "#ff5a36", "dim": "#8b97ad"},
  "sound": {
    "music": "epic",
    "tempo": 120,
    "key": "D minor",
    "motif": [0, 3, 7, 5],
    "drums": 1.0,
    "bass": 1.0,
    "lead": 0.9,
    "fx": 1.0,
    "reverb": 1.2
  },
  "post": {"vignette": 0.24, "grain": 4, "grade": {"contrast": 1.06, "saturation": 1.05, "temperature": -0.03}},
  "scenes": [
    {
      "id": "breath",
      "duration": 0.5,
      "background": "#07090d",
      "energy": 0.06,
      "layers": [
        {"type": "rect", "x": 960, "y": 540, "w": 6, "h": 120, "radius": 3, "fill": "#f4efe6", "opacity": 0.55, "animate": {"h": [[0, 120], [0.5, 36, "out-cubic"]], "opacity": [[0, 0.55], [0.5, 0.22]]}}
      ]
    },
    {
      "id": "finale",
      "duration": 3.0,
      "transition": {"type": "cut"},
      "background": {"type": "radial", "x": 0.5, "y": 0.45, "r": 0.8, "stops": [[0, "#1a2234"], [1, "#07090d"]]},
      "energy": [[0, 1.0], [2.2, 0.9], [2.9, 0.78]],
      "layers": [
        {"type": "rect", "x": 960, "y": 520, "w": 780, "h": 780, "radius": 390, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "opacity": 0.34, "blend": "screen", "blur": 28, "animate": {"rotate": [[0, 0], [3.0, 90, "linear"]]}},
        {"type": "text", "text": "ARTERIA", "font": "flex", "weight": 900, "width": 116, "size": 240, "fitWidth": 1500, "letterSpacing": -0.02, "color": "#f4efe6", "x": 960, "y": 500, "shadow": {"blur": 48, "x": 0, "y": 20, "color": "#000000a8"}, "animate": {"scale": [[0, 1.18], [0.28, 1, "out-expo"]]}, "onBeat": {"scale": 0.022, "glow": 0.2, "minEnergy": 0.55, "power": 1.5}, "sound": {"type": "impact", "at": 0.0, "volume": 0.9}},
        {"type": "text", "text": "MOTION GRAPHICS FROM ONE JSON FILE", "font": "mono-bold", "size": 46, "color": "#8b97ad", "x": 960, "y": 690, "start": 0.35, "enter": {"type": "fade", "duration": 0.3}, "sound": {"type": "chime", "at": 0.1, "volume": 0.55}}
      ]
    }
  ]
}
```

Direction notes: the breath uses no text and almost no light so the drop feels sudden. The title is visible from the first frame of the finale and slams from `scale` 1.18 to 1 in 0.28 s. The closing line stays up for about 2.6 s with the whole card held for 1.5 s or more after its entrance. Set the `tempo` to 132 and adjust scene lengths to beat multiples if the rest of the reel uses 132 BPM.

## Review discipline

Run the full review loop before exporting; trailers hide mistakes until they are on a big screen.

1. **Check.** `arteria check scene.json` reports 0 errors and 0 warnings. Fix every error and warning; keep `"check": false` only for layers deliberately clipped or covered.
2. **Sound.** `arteria sound scene.json -o sound.wav` and read the cue list. The energy should rise through the establishing beats and montage, dip audibly for the 0.3 to 0.5 s breath, and hit a crisp peak on the final title impact. Confirm the breath is quiet and the finale impact lands on the downbeat. Listen for cues that double up or smear across cuts.
3. **Sheet.** `arteria sheet scene.json -o sheet.png --count 16` and open the image. Every beat must read as a still: short captions legible, numbers crisp, the live feature visible behind the claim, no frame where a transition is half covered or a caption is cut. If a beat does not read as a still, simplify or hold it longer.
4. **Frames.** `arteria frame scene.json --at 1.2 -o f.png` for the middle of every rapid cut, the number landing, and the first frame of the finale. Check that frame 0 of the film has a hook and frame 0 of the drop shows the title.
5. **Boxes.** `arteria boxes scene.json --at 1.0` when captions or numbers sit near an edge or need alignment across cuts.
6. **Render.** `arteria render scene.json -o reel.mp4`, or `--format webm` or `--format png` when needed. Check loudness with `ffmpeg -i reel.mp4 -af volumedetect -f null -` (peak roughly -6 to -1 dB) and, for social delivery, `ebur128=peak=true` (around -14 LUFS, true peak at most -1 dB).

## Trailer checklist

- [ ] Every caption has its feature running live in the same frame, not a separate list or static card.
- [ ] Frame 0 already shows the hook, and something large moves within the first 0.5 s.
- [ ] The arc has establishing beats of 2.0 to 2.5 s, a montage of 0.8 to 1.4 s cuts, a 0.3 to 0.5 s quiet breath, then the final title impact.
- [ ] Cuts, counter landings and reveals sit on beats or bars at 120 to 132 BPM in `epic` or `club`.
- [ ] Every number punch uses `flex` at weight 900, `"tabular": true`, `"motionBlur": 0`, the right `decimals`, and a two-to-four-word unit.
- [ ] The breath is audible and visual: low energy, minimal motion and almost no light before the drop.
- [ ] The final title lands on the downbeat after the breath and the end card holds at least 1.5 s.
- [ ] `arteria check` reports 0 errors and 0 warnings; `arteria sound` shows a clear energy rise, breath dip and crisp peak.
- [ ] `arteria sheet` and full frames at tricky moments have been opened and reviewed.
- [ ] Every value, caption and link is real and attributable; a fresh reviewer finds nothing that blocks publishing.
