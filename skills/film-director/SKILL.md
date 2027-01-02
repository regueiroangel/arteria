---
name: film-director
description: Direct a complete motion film in Arteria from one JSON scene file: shape a narrative arc and scene rhythm, keep one visual world, carry motion across cuts, discipline the camera, and run the check, sheet, frame, sound and render review loop. Use when directing an end-to-end film, treatment, storyboard, edit review or delivery in Arteria.
---

# Directing a film in Arteria

A film here is one JSON file that draws to frames on the CPU and encodes with ffmpeg. No browser and no GPU are involved. That makes each frame cheap enough to look at, so direction is mostly a loop: decide the next beat, write it as data, look at the result, cut what does not help.

The complete field reference is [SKILL.md](../../SKILL.md). This skill covers how to shape a whole piece; use it together with [product-launch](../product-launch/SKILL.md), [shot-book](../shot-book/SKILL.md), [motion-feel](../motion-feel/SKILL.md), [art-direction](../art-direction/SKILL.md), [kinetic-type](../kinetic-type/SKILL.md) and [sound-score](../sound-score/SKILL.md).

## Decide before you write JSON

Settle four things first:

1. **The point.** One sentence a viewer should be able to repeat after watching. If a scene does not serve that sentence, it is decoration.
2. **The carrier.** One object, shape, line or phrase that can move through several scenes. A drop that turns into a play button, a cursor that becomes a chart, a word that changes weight. Carrying something across a cut makes separate scenes read as one film.
3. **The length.** 10 to 15 seconds for a single idea, 20 to 45 seconds for a product. Write the time budget before writing layers.
4. **The world.** Palette, type roles, background treatment, light direction, finish and sound mood. Set these at the top of the file and reuse them everywhere.

## Build a simple arc

Every scene should answer the question the previous scene leaves open. Use scene ids that name the beat (`question`, `turn`, `proof`, `name`) rather than feature names. Write plain lines, one headline at a time, and keep the type system identical across scenes.

```json
{
  "size": [1920, 1080],
  "fps": 60,
  "background": "ink",
  "colors": {"ink": "#0b0d12", "paper": "#f4efe6", "hot": "#ff5a36", "dim": "#8b97ad"},
  "styles": {
    "headline": {"type": "text", "font": "flex", "weight": 900, "size": 150, "letterSpacing": -0.02, "fitWidth": 1640},
    "kicker": {"type": "text", "font": "mono-bold", "size": 42, "color": "dim", "anchor": "left", "x": 140, "y": 150}
  },
  "sound": {"music": "club", "tempo": 120, "key": "d minor", "motif": [0, 3, 7, 5]},
  "scenes": [
    {
      "id": "question",
      "duration": 2.2,
      "layers": [
        {"style": "kicker", "text": "01 / THE PROBLEM"},
        {"style": "headline", "text": ["Backups nobody can ", {"text": "read", "color": "hot"}], "y": 540, "enter": {"type": "rise", "by": "word", "stagger": 0.06, "duration": 0.5}}
      ]
    },
    {
      "id": "turn",
      "duration": 2.4,
      "transition": {"type": "push-left", "duration": 0.5, "ease": "in-out-cubic"},
      "energy": [[0, 0.65], [1.2, 1.0]],
      "layers": [
        {"style": "kicker", "text": "02 / THE FIX"},
        {"style": "headline", "text": ["Restore the whole machine in ", {"text": "9 s", "color": "hot"}], "y": 540, "enter": {"type": "rise", "by": "word", "stagger": 0.06, "duration": 0.5}}
      ]
    }
  ]
}
```

The accent colour marks the same idea in both scenes. Keep it that way. If a colour does not carry a meaning, it belongs in the neutral range.

## Rhythm: give each beat one job

A visual beat is any clear change: a line arriving, a cut, a number landing, a shape moving to a new position. At 120 BPM one beat is 0.5 s and one bar is 2.0 s. Scene boundaries become downbeats in the built-in score, so scene lengths should sit on musical boundaries when you set a tempo.

