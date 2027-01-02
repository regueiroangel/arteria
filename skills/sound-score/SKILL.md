---
name: sound-score
description: Score and sound-design an Arteria film with the built-in procedural music: shape moods (warm, epic, club, ambient), tempo, key and motif, mix per bus, draw scene energy curves, place layer-relative cues, duck external voiceover, and drive layers with onBeat and beat, bar, hit and energy formulas. Use when a film needs music, effects, cue placement, loudness checks or visuals that move to the beat.
---

# Scoring and reactive sound

Arteria synthesises its own music and effects inside the engine. No samples and no extra files are needed. Everything sits in the same JSON scene file as the picture, so moving a cut moves its music, and a beat can drive layers and formulas directly. The complete field reference is [SKILL.md](../../SKILL.md).

Use this skill with [film-director](../film-director/SKILL.md) for the arc, [product-launch](../product-launch/SKILL.md) for voiceover-driven launches, and [kinetic-type](../kinetic-type/SKILL.md) for on-beat type.

## One object turns on the score

Put `sound` at the top of the scene file. It can be a plain mood string (`"warm"`, `"epic"`, `"club"`, `"ambient"`, `"none"`) or an object with mood, tempo, key, motif, mix and effects settings.

```json
{
  "sound": {
    "music": "club",
    "tempo": 120,
    "key": "d minor",
    "motif": [0, 3, 7, 5],
    "drums": 1.15,
    "bass": 1.05,
    "lead": 0.9,
    "fx": 0.85,
    "reverb": 0.7
  }
}
```

With no `sound` and no cues, the file is silent. Setting `"sound": "none"` keeps effects alive while silencing the band. `arteria check` prints a summary such as `sound: club, 120 beats a minute, D minor, 9 effects (3 asked for, 6 from movements)`.

## Pick a mood from the world

Choose the mood to fit the film's visual world and subject, not by habit.

| Mood | Default mode | Character | Fits | Starting bus balance |
|---|---|---|---|---|
| `warm` | major | Calm, human, rounded | `liquid`, `editorial`, product stories, explainers | `drums: 0.6, bass: 0.8, lead: 0.9, fx: 0.7, reverb: 1.0` |
| `epic` | minor | Wide, cinematic, rising | Trailers, big claims, launch reveals | `drums: 1.0, bass: 1.0, lead: 0.9, fx: 1.0, reverb: 1.3` |
| `club` | minor | Tight, fast, punchy | `signal`, `kinetic`, feature drops, social cuts | `drums: 1.15, bass: 1.05, lead: 0.9, fx: 0.85, reverb: 0.7` |
| `ambient` | minor | Spacious, patient, glowing | Data stories, showcases, contemplative openers | `drums: 0.5, bass: 0.85, lead: 1.0, fx: 0.9, reverb: 1.15` |
| `none` | — | No band; effects still play | Effects-only hits, externally scored films | — |

```json
{"music": "ambient", "tempo": 72, "key": "D minor", "motif": ["D4", "A4", "F4", "E4"], "drums": 0.55, "bass": 0.85, "lead": 1.0, "fx": 0.9, "reverb": 1.15}
```

The band follows the cuts: scene boundaries are downbeats.

## Tempo, key and motif

- **`tempo`:** beats per minute from 50 to 200. Leave it out and the piece chooses a tempo and bends slightly so every cut falls on a beat. Set it when you want exact beat math for entrances: 120 BPM gives a beat of 0.5 s and a bar of 2.0 s; 150 BPM gives a beat of 0.4 s.
- **`key`:** case-insensitive, such as `"D minor"`, `"F# major"` or `"C"`. A tonic alone keeps the mode that comes with the mood: major for `warm`, minor for `epic`, `club` and `ambient`.
- **`motif`:** up to 64 semitone steps as whole numbers from -48 to 48 relative to the tonic (`[0, 3, 7, 5]`), or absolute note names (`["D4", "A4", "F4", "E4"]`). The band weaves it through melody and bells. Reuse one motif across the film so the score feels like a single piece.

```json
{"music": "epic", "tempo": 100, "key": "F# minor", "motif": [0, -4, 3, 7, 5, 0]}
```

## Mixing

- **Per-bus levels:** `drums`, `bass`, `music`, `lead`, `fx`, `reverb`, each from 0 to 2; 1 is the balanced mix.
- **Master levels:** `volume` for the whole mix, plus `musicVolume` and `effectsVolume`, each from 0 to 4.
- **`effects`:** `"auto"` (default) lets movements, counters, particles and transitions bring sounds of their own; `"own"` plays only the cues you asked for.

