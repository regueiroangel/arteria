---
name: product-launch
description: Make a short product or feature film in Arteria with real assets and factual copy: plan a shot table first, open on the product from frame 0, scaffold from arteria new, polish the generated scene, deliver 16:9, 9:16 and 1:1 cuts, and verify before export. Use for launch films, feature announcements, product promos or social cutdowns rendered from JSON to MP4, WebM or PNG.
---

# Product and feature films

A short product film has one job: show what the thing is, prove it works, and give the viewer a clear next step. In Arteria that is one JSON scene file with built-in music and optional voiceover, rendered directly to MP4, WebM or a PNG sequence.

The complete field reference is [SKILL.md](../../SKILL.md). Pair this skill with [film-director](../film-director/SKILL.md) for the overall arc, [art-direction](../art-direction/SKILL.md) for palette and type, [shot-book](../shot-book/SKILL.md) for compositions, and [sound-score](../sound-score/SKILL.md) for music and cues.

## Use only real material

Every word and figure on screen must come from a real source: the product brief, documentation, the repository, a measured benchmark, a real URL, and genuine screenshots or screen recordings. Do not draw a fake interface, invent a metric, write a testimonial, or animate to a number you cannot source.

- Every number must be measured and attributable. If a figure is missing, ask for it or leave it out.
- Every `image` and `video` layer needs a real file under `media/` or beside the scene. Use `fit: "cover"` with a sensible `focus`, or `fit: "contain"`, rather than stretching.
- Every link must be live and spelled correctly.
- Charts and counters must plot or count real data.
- A screen recording's sound is not used by a `video` layer. Add the file under top-level `audio` if the clip audio matters.

## Write the shot table before authoring

Before writing or editing JSON, make a small table with one row per beat. Fill the exact copy from real sources. If you cannot fill a row truthfully, that row is not ready.

| Time | Beat | Hero visual | Exact on-screen copy | Transition | Energy |
|---|---|---|---|---|---|
| 0.0–2.6 s | Product opens | Real app screenshot tilting in, soft shadow | "Restores in 9 seconds" / kicker "TIDEPOOL" | first scene | 0.75 → 1.0 |
| 2.6–4.8 s | It works | Real screen capture of the restore flow | "One command. Whole machine back." | `push-left` 0.5 s | 0.9 → 1.0 |
| 4.8–7.0 s | Proof | Two metric cards from real numbers | "4.2x faster restores" / "1,250 teams onboard" | `wipe-left` 0.4 s | 0.7 → 0.95 |
| 7.0–9.5 s | Name and next step | Mark and real URL on brand colour | "Tidepool — tidepool.dev" | `fade` 0.5 s | 0.9 → 0.6 |

Ten to fifteen seconds fits one clear thought; twenty to forty seconds fits a fuller product story. Hold the final card for about 1.5 seconds.

## Open on the thing itself

Frame 0 is also the thumbnail. It should already show the product or its unmistakable mark, with the headline visible or moving into place. Avoid a logo sting, an abstract build-up, or a "coming soon" card.

A layer with `enter` is invisible at its `start`, so do not rely on `enter` if frame 0 must be populated. Use `animate` on scale, opacity or position instead, since those values exist from frame 0.

- 0.0–0.8 s: opening line and product name or mark.
- 0.8–2.0 s: what it does, shown on the real product.
- 2.0–3.0 s: the proof point or payoff.
- Moves arrive in 0.3 to 0.6 seconds with `out-expo` or `out-cubic`; cuts land on musical beats.

```json
{
  "id": "open",
  "duration": 2.6,
  "energy": [[0, 0.75], [1.0, 1.0], [2.4, 0.9]],
  "layers": [
    {
      "type": "image",
      "src": "media/app.png",
      "x": 960,
      "y": 380,
      "w": 1240,
      "radius": 28,
      "fit": "cover",
      "shadow": {"blur": 70, "x": 0, "y": 34, "color": "#000000b0"},
      "animate": {"y": [[0, 420], [0.6, 380, "out-expo"]], "scale": [[0, 0.94], [0.6, 1, "out-expo"]]}
    },
    {
      "type": "text",
      "text": ["Restores in ", {"text": "9 seconds", "color": "hot"}],
      "font": "flex",
      "weight": 900,
      "size": 128,
      "fitWidth": 1640,
      "color": "paper",
      "y": 900,
      "enter": {"type": "rise", "by": "word", "stagger": 0.05, "duration": 0.5}
    }
  ]
}
```

## Start from `arteria new`

`arteria new` writes a complete, valid scene with type, motion, layouts, transitions and music from a short brief. Starting there saves boilerplate and leaves you free to rebuild the scenes around your shot table.

Save the brief as JSON so the same copy can generate every aspect ratio:

```json
{
  "style": "signal",
  "name": "Tidepool",
  "line": "Backups that explain themselves and restore in seconds",
  "points": [
    "bolt: Restores a whole machine in under ten seconds",
    "lock: Encrypted on your laptop and in the cloud",
    "chart: Every backup told as one clear picture",
    "code: Works with the tools your team already uses"
  ],
  "figures": [
    "4.2x=faster restores",
    "1,250=teams onboard",
    "99.99%=measured uptime"
  ],
  "link": "tidepool.dev",
  "color": "#2b4bff",
  "aspect": "16:9"
}
```

```sh
arteria new --from brief.json --style signal --aspect 16:9 -o scene.json

arteria new --style liquid --name "Tidepool" \
  --line "Backups that explain themselves" \
  --point "bolt: Restores in seconds" --figure "4.2x=faster restores" \
  --link tidepool.dev --color "#2b4bff" --aspect 16:9 -o scene.json
```

The four whole-film style presets:

| `--style` | Look | Default music |
|---|---|---|
| `liquid` | Light page, one glossy drop that becomes shapes and glass. Calm. | `warm` |
| `signal` | Dark terminal, sharp type, dot-wave formulas, telemetry cards. Fast. | `club` |
| `editorial` | Warm paper, large magazine type, hairlines, numbered point cards. | `warm` |
| `kinetic` | Dark stage, large kinetic type snapping on the beat. | `club` |

Limits: `--name` is required and takes up to 32 letters; `--line` up to 80; `--point` up to 4 times, up to 64 letters each, with an optional icon from the 28 built-in shapes (`bolt heart star check play lock shield cloud search clock chat code up box file chart plus drop spark person globe key note leaf link terminal target undo`); `--figure` up to 3 times as `"value=label"` (value up to 10 characters, label up to 28); `--link` up to 48; `--color` a hex colour; `--aspect` one of `16:9` (1920x1080), `9:16` (1080x1920) or `1:1` (1080x1080). The generated file is an ordinary scene; edit anything.

## Polish the generated scene

The scaffold gives you a valid structure and timing. The published film comes from these edits:

1. **Rebuild around the shot table.** Replace generated layout beats that do not match the storyboard. Keep the timing and music structure where they help.
2. **Insert real media.** Place real screenshots or clips in a `group` with `radius`, a soft `shadow`, a slight `rotateY` drift and gentle `scale` motion. Remove placeholder shapes and invented interface elements.
3. **Lock the world.** Share `colors`, `styles` and a top-level `post` block. Use [art-direction](../art-direction/SKILL.md) for palette rules.
4. **Add life.** Put `onBeat` on the hero type or a card, layer-relative `sound` cues on arrivals, and per-scene `energy` curves that rise and release.
5. **Place the voice.** Add external voiceover under top-level `audio` with `"duck": true`. The built-in score and other audio tracks compress underneath it while it plays, then return.

A complete scene file with real media, voiceover and music:

```json
{
  "size": [1920, 1080],
  "fps": 60,
  "background": "ink",
  "colors": {"ink": "#090c12", "paper": "#f2f5ff", "hot": "#ff4d2e", "cyan": "#38e8ff", "dim": "#8b97ad"},
  "sound": {"music": "club", "tempo": 120, "key": "d minor", "motif": [0, 3, 7, 5], "drums": 1.05, "bass": 1.05, "lead": 0.9, "fx": 0.9, "reverb": 0.7},
  "audio": [
    {"src": "vo/launch.wav", "at": 0.3, "duration": 4.4, "volume": 1.0, "fadeIn": 0.1, "fadeOut": 0.1, "duck": true}
  ],
  "post": {"vignette": 0.22, "grain": 4, "grade": {"contrast": 1.06, "saturation": 1.06, "temperature": -0.03}},
  "scenes": [
    {
      "id": "open",
      "duration": 2.6,
      "energy": [[0, 0.75], [1.0, 1.0], [2.4, 0.9]],
      "layers": [
        {
          "type": "image",
          "src": "media/app.png",
          "x": 960,
          "y": 380,
          "w": 1240,
          "radius": 28,
          "fit": "cover",
          "shadow": {"blur": 70, "x": 0, "y": 34, "color": "#000000b0"},
          "animate": {"y": [[0, 420], [0.6, 380, "out-expo"]], "scale": [[0, 0.94], [0.6, 1, "out-expo"]]}
        },
        {
          "type": "text",
          "text": ["Restores in ", {"text": "9 seconds", "color": "hot"}],
          "font": "flex",
          "weight": 900,
          "size": 128,
          "color": "paper",
          "y": 900,
          "enter": {"type": "rise", "by": "word", "stagger": 0.05, "duration": 0.5}
        }
      ]
    },
    {
      "id": "proof",
      "duration": 2.4,
      "transition": {"type": "push-left", "duration": 0.5},
      "energy": [[0, 0.7], [1.2, 0.95]],
      "layers": [
        {
          "type": "video",
          "src": "media/restore.mp4",
          "x": 960,
          "y": 430,
          "w": 1180,
          "h": 620,
          "radius": 24,
          "fit": "cover",
          "shadow": {"blur": 60, "x": 0, "y": 28, "color": "#000000a8"},
          "onBeat": {"scale": 0.012, "minEnergy": 0.5}
        },
        {
          "type": "text",
          "text": "One command. Whole machine back.",
          "font": "flex",
          "weight": 800,
          "size": 104,
          "fitWidth": 1640,
          "color": "paper",
          "y": 920,
          "enter": {"type": "up", "duration": 0.4},
          "sound": {"type": "impact", "at": 0.15, "volume": 0.75}
        }
      ]
    }
  ]
}
```