Keep most scenes between 0.8 and 2.2 seconds. Inside a two-second scene, aim for a change every 0.4 to 0.8 seconds using `start` offsets rather than extra cuts. The exception is a deliberate hold on a hero object; give it ambient motion and do not let it sit unchanged for more than 3.5 seconds.

```json
{
  "id": "proof",
  "duration": 1.6,
  "energy": [[0, 0.55], [0.8, 0.95]],
  "transition": {"type": "wipe-left", "duration": 0.4},
  "layers": [
    {"type": "rect", "x": 960, "y": 640, "w": 120, "h": 12, "radius": 6, "fill": "hot", "animate": {"w": [[0.1, 0], [0.7, 900, "out-expo"]]}},
    {"type": "text", "text": "9 s", "font": "flex", "weight": 900, "size": 340, "color": "paper", "y": 460, "enter": {"type": "pop", "duration": 0.4}}
  ]
}
```

Vary the size of beats: not every line needs to be a giant title, and not every scene needs a cut. A small rule drawing under a line can be the beat that holds attention while a bigger change builds.

## One world, one finish

Define the palette once under `colors`, the type system once under `styles`, the finish once under top-level `post`, and a consistent light direction for shadows and glows. Do not introduce a new accent per scene.

```json
{
  "colors": {"ink": "#0b0d12", "paper": "#f4efe6", "hot": "#ff5a36", "dim": "#8b97ad"},
  "post": {
    "vignette": 0.25,
    "grain": 4,
    "grade": {"contrast": 1.06, "saturation": 1.05, "temperature": -0.04, "tint": 0.02}
  },
  "styles": {
    "title": {
      "type": "text",
      "font": "flex",
      "weight": 900,
      "size": 150,
      "color": "paper",
      "letterSpacing": -0.02,
      "shadow": {"blur": 36, "x": 0, "y": 14, "grow": 0, "color": "#000000a0"}
    }
  }
}
```

`post.grade` accepts `exposure`, `contrast`, `saturation`, `temperature`, `tint` and `gamma`, and all six can move under `post.animate`. Pick one background treatment: a flat colour, or a `linear`, `radial` or `conic` gradient that repeats across the film.

## Carry motion across cuts

A continuous move inside one scene usually beats a slide show of cuts. When you do cut, choose a directional transition whose vector matches where the subject is already travelling: `push-left/right/up/down`, `slide-*`, `wipe-*`, `iris`, `slant-*`, `blinds-*`, `cells`.

`push-up` comes from below. `wipe-left` uncovers from the right edge towards the left. Name the vector in your shot notes before picking the transition. If the subject crosses the cut, match its position, scale and speed on both sides.

```json
{
  "id": "travel",
  "duration": 3.0,
  "camera": {
    "perspective": 1100,
    "animate": {
      "z": [[0, 0], [3.0, 200, "in-out-cubic"]],
      "rotateY": [[0, -14], [3.0, 10, "in-out-cubic"]]
    }
  },
  "layers": [
    {
      "type": "rect",
      "x": 960,
      "y": 540,
      "w": 420,
      "h": 420,
      "radius": 104,
      "fill": {"type": "conic", "cx": 0.5, "cy": 0.5, "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2b4bff", "#ff5a36"]},
      "animate": {"rotate": [[0, 0], [3.0, 90, "linear"]]}
    }
  ]
}
```

When a scene can hold a whole sequence, let it. A group or a single scene with animated layers can carry an object from one idea to the next without a cut, which is often the strongest join available.

## Keep camera moves calm

One camera move per scene. Usually that is a slow push-in (`camera.z` rising 120 to 200 pixels over two to four seconds) or a gentle orbital drift (`rotateY` changing by a few degrees). Keep `perspective` between 900 and 1400 so the image reads photographic. Do not alternate zooms or snap the camera on beats.

If the camera direction changes across a cut, make it a deliberate cut on the beat rather than a whip transition. Match transition direction to the camera drift when both are present.

## Keep the frame alive