The `music` field carries the mood name (`"warm"`, `"epic"`, `"club"`, `"ambient"`, `"none"`). A number from 0 to 2 on `music` sets the music bus mix instead, so in practice keep the mood string on `music` and balance the band through the bus fields and `musicVolume` / `effectsVolume`.

Useful starting points:

```json
{"music": "club", "tempo": 120, "drums": 1.2, "bass": 1.05, "lead": 0.85, "fx": 0.8, "reverb": 0.65, "effectsVolume": 0.9}
```

```json
{"music": "warm", "tempo": 96, "key": "f major", "drums": 0.55, "bass": 0.85, "lead": 0.95, "fx": 0.7, "reverb": 1.1, "volume": 0.95}
```

Finished music is normalised to about -14 LUFS with a limiter that keeps peaks under its ceiling; effects-only files keep their own level. For external tracks and finished renders, verify with ffmpeg:

```sh
ffmpeg -i out.mp4 -af volumedetect -f null - 2>&1 | tail -n 12     # peak between -6 and -1 dB
ffmpeg -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 20 # social: about -14 LUFS, true peak <= -1 dB
```

## Shape the arc with energy curves

Every scene takes `energy`: a number from 0 to 1, or a list of `[seconds, amount]` in order from 0 to 1 within the scene. It controls how much of the band plays in that scene. Scenes that leave it out open around half of the band, grow, and finish near full. Scene boundaries are downbeats.

Energy is also exposed to formulas as the `energy` variable, and `onBeat` uses a `minEnergy` gate. Use it to shape a real arc:

| Scene role | Energy idea |
|---|---|
| Quiet opening or problem | `0.3` to `0.4` steady, or `[[0, 0.3], [1.5, 0.45]]` |
| Build or explanation | `[[0, 0.45], [1.3, 0.85], [2.0, 1.0]]` |
| Peak or reveal | `1.0`, easing to `[[0, 1.0], [2.4, 0.75]]` |
| Resolution or name | `[[0, 0.8], [1.6, 0.55]]` |

```json
{
  "id": "build",
  "duration": 3.2,
  "energy": [[0, 0.45], [1.3, 0.85], [2.0, 1.0]],
  "layers": [
    {"type": "rect", "x": 960, "y": 620, "w": 80, "h": 8, "radius": 4, "fill": "hot"}
  ]
}
```

Leave a thin band or silence before the loudest moment; contrast is what makes a drop land.

## Place effects as cues

Cue names are `none`, `impact`, `boom`, `whoosh`, `swish`, `riser`, `tick`, `click`, `pop`, `typing`, `counter`, `chime`, `shimmer`, `drop`, `splash`, `glitch`.

A cue is a name or an object:

```json
{"type": "impact", "at": 0.2, "duration": 0.5, "volume": 0.8, "pitch": 0, "pan": 0}
```

- `type`: one of the names above.
- `at`: seconds after the layer's `start`, or the scene's start. Omit it and the engine places the cue by kind: air sounds such as `whoosh` and `swish` sit during the movement, impacts such as `impact`, `boom` and `splash` at arrival, others at the start.
- `duration`: length in seconds, needed for `typing` and `counter` when they span a movement.
- `volume`: 0 to 4 (default 1); `pitch`: pitch shift, 0 unchanged; `pan`: -1 on the left to 1 on the right.
- `"note"` is allowed for comments.

Where cues live:

- **Top-level `sound`** is the score configuration above, not a cue.
- **Layer `sound`** takes one cue, an object or a list, relative to the layer's `start`. Giving a layer `sound` replaces its automatic cue; `"sound": "none"` silences it. `repeat` copies a layer's cues along with it.
- **Scene `sound`** gives cues relative to the scene start and replaces the automatic transition sound. Otherwise every transition except `cut` and `fade` gets a whoosh, and `cells` gets a glitch.

```json
{
  "type": "text",
  "text": "one cue, one beat",
  "font": "flex",
  "weight": 900,
  "size": 190,
  "color": "paper",
  "y": 540,
  "enter": {"type": "pop", "duration": 0.45},
  "sound": ["chime", {"type": "tick", "at": 0.55, "pan": 0.35, "volume": 0.7}]
}
```

```json
{
  "id": "cut",
  "duration": 2.4,
  "transition": {"type": "cells", "duration": 0.5},
  "sound": {"type": "glitch", "at": 0.0, "duration": 0.35, "volume": 0.9},
  "layers": [
    {"type": "text", "text": "Next", "font": "flex", "weight": 900, "size": 220, "color": "paper"}
  ]
}
```

Set `"effects": "own"` in the top-level `sound` object when you want full control and no automatic cues. Keep automatic effects for movement-driven films; switch to `own` when a voiceover needs clean air.

## Add recordings and duck under speech

The built-in band is not the only source. Add recordings such as voiceover, a music bed or clip audio under top-level `audio`:

```json
{
  "audio": [
    {"src": "vo/tagline.wav", "at": 3.2, "duration": 2.8, "volume": 1.0, "fadeIn": 0.08, "duck": true},
    {"src": "tracks/bed.wav", "at": 0, "duration": 7.4, "volume": 0.3, "fadeIn": 0.5, "fadeOut": 1.2}
  ]
}
```

Fields: `src` (relative to the scene file), `at` (start in the video), `from` (start inside the file), `duration`, `volume`, `fadeIn`, `fadeOut` and `duck`. `fadeOut` needs `duration` because it ends when the duration does. `volume` multiplies: 1 leaves the file unchanged, 2 is about 6 dB louder, 10 is the maximum.

`"duck": true` marks the track that leads. While it plays, the other `audio` tracks and the built-in score are compressed underneath it and return afterwards. Put it on every voiceover track, never on the music bed.

For an effects-only or externally scored film, set `"sound": "none"` (effects still play) or omit `sound` and let `audio` plus explicit cues carry it. Quiet files stay quiet, so measure the result and raise `volume` if needed.

## Drive the picture with the music

### `onBeat` on any layer

```json
{"scale": 0.05, "x": 0, "y": -12, "rotate": 0, "opacity": 0, "glow": 0, "minEnergy": 0, "power": 1}
```

On every beat the layer receives that much added on top of its own values: strongest when the beat falls and decaying until the next. `scale` is a fraction of its size (0.05 means +5 %), `x` and `y` are pixels, `rotate` is degrees, `opacity` and `glow` add to their current values. Nothing happens while the music's energy is below `minEnergy` (0 to 1); `power` above 1 makes the pulse die faster.

```json
{
  "type": "text",
  "text": "PULSE",
  "font": "flex",
  "weight": 900,
  "size": 240,
  "color": "paper",
  "y": 540,
  "onBeat": {"scale": 0.035, "glow": 0.3, "minEnergy": 0.45, "power": 1.4}
}
```

```json
{
  "type": "rect",
  "x": 960,
  "y": 760,
  "w": 70,
  "h": 70,
  "radius": 35,
  "fill": "hot",
  "onBeat": {"y": -24, "scale": 0.1, "rotate": 6, "minEnergy": 0.5}
}
```

### Beat values in formulas

With music playing (any mood except `none`), every formula on `points` and `pixels` starts with four extra values; they are 0 without music:

- `beat`: beats elapsed.
- `bar`: bars elapsed.
- `hit`: 1 when a beat falls, decaying until the next.
- `energy`: 0 to 1, how much of the band plays, from the scene's `energy` curve.

```json
{
  "type": "points",
  "count": 120000,
  "colors": ["#ff4d2e", "#38e8ff", "#f2f5ff"],
  "formula": [
    "a = u * tau * 6 + beat * 0.15",
    "rr = 220 + 70 * hit + 40 * energy",
    "x = rr * cos(a)",
    "y = rr * sin(a) * 0.55",
    "light = 0.2 + 0.8 * hit * (0.4 + 0.6 * energy)",
    "size = 2 + 4 * hit"
  ]
}
```

```json
{
  "type": "pixels",
  "every": 2,
  "formula": [
    "d = length(x, y) / 520",
    "ring = pulse(d - 0.72 - 0.06 * hit, 0.05)",
    "pulse_light = ring * (0.35 + 0.65 * hit) * (0.4 + 0.6 * energy)",
    "r = 0.05 + 0.95 * pulse_light",
    "g = 0.06 + 0.55 * pulse_light",
    "b = 0.09 + 0.45 * pulse_light",
    "a = sat(pulse_light * 1.4)"
  ]
}
```

Keep time and beat terms late in the formula so Arteria can hoist time-independent work. Use `every` and `skip` on `pixels` when most of the frame is empty.

## Complete scored scene file

