---
name: art-direction
description: Define visual identity and material taste for Arteria films: balance colour 60/30/10 with curated Arteria palettes, set typographic weight and outline contrast, choose tactile surfaces such as matte paper, glossy liquid, frosted glass and soft light, and run a pre-render visual audit. Use when defining a look, choosing colours or type, or checking whether a launch film or brand reel feels intentional.
---

# Art direction

Motion is only half of how a film feels. Before anything moves, decide what world the viewer is looking at: the palette, the type roles, the surfaces and the light. This skill is the visual identity layer for Arteria films. Every snippet is native scene JSON; the complete field reference is [SKILL.md](../../SKILL.md).

Use it with [motion-feel](../motion-feel/SKILL.md) for timing and depth, [shot-book](../shot-book/SKILL.md) for compositions, and [sound-score](../sound-score/SKILL.md) for mood and music.

## Write the direction down first

Before touching JSON, write one short paragraph for yourself:

- **World:** e.g. "a quiet archival studio showing software that restores whole machines".
- **Palette:** one curated pairing from below.
- **Type:** `flex` plus mono, with weight contrast around 300 against 900.
- **Materials:** one matte ground and one glossy, frosted or luminous accent.
- **Mood:** `warm`, `epic`, `club` or `ambient`.

Then pick a starting preset:

| `arteria new --style` | Default mood | Built-in world | Good starting point for |
|---|---|---|---|
| `liquid` | `warm` | Light page, glossy liquid drop, calm | Consumer apps, friendly product stories, soft launches |
| `editorial` | `warm` | Warm paper, large magazine type, hairlines, numbered cards | Trust, craft, long-form features, calm authority |
| `signal` | `club` | Dark terminal, sharp type, telemetry cards, dot waves | Developer tools, infrastructure, CLI products, speed |
| `kinetic` | `club` | Dark stage, large kinetic type on the beat | Campaigns, social cuts, manifestos, high energy |

The presets are starting points, not rules. Scaffold with `arteria new`, then rebuild palette, type, materials and shots around the actual brand. For a cinematic trailer or a big claim, `epic` sound over a `warm` or `club` layout often works better than the default pairing. Do not mix worlds; one film gets one direction.

## Balance colour 60 / 30 / 10

- **60 % dominant ground.** Background fields and large negative space. This sets the emotional temperature.
- **30 % structural surface.** Cards, panels, framed product, secondary type and ink. This builds hierarchy without stealing focus.
- **10 % signature accent.** The one thing that matters: a key word, an action pill, a beat highlight, a chart peak. One accent, one meaning, for the entire film.

Avoid the usual defaults: decorative purple-to-indigo gradients, rainbow conic sweeps with no job, pure `#000000` and `#FFFFFF` glare, cyan-magenta neon on everything, and a new accent colour every scene.

Off-black and off-white read richer than pure values. Keep gradients tonal, with two stops in the same family, and let the accent do the exploding.

### Four curated pairings

| Pairing | Ground 60 % | Surface and ink 30 % | Accent 10 % | Support neutral | Feels like |
|---|---|---|---|---|---|
| **Night / Bone / Ember** | Night `#0B0D12` | Bone `#F4EFE6`, panel `#161B24` | Ember `#FF5A36` | Steel `#8B97AD` | Dark cinematic stage with human heat |
| **Deep Slate / Ivory / Cobalt** | Deep Slate `#1B2430` | Ivory `#F7F3EA`, panel `#243040` | Cobalt `#2B4BFF` | Mist `#93A2B8` | Trustworthy technology, modern editorial dark, confident blue |
| **Coal / Mist / Lime** | Coal `#0E0F0E` | Mist `#DDE4E3`, panel `#1A1D1B` | Lime `#C8FF3D` | Ash `#7C8785` | Developer tool, terminal energy, performance, sharp contrast |
| **Paper / Ink / Vermilion** | Paper `#F2EEE5` | Ink `#141414`, card `#E6DFD1` | Vermilion `#E63946` | Graphite `#6F6A61` | Magazine, architecture, tactile print, warm daylight |

Dark world, ready to place at the top of a scene file:

```json
{
  "background": "ink",
  "colors": {
    "ink": "#0B0D12",
    "panel": "#161B24",
    "paper": "#F4EFE6",
    "hot": "#FF5A36",
    "dim": "#8B97AD"
  },
  "post": {
    "vignette": 0.22,
    "grain": 4,
    "grade": {"contrast": 1.06, "saturation": 1.05, "temperature": -0.03}
  },
  "sound": {"music": "club", "tempo": 120, "key": "d minor", "motif": [0, 3, 7, 5]}
}
```

Light world for an editorial or liquid register:

```json
{
  "background": "paper",
  "colors": {
    "paper": "#F2EEE5",
    "surface": "#E6DFD1",
    "ink": "#141414",
    "hot": "#E63946",
    "dim": "#6F6A61"
  },
  "post": {
    "vignette": 0.12,
    "grain": 5,
    "grade": {"contrast": 1.04, "saturation": 1.02, "temperature": 0.04}
  },
  "sound": {"music": "warm", "tempo": 96, "key": "f major", "motif": [0, 4, 7, 5]}
}
```

Every `fill`, `stroke`, `color` and gradient stop should come from the named colours in `colors`, plus transparent variants such as `#ffffff1f` for glass. If you feel the need for a new colour after scene two, the film probably needs a new idea instead.

## Type hierarchy and optical contrast

- **One family plus mono.** Use `flex` (variable `weight` 100 to 900 and `width` 62 to 125) in three roles: heavy hero, light support, and mono for kickers or data. Do not stack three display families.
- **Commit to weight contrast.** A 500 against 600 pairing looks undecided. Let the hero reach 900 at `width` 108 to 120 and set the supporting line at 300 with generous tracking.
- **One outlined counterpoint at most.** Hollow type uses `"color": "#ffffff00"` with `stroke` and `strokeWidth` 3 to 6, only on display type of 120 px or more. Keep the decisive word and all small text solid.
- **Scale for phones at 1080p.** Titles at least 90 px, labels at least 45 px. Inside a group scaled by `s`, multiply by `1 / s`; a 0.7 group needs about 1.43 times the size. On `9:16` the short side is still 1080, so the same minimums hold; keep content within roughly 10 to 12 % of the top and bottom for platform interface.
- **Breathing room of at least 5 % on every edge.** That is 96 px left and right and 54 px top and bottom at 1920x1080. Align text to a few shared `x` positions rather than centering everything by habit.
- **Reading time around 0.4 seconds plus one second per 17 letters.** Keep headlines to one or two lines, roughly 80 characters or fewer, with tight display tracking around `-0.02` to `-0.03` em and comfortable label tracking around `0` to `0.04` em.
- **Trust the rendered frame over the numbers.** Heavy words look optically larger; check balance at delivery size on an actual frame.

```json
{
  "styles": {
    "kicker": {"type": "text", "font": "mono-bold", "size": 46, "color": "dim", "anchor": "left", "x": 140, "y": 150, "letterSpacing": 0.02},
    "hero": {"type": "text", "font": "flex", "weight": 900, "width": 114, "size": 220, "color": "paper", "letterSpacing": -0.025},
    "outline": {"type": "text", "font": "flex", "weight": 300, "size": 150, "color": "#ffffff00", "stroke": "paper", "strokeWidth": 4, "letterSpacing": 0.01},
    "label": {"type": "text", "font": "sans", "size": 48, "color": "dim"}
  }
}
```

## Choose two materials, not four

Pick two contrasting materials per film, typically one matte grounding surface and one glossy, frosted or luminous accent. Using all four at once turns the frame into a toy store.

| Material | Arteria recipe | Use for | Avoid |
|---|---|---|---|
| **Matte paper** | Flat or tonal ground, `grain` 4 to 6, soft neutral `shadow` (`blur` 24 to 40, `y` 10 to 16, low-alpha ink), hairline strokes, no glow. `editorial` or `liquid` style. | Calm authority, editorial explanation, print or poster moments, light Paper/Ink or Slate/Ivory worlds | Heavy bloom, neon glows, glossy bevels |
| **Glossy liquid** | Radial or conic gradient fill with a bright inner stop, specular highlight through `shadow` at `y: 0` in accent or low-alpha white, `blend: "screen"` or `"soft-light"`, high `radius` on a drop or circle. `liquid` style. | Product softness, organic transitions, friendly interface, hero drop or orb | Glossy body copy, glossy backgrounds behind small labels |
| **Frosted glass** | `backdropBlur` 20 to 36, translucent fill `#ffffff1f`, `stroke` `#ffffff55`, `strokeWidth` 2, soft `shadow` (`blur` 60 to 80, `y` 24 to 34), over a lively pixels, conic or gradient background. | Interface cards, overlays, premium product frames, tilted 3D panels | Flat-colour backgrounds where glass becomes plain tint, tiny panels |
| **Soft light** | Bright `shadow` with `y: 0` in an accent colour, restrained `glow`, `post.bloom` 0.2 to 0.35, `blend: "add"` or `"screen"`, one light source. | Beat hits, focus pulls, energy spikes, beam accents | Light grounds, four glowing elements at once, glow on body text |

Consistency rule: pick one light direction and keep it. Top-down light uses positive `shadow.y` and `x: 0`; side light uses a consistent `x` offset. If a glass panel tilts in space, its shadow should still follow the world light rather than rotating with the panel.

Matte editorial scene:

```json
{
  "id": "matte-editorial",
  "duration": 2.8,
  "background": "#F2EEE5",
  "motionBlur": 0.4,
  "post": {
    "vignette": 0.12,
    "grain": 5,
    "grade": {"contrast": 1.04, "saturation": 1.02, "temperature": 0.04}
  },
  "layers": [
    {"type": "rect", "x": 960, "y": 570, "w": 1120, "h": 480, "radius": 20, "fill": "#E6DFD1", "shadow": {"blur": 28, "x": 0, "y": 12, "color": "#1414141c"}},
    {"type": "rect", "x": 140, "y": 260, "w": 0, "h": 10, "radius": 5, "fill": "#E63946", "anchor": "left", "animate": {"w": [[0.15, 0], [0.65, 96, "out-expo"]]}},
    {"type": "text", "text": "Printed calm", "font": "flex", "weight": 800, "size": 140, "letterSpacing": -0.02, "color": "#141414", "x": 960, "y": 560, "enter": {"type": "rise", "by": "word", "stagger": 0.07, "duration": 0.5}}
  ]
}
```

Frosted glass against a glossy liquid accent over a live conic field:

```json
{
  "id": "frost-gloss",
  "duration": 3.0,
  "background": {"type": "linear", "angle": 125, "stops": ["#12203a", "#3a1230"]},
  "motionBlur": 0.45,
  "layers": [
    {"type": "rect", "x": 960, "y": 560, "w": 760, "h": 760, "radius": 380, "fill": {"type": "conic", "angle": 0, "stops": ["#ff5a36", "#ffd166", "#2ee6c8", "#2b4bff", "#ff5a36"]}, "opacity": 0.5, "blend": "screen", "blur": 30, "animate": {"rotate": [[0, -20], [3.0, 40, "linear"]]}},
    {"type": "rect", "x": 960, "y": 540, "w": 920, "h": 420, "radius": 52, "backdropBlur": 32, "fill": "#ffffff1f", "stroke": "#ffffff55", "strokeWidth": 2, "shadow": {"blur": 72, "x": 0, "y": 30, "color": "#00000090"}},
    {"type": "rect", "x": 960, "y": 460, "w": 200, "h": 200, "radius": 100, "fill": {"type": "radial", "x": 0.35, "y": 0.3, "r": 0.8, "stops": [[0, "#fff6e8"], [0.45, "#ffb347"], [1, "#b3261e"]]}, "shadow": {"blur": 54, "x": 0, "y": 0, "color": "#ff5a3670"}},
    {"type": "text", "text": "GLOSS", "font": "flex", "weight": 900, "size": 120, "letterSpacing": -0.02, "color": "#f4efe6", "x": 960, "y": 650, "shadow": {"blur": 36, "x": 0, "y": 14, "color": "#00000090"}}
  ]
}
```

## Pre-render visual audit

Run this on full-size frames and the contact sheet before rendering the final file. Fix visual failures before touching compression settings.

**Direction and palette**

- [ ] One written sentence of direction exists, and every scene serves the same world, product and promise.
- [ ] Colour obeys 60/30/10: one ground, one surface or ink, one signature accent.
- [ ] No default purple-indigo gradient, decorative rainbow, pure black-and-white glare, or new accent per scene.
- [ ] The accent marks one consistent meaning throughout the film, not decoration.
- [ ] Contrast is checked on rendered frames rather than assumed from hex values.

**Typography**

- [ ] One type family (`flex`) plus mono; weight contrast reads as 300 against 900, not timid middle weights.
- [ ] Outlined type appears only on large display words (120 px or more, `strokeWidth` 3 to 6); small text is solid.
- [ ] Titles are at least 90 px and labels at least 45 px at 1080p, with group-scale compensation.
- [ ] At least 5 % free margin on every edge; text aligns to shared `x` positions; no covered or clipped lines.
- [ ] Every line has reading time around 0.4 s plus one second per 17 letters; headlines stay one or two lines.

**Materials and composition**

- [ ] Two contrasting materials chosen (for example matte and frosted glass); no pile-up of all four.
- [ ] Frosted glass sits over live content (gradient, conic ring, pixels), never a flat fill.
- [ ] Light direction is consistent across shadows and glows; glow appears on one focal element.
- [ ] The frame builds depth in ordered passes: atmosphere, mid-depth, sharp subject, hero type and finish.
- [ ] The product is the largest, sharpest object; all media is real, not invented interface.

**Motion and sound**

- [ ] No `linear` easing on interface or headline entrances; sibling stagger is 0.05 to 0.10 s; `motionBlur` is 0.35 to 0.55.
- [ ] Frame 0 shows the subject; something moves within 0.5 s; nothing sits dead.
- [ ] Music mood, tempo, key and motif fit the world; cues land on real arrivals; `onBeat` is gated; loudness is measured.
- [ ] The final scene holds about 1.5 s with the name, a real one-line promise and a live URL or clear action.
- [ ] `arteria check scene.json` reports 0 errors and 0 warnings, with justified `"check": false` only; a fresh reviewer has seen the frames without explanation.