Nothing should sit completely still. Even a held subject can drift slowly, breathe on the beat, or carry a soft wiggle. Use loops for continuous motion and `onBeat` for pulses that belong to the score.

```json
{
  "type": "group",
  "pivot": [960, 540],
  "layers": [
    {"type": "rect", "x": 960, "y": 540, "w": 620, "h": 360, "radius": 36, "fill": "hot", "shadow": {"blur": 60, "x": 0, "y": 28, "color": "#00000099"}}
  ],
  "animate": {
    "scale": {"keys": [[0, 1], [3.0, 1.045]], "loop": "pingpong"},
    "y": {"keys": [[0, 0], [2.4, -16]], "loop": "pingpong", "wiggle": [3, 0.5]}
  }
}
```

Movements of 0.3 to 0.8 seconds read as quick and clear. Start the next movement before the previous one has fully stopped. Use `out-expo` or `out-cubic` for arrivals, `in-cubic` for exits, `in-out-expo` for travel, and `out-back` or `spring` for small playful overshoot. Reserve `linear` for steady drifts, rotations and loops. More detail is in [motion-feel](../motion-feel/SKILL.md).

## Make type an event

A line should arrive with intention, not just fade. The variable `flex` font can change `weight` and `width` while it enters; per-letter animation can offset characters; masks can wipe a line into view. Use heavier weight and tighter tracking for titles, and lighter weight with more tracking for supporting lines. Full recipes are in [kinetic-type](../kinetic-type/SKILL.md).

```json
{
  "type": "text",
  "text": "ASCEND",
  "font": "flex",
  "weight": 900,
  "width": 64,
  "size": 280,
  "color": "paper",
  "letterSpacing": 0.02,
  "shadow": {"blur": 44, "x": 0, "y": 18, "grow": 0, "color": "#000000b0"},
  "enter": {"type": "rise", "by": "char", "stagger": 0.04, "duration": 0.55},
  "animate": {
    "weight": [[0, 200], [0.8, 900, "out-cubic"]],
    "width": [[0, 62], [1.2, 118, "out-expo"]],
    "letterSpacing": [[0, 0.08], [1.0, -0.02, "out-cubic"]]
  }
}
```

## Show the real product

For a product film, real screenshots and clips carry more trust than drawn interface shapes. Frame media with `radius` and a soft `shadow`, keep it the largest and sharpest object in the frame, and move it with a camera push or a subtle 3D turn on a group. Put speech under `audio` with `"duck": true`, since a clip's own sound is not used by the video layer.

```json
{
  "type": "group",
  "pivot": [960, 540],
  "rotateY": -10,
  "rotateX": 4,
  "animate": {"rotateY": [[0, -14], [2.2, -6, "in-out-cubic"]]},
  "layers": [
    {
      "type": "image",
      "src": "media/app.png",
      "x": 960,
      "y": 540,
      "w": 1160,
      "radius": 28,
      "fit": "cover",
      "shadow": {"blur": 70, "x": 0, "y": 34, "grow": 0, "color": "#000000b0"}
    }
  ]
}
```

## Keep each beat readable

One headline, one hero object and at most one supporting label per beat. Leave 5 % of the frame free at every edge, align to a few shared `x` positions, and keep titles at 90 px or larger and readable labels at 45 px or larger at 1920x1080. Inside a scaled group, multiply the size by `1 / group.scale`.

Allow about 0.4 seconds plus one second for every 17 letters of a line after it arrives. If something is deliberately clipped or sits under another layer, set `"check": false` on that layer only, so warnings keep their meaning elsewhere. Use `arteria boxes scene.json --at 1.2` to see every visible box in pixels and line up shared edges.

## Let sound shape the arc

Put `sound` at the top of the file so cuts land on beats and transitions have sound. Shape intensity with each scene's `energy` curve. Place layer-relative cues on key arrivals, gate beat pulses with `onBeat.minEnergy`, and drive formula layers with `beat`, `bar`, `hit` and `energy`.