## Deliver each aspect from one brief

Master in `16:9`, then make a real composition for each channel. Do not squash a landscape scene into a vertical crop.

| Aspect | Size | Typical use | Layout notes |
|---|---|---|---|
| `16:9` | 1920x1080 | Web, YouTube, site hero, press kit | Left-align text at shared positions; 5 % edge margin; titles at least 90 px, labels at least 45 px |
| `9:16` | 1080x1920 | Reels, Shorts, X video, TikTok | Stack the hero visual above the copy; keep content inside about 10 to 12 % top and bottom safe margins |
| `1:1` | 1080x1080 | Feed posts, carousels | One hero and one line; centre or a clean grid; same minimum type sizes |

Regenerate each aspect from the same brief so the copy, timing and score stay coherent, then port over any bespoke media and layout edits:

```sh
arteria new --from brief.json --style signal --aspect 9:16 -o vertical.json
arteria new --from brief.json --style signal --aspect 1:1  -o square.json
```

Render each master and its formats:

```sh
arteria render scene.json -o launch.mp4                         # H.264 with AAC sound
arteria render scene.json -o launch.webm --format webm          # WebM with sound
arteria render scene.json -o frames/ --format png               # PNG frame sequence
arteria render scene.json -o launch.mp4 --crf 16                # master quality
arteria render scene.json -o draft.mp4 --gpu                    # NVIDIA draft encode
arteria render scene.json -o clip.mp4 --from 0 --to 3.5         # excerpt for a cutdown
```

`--format` accepts `mp4`, `webm` or `png`. `--gpu` needs an NVIDIA card, fails clearly when absent, and produces larger files; use it for drafts and deliver without it.

## Verify before export

Work through these checks in order and fix failures before touching compression settings.

**Structure and first frame**

```sh
arteria check scene.json
arteria frame scene.json --frame 0 -o f000.png
```

- `check` exits with 0 errors and 0 warnings. Use `"check": false` only on a layer that is deliberately clipped or covered.
- The sound summary printed by `check` matches the intended mood, tempo, key and cue pattern.
- Open `f000.png` and confirm frame 0 is populated and legible.

**Picture and copy**

```sh
arteria sheet scene.json -o sheet.png --count 12
arteria frame scene.json --at 1.2 -o f-hook.png
arteria boxes scene.json --at 1.2
```

- Open `sheet.png` and review every beat, cut and transition midpoint. Open full frames for anything that looks off.
- Titles are at least 90 px and labels at least 45 px at 1080p; compensate inside scaled groups with `1 / scale`.
- Keep 5 % free margin on every edge, align shared `x` positions, and check for covered or clipped lines.
- Check every line's reading time: about 0.4 seconds plus one second per 17 letters after arrival.
- Check every number, feature name and URL against the source. No invented interface, placeholder copy or dead link.

**Sound and output**

```sh
arteria sound scene.json -o sound.wav
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -show_entries format=duration -of default=nw=1 launch.mp4
ffmpeg -i launch.mp4 -af volumedetect -f null - 2>&1 | tail -n 12
ffmpeg -i launch.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 20
```

- Read the `arteria sound` cue list: every major arrival has an intentional cue, transition sounds do not fight the voice, and energy curves peak where the picture peaks.
- Voice entries set `"duck": true`; confirm the bed returns after speech ends.
- General loudness target: peak between -6 and -1 dB. Social target: around -14 LUFS integrated, true peak at most -1 dB.
- `ffprobe` confirms codec, dimensions, frame rate and duration on the actual rendered file.

## Launch checklist

- [ ] Shot table exists and every row has real copy from a real source.
- [ ] Frame 0 shows the product or its mark; something substantial moves within the first half second.
- [ ] The four opening beats fit within the first three seconds of viewing.
- [ ] All media files are real screenshots or recordings, framed cleanly with no drawn fake UI.
- [ ] The world uses one palette, one type system, one finish and one light direction.
- [ ] The generated scaffold has been rebuilt to match the storyboard, not shipped as-is.
- [ ] Voiceover uses `"duck": true` and sits clearly above the bed.
- [ ] Every delivery aspect has its own composition and real render.
- [ ] `check` reports 0 errors and 0 warnings; frame 0, contact sheet and tricky frames have been opened.
- [ ] Loudness, codec, dimensions and duration are measured on the final file.
- [ ] A fresh reviewer has seen the frames without explanation and found nothing that blocks publishing.