```json
{
  "size": [1920, 1080],
  "fps": 60,
  "background": "ink",
  "colors": {"ink": "#090c12", "paper": "#f2f5ff", "hot": "#ff4d2e", "cyan": "#38e8ff", "dim": "#8b97ad"},
  "sound": {
    "music": "club",
    "tempo": 120,
    "key": "d minor",
    "motif": [0, 3, 7, 5],
    "drums": 1.1,
    "bass": 1.05,
    "lead": 0.9,
    "fx": 0.85,
    "reverb": 0.7,
    "effects": "auto"
  },
  "audio": [
    {"src": "vo/tagline.wav", "at": 3.0, "duration": 2.4, "volume": 1.0, "fadeIn": 0.06, "fadeOut": 0.1, "duck": true}
  ],
  "styles": {
    "kicker": {"type": "text", "font": "mono-bold", "size": 44, "color": "dim", "anchor": "left", "x": 140, "y": 160},
    "headline": {"type": "text", "font": "flex", "weight": 900, "size": 170, "fitWidth": 1640, "color": "paper", "letterSpacing": -0.02}
  },
  "scenes": [
    {
      "id": "quiet",
      "duration": 2.8,
      "energy": 0.35,
      "layers": [
        {"style": "kicker", "text": "01 / ONE JSON FILE", "enter": {"type": "fade", "duration": 0.3}},
        {"style": "headline", "text": ["Every sound is ", {"text": "in the scene", "color": "hot"}], "y": 540, "enter": {"type": "rise", "by": "word", "stagger": 0.06}}
      ]
    },
    {
      "id": "build",
      "duration": 3.2,
      "transition": {"type": "slide-left", "duration": 0.5},
      "energy": [[0, 0.45], [1.3, 0.85], [2.0, 1.0]],
      "layers": [
        {"style": "kicker", "text": "02 / THE BAND BUILDS", "enter": {"type": "fade", "duration": 0.3}},
        {
          "style": "headline",
          "text": "one cue, one beat",
          "y": 470,
          "enter": {"type": "pop", "duration": 0.45},
          "onBeat": {"scale": 0.025, "glow": 0.2, "minEnergy": 0.5, "power": 1.5},
          "sound": {"type": "impact", "at": 0.12, "volume": 0.8}
        },
        {
          "type": "points",
          "count": 90000,
          "colors": ["hot", "cyan", "paper"],
          "y": 720,
          "formula": [
            "a = u * tau * 4 + beat * 0.2",
            "rr = 150 + 50 * hit",
            "x = rr * cos(a)",
            "y = rr * sin(a) * 0.35",
            "light = 0.2 + 0.8 * hit * (0.4 + 0.6 * energy)",
            "size = 2 + 3 * hit"
          ]
        }
      ]
    },
    {
      "id": "release",
      "duration": 2.4,
      "transition": {"type": "push-up", "duration": 0.5},
      "energy": [[0, 0.95], [1.6, 1.0], [2.2, 0.65]],
      "layers": [
        {"style": "kicker", "text": "03 / AND THE PICTURE MOVES", "start": 0.2, "enter": {"type": "fade", "duration": 0.3}},
        {
          "style": "headline",
          "text": "made of math",
          "y": 420,
          "enter": {"type": "rise", "by": "word", "stagger": 0.05},
          "sound": {"type": "chime", "at": 0.35, "volume": 0.7, "pan": -0.2}
        },
        {
          "type": "rect",
          "x": 960,
          "y": 660,
          "w": 620,
          "h": 12,
          "radius": 6,
          "fill": "cyan",
          "animate": {"w": [[0.2, 0], [1.1, 1240, "out-expo"]]},
          "onBeat": {"scale": 0.04, "minEnergy": 0.6}
        }
      ]
    }
  ]
}
```

## Review workflow

1. **Check.** `arteria check scene.json` reports 0 errors and 0 warnings; read the one-line sound summary for mood, tempo, key and cue counts.
2. **Hear it alone.** `arteria sound scene.json -o sound.wav` prints the cue list with time, name, volume and source (asked for, from movement, or transition). Catch cues that fire twice, land early or fight the voice.
3. **React.** Adjust `energy` curves, layer `sound` cues, `onBeat` gates and bus levels. For voiceover, confirm `"duck": true` and enough space around the speech.
4. **Render and measure.** `arteria render scene.json -o out.mp4`, then run `volumedetect` (peak around -6 to -1 dB) and `ebur128=peak=true` (about -14 LUFS, true peak at most -1 dB for social). Adjust `audio.volume` or `sound.volume` if the result is quiet or hot.
5. **Final eye and ear pass.** Watch the finished MP4 or compare its frames against the cue list. Every important visual arrival should have a sound, and every loud sound should have a picture reason.

## Before delivery

- [ ] Mood, tempo, key and motif are explicit and fit the film's world, and match the summary printed by `check`.
- [ ] Per-scene `energy` curves build and release across the film; there is no flat wall of 1.0.
- [ ] The cue list from `arteria sound` is intentional; `"sound": "none"` silences layers that should stay quiet; `"effects": "own"` is set if automatic cues clutter a voiceover.
- [ ] Voiceover tracks use `"duck": true`; the music bed does not.
- [ ] Any `onBeat` pulse respects `minEnergy` and does not make text unreadable; counters and small text stay steady.
- [ ] Formulas only rely on `beat`, `bar`, `hit` and `energy` where music is playing; the values are 0 otherwise.
- [ ] Final render loudness is measured with `volumedetect` or `ebur128`, with no clipping.