```json
{
  "sound": {
    "music": "club",
    "tempo": 120,
    "key": "d minor",
    "motif": [0, 3, 7, 5],
    "drums": 1.1,
    "bass": 1.05,
    "lead": 0.9,
    "fx": 0.85,
    "reverb": 0.7
  },
  "scenes": [
    {
      "id": "pulse",
      "duration": 2.4,
      "energy": [[0, 0.4], [1.2, 0.9], [2.2, 1.0]],
      "layers": [
        {
          "type": "text",
          "text": "Pulse",
          "font": "flex",
          "weight": 900,
          "size": 220,
          "color": "paper",
          "onBeat": {"scale": 0.04, "glow": 0.3, "minEnergy": 0.4, "power": 1.4},
          "sound": {"type": "impact", "at": 0.12, "volume": 0.8}
        },
        {
          "type": "points",
          "count": 60000,
          "colors": ["#ff5a36", "#ffd166", "#fff3ea"],
          "formula": [
            "a = u * tau * 3 + beat * 0.3",
            "rr = 240 + 70 * hit",
            "x = rr * cos(a)",
            "y = rr * sin(a) * 0.42",
            "light = 0.25 + 0.75 * hit * (0.4 + 0.6 * energy)",
            "size = 2 + 3 * hit"
          ]
        }
      ]
    }
  ]
}
```

Hear the score alone with `arteria sound scene.json -o sound.wav`; it prints every cue with its time and source. More sound detail is in [sound-score](../sound-score/SKILL.md).

## The review loop

Run this loop continuously, not only at the end:

1. **Check.** `arteria check scene.json` lists errors with the exact field, then warnings about text leaving the frame, sitting at an edge, sitting under a rect, picture or clip, being too small for a phone, or disappearing too soon. Fix every error and every warning. Use `"check": false` only on layers that are intentionally clipped or covered.
2. **Sheet.** `arteria sheet scene.json -o sheet.png --count 12` and open the image. Look at every beat and transition midpoint in one view.
3. **Frames.** `arteria frame scene.json --at 2.8 -o f.png` for any moment that looks questionable, especially mid-movement rather than only settled states.
4. **Boxes.** `arteria boxes scene.json --at 1.2` when alignment is in doubt.
5. **Sound.** `arteria sound scene.json -o sound.wav` and read the cue list. Adjust `energy` curves, layer cues, beat gates and bus levels.
6. **Render.** `arteria render scene.json -o film.mp4`. Use `--format webm` or `--format png` when needed. For a master, `--crf 16`; default `--crf 20` is suitable for mostly flat graphics. Check loudness with `ffmpeg -i film.mp4 -af volumedetect -f null -` (peak roughly -6 to -1 dB) and, for social delivery, `ebur128=peak=true` (around -14 LUFS, true peak at most -1 dB).
7. **Fresh eyes.** Before delivery, show the contact sheet and full frames to someone who has not seen your explanation, or open them yourself after a break. Ask only whether anything would stop this from being published. Fix and repeat until a reviewer finds nothing blocking.

## Review checklist

- [ ] Frame 0 already shows the subject and says what the film is.
- [ ] Something moves within the first half second, and there is a new visual beat every 0.8 to 2.2 seconds or a deliberate hold with ambient life.
- [ ] One story and one carried object, not a list of disconnected feature slides.
- [ ] One palette, one accent meaning, one type system, one light direction, one finish.
- [ ] Every cut direction matches the motion on screen.
- [ ] Titles are at least 90 px and labels at least 45 px at 1080p, inside 5 % margins, with enough time to read.
- [ ] Product visuals are real files, and every number or claim is measured and attributable.
- [ ] `arteria check scene.json` reports 0 errors and 0 warnings, with `"check": false` used only deliberately.
- [ ] The contact sheet and full-size frames at tricky moments have been opened and reviewed.
- [ ] Sound cues and energy curves match the picture, and loudness has been measured.
- [ ] The last scene holds about 1.5 seconds with the name, one plain line and a live link or clear next step.
- [ ] A fresh reviewer has seen the frames without explanation and found nothing that blocks publishing.
