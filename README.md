<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" alt="Arteria — Motion graphics for agents: one JSON file in, one MP4 out." width="820">
</picture>

<br>

[![CI](https://github.com/regueiroangel/arteria/actions/workflows/ci.yml/badge.svg)](https://github.com/regueiroangel/arteria/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-e3142b)](LICENSE)

</div>

Motion graphics for agents: one JSON file in, one MP4 out. No browser, and no GPU needed. Written in [Blood](https://github.com/anomalyco/blood).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmark-dark.svg">
  <img src="assets/benchmark-light.svg" alt="Render time for a 5 second 1080p60 scene: Arteria GPU 1.3 s, Arteria CPU 1.7 s, Remotion 8.0 s, MoviePy 30.8 s" width="700">
</picture>

- **Built for agents.** Read [SKILL.md](SKILL.md), write a JSON scene, run `check` to catch layout errors, inspect a contact sheet, and render. The 10 bundled skills cover the engine guide (`arteria`), film direction, product launches, showreel trailers, data stories, shot compositions, motion feel, art direction, kinetic type and sound scoring; all ten are auto-discovered from `.claude/skills/` and `.agents/skills/`.
- **From a few words.** `arteria new --style liquid|signal|editorial|kinetic --name ...` writes a complete scene file with timed type, motion and music in one command, in 16:9, 9:16 or 1:1.
- **Native code, charts and captions.** Syntax-highlighted `code` blocks (`json`, `js`, `ts`, `py`, `rust`, `sh`, `blood`), animated `chart` layers (`hbar`, `bar`, `donut`) and word-timed karaoke `captions` from inline timings or `.srt`/`.vtt` files — straight from the scene JSON.
- **Alpha and pro formats.** `--alpha` exports transparent WebM (`yuva420p`), Apple ProRes 4444 `.mov` and RGBA PNG sequences, plus `frame --alpha` for transparent stills.
- **Sound built in.** Moods (`warm`, `epic`, `club`, `ambient`), tempo, key, motifs, per-bus mix, per-scene energy curves, layer-relative cues and beat-reactive layers and formulas. Hear it alone with `arteria sound`.
- **Fast.** Renders a 5 s 1080p60 scene in 1.7 s on a laptop CPU, vs 8.0 s in Remotion and 30.8 s in MoviePy. One frame of it takes 0.03 s and 20 MB of memory.
- **Self-contained.** One 3.8 MB binary with embedded fonts, plus `ffmpeg`. No headless browser, no Node.js, no GPU driver dependency.
- **Self-checking.** `check` validates fields, catches clipped or covered text, and checks clip durations before you spend time rendering.

[Install](#install) · [Usage](#usage) · [What it draws](#what-it-draws) · [Bundled Agent Skills](#bundled-agent-skills) · [Compared](#compared) · [Limits](#limits) · [Documentation](#documentation)

## Install

**Windows** (x86-64): download [arteria-windows-x86_64-setup.exe](https://github.com/regueiroangel/arteria/releases/latest/download/arteria-windows-x86_64-setup.exe) and open it, or paste this into PowerShell:

```powershell
irm https://raw.githubusercontent.com/regueiroangel/arteria/main/install.ps1 | iex
```

**Linux** (x86-64) and **macOS** (Apple silicon): paste this into a terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/regueiroangel/arteria/main/install.sh | sh
```

Then run `arteria --help`. Videos need `ffmpeg`: the scripts install it where they can and say how where they cannot. The files themselves are on the [Releases](https://github.com/regueiroangel/arteria/releases/latest) page, with `SHA256SUMS.txt`. The programs are not signed, so Windows SmartScreen may ask you to confirm the first run of the installer.

To uninstall: **Settings → Apps → Installed apps** on Windows, `rm -r ~/.local/share/arteria ~/.local/bin/arteria` elsewhere.

### Build from source

You need Linux or macOS, [Blood](https://github.com/anomalyco/blood) 0.0.30, Clang 19 or later, LLD (`ld.lld`) and `ffmpeg`:

```sh
# Blood 0.0.30 into ~/.blood
curl -fsSL https://github.com/anomalyco/blood/raw/v0.0.30/tools/install/install.sh | BLOOD_VERSION=0.0.30 sh

git clone https://github.com/regueiroangel/arteria
cd arteria
./build.sh                                          # makes bin/arteria
```

For Windows, write the LLVM IR on Linux (or WSL2) and compile it on Windows with [LLVM](https://releases.llvm.org) and Visual Studio Build Tools (C++ desktop workload):

```sh
. ./env.sh && cd engine && blood pkg fetch && blood build arteria.cli.main --release --target x86_64-pc-windows-msvc --emit ir -o ../ir-win
```

```powershell
powershell -ExecutionPolicy Bypass -File ir-win\bootstrap.ps1   # makes ir-win\blood0.exe; rename it arteria.exe
```

## Usage

```sh
bin/arteria new --style liquid --name "Tidepool" \
  --line "Backups that explain themselves" \
  --point "bolt: Restores in seconds" --figure "4.2x=faster restores" \
  --link tidepool.dev -o tidepool.json            # a whole video, with music, from a brief
bin/arteria new --from examples/brief.json --style signal -o brief.json
bin/arteria check examples/showcase.json          # validate JSON & catch layout warnings
bin/arteria sound examples/sound.json -o sound.wav # hear the score alone and list every cue
bin/arteria frame examples/effects.json --at 1.5 -o frame.png
bin/arteria sheet examples/effects.json -o sheet.png
bin/arteria render examples/effects.json -o effects.mp4
bin/arteria render examples/effects.json -o effects.webm --format webm   # --format mov, png; --gpu for NVENC
bin/arteria render examples/effects.json --alpha -o overlay.mov       # ProRes 4444 with alpha
bin/arteria render examples/effects.json --alpha -o overlay.webm      # VP9 yuva420p
bin/arteria frame examples/effects.json --at 1.5 --alpha -o still.png # transparent PNG
```

Tests and per-effect frame benchmarks:

```sh
. ./env.sh && cd engine && blood test
. ./env.sh && cd engine && blood bench --samples 11
```

## As a library

The engine in `engine/` is a Blood package; the command line in `engine/cli/` uses it.

```sh
blood pkg add github:regueiroangel/arteria --path engine --name arteria
```

`blood pkg add` prints the access lines to paste into your `package.blood`.

## What it draws

Text (with a variable font whose weight and width can move, letter by letter), syntax-highlighted `code` cards, animated `chart` layers (`hbar`, `bar`, `donut`), word-timed `captions`, rects, SVG paths that draw themselves or turn into each other, line charts from data, pictures, video clips and particles — including particles that gather into text, an SVG path or a picture. Up to two million points of light or ink, and pictures worked out pixel by pixel, from a formula you write in the JSON. All of it in space, with a camera, depth of field, extruded shapes and shadows on every kind of layer. Linear, radial and conic gradients, nine blend modes, blur, glow, bloom, grain, colour grading, masks, motion blur, springs, loops, copies, grids of marks, tracking frames and twenty transitions. A built-in score with moods, keys, motifs, a per-bus mix, per-scene energy curves and beat-reactive layers and formulas. Output as MP4, WebM, Apple ProRes 4444 MOV or a PNG sequence, with transparent `--alpha` export for WebM, MOV and PNG.

## Examples & launch film

- [`video/arteria.mp4`](video/arteria.mp4): the 48 s launch film, made with Arteria itself ([storyboard](video/STORYBOARD.md); [`video/build_film.py`](video/build_film.py) writes [`video/arteria.json`](video/arteria.json); rebuilt via `video/make.sh vNN`).
- [`video/boss_demo.mp4`](video/boss_demo.mp4): 18 s showcase of native code, charts, captions and alpha export ([scene](video/boss_demo.json)).
- [`examples/brief.json`](examples/brief.json): a short product brief for `arteria new` in any style and aspect.
- [`examples/sound.json`](examples/sound.json): mood, key, motif, per-bus mix, energy curves, layer-relative cues and a silent layer.
- [`examples/showcase.json`](examples/showcase.json): conic gradients, shadows, overlay and soft-light blends, animated grading, particles forming a path and formula helpers over an ambient score.
- [`examples/effects.json`](examples/effects.json): one effect in each scene.
- [`examples/formulas.json`](examples/formulas.json): points and pixels from formulas, cells, tracking frames, glitches.
- [`examples/tour.json`](examples/tour.json): the basics.
- [`examples/promo`](examples/promo): made with the first version by an agent that had read only `SKILL.md`.
- [`examples/tidepool`](examples/tidepool): made with the current version by an agent that had read only `SKILL.md`.

## Bundled Agent Skills

The repository ships ten bundled skills: the engine guide [`SKILL.md`](SKILL.md) and nine skills in [`skills/`](skills). Each skill is a folder with a `SKILL.md` and its references; point an agent at the folder or read it yourself before a big film:

| Skill | What it is for |
| --- | --- |
| [`arteria`](SKILL.md) | The full engine guide: JSON schema, layers, formulas, gradients, frosted glass (`backdropBlur`), outlined type (`stroke`), shadows, `post.grade`, sound and CLI commands. |
| [`film-director`](skills/film-director) | Direct, animate, score and review a film end to end: narrative arc, scene rhythm, visual coherence, continuous cuts, camera discipline and the review loop. |
| [`product-launch`](skills/product-launch) | Short product and feature films: opening on the real product, factual copy from real assets, a shot table before authoring, `arteria new` scaffolding, multi-aspect delivery and pre-export verification. |
| [`showreel-trailer`](skills/showreel-trailer) | Fast capability trailers and sizzle reels: show-don't-tell proof in every cut, cold open hooks, establishing beats, rapid-fire montage, quiet breath and final title drop at 120–132 BPM, number punches and review discipline. |
| [`data-stories`](skills/data-stories) | Numbers, counters, benchmarks and live telemetry: length and position over angle or area, shared zero baselines, zero-jitter numerals (`tabular`, intentional `decimals`), benchmark bars, live `plot` curves and `{data.*}` readouts, honest sourcing. |
| [`shot-book`](skills/shot-book) | Eight copy-pasteable compositions and a transition pairing table: frosted glass sweep, outline-to-solid type, tilted glass cards, product and CLI proof, formula canvas, particle mark assembly, colour-grade bloom, closing lockup. |
| [`motion-feel`](skills/motion-feel) | Timing, weight and depth craft: eased entrances instead of linear, 3–6 frame staggers, five-pass depth separation, shutter motion blur, camera continuity and reusable JSON patterns. |
| [`art-direction`](skills/art-direction) | Visual identity and material taste: 60/30/10 palette balance with four curated pairings, typographic weight and outline contrast, tactile surfaces, pre-render visual audit. |
| [`kinetic-type`](skills/kinetic-type) | Type-led motion: variable weight and width, per-letter choreography, masks, outlined-to-solid reveals, sizing, reading time and timing on the beat. |
| [`sound-score`](skills/sound-score) | Procedural score and reactive visuals: mood, tempo, key, motif, per-bus mix, energy curves, cue placement, voiceover ducking, `onBeat` and beat formulas. |

All ten are auto-discovered inside the repository from both `.claude/skills/` and `.agents/skills/` via relative symlinks. Other agents can read `skills/<name>/SKILL.md` directly, and the release downloads bundle `skills/` beside the binary and examples.

## Compared

One 5 s, 1080p60 scene (300 frames, x264 `medium`, `crf 20`), whole command from start to finished MP4. Scenes and script in [`bench/compare/`](bench/compare/):

| Tool | Fastest | Median |
| --- | ---: | ---: |
| **Arteria `--gpu`** | **1.3 s** | 1.5 s |
| **Arteria (CPU)** | **1.7 s** | 1.9 s |
| Remotion 4.0.551 | 8.0 s | 8.7 s |
| MoviePy 2.2.1 | 30.8 s | 40.1 s |

Full numbers, VMAF quality measurements and methodology in [BENCHMARKS.md](BENCHMARKS.md).

## Limits

- 3D means flat sheets and extruded shapes: no models, no textures on sides, no shadows between things.
- No emoji, no right-to-left or complex scripts, no `.otf` fonts. Only the built-in `flex` font has a variable weight.
- Music and effects are synthesised in the engine: no sampled instruments. Bring your own tracks and voices with `audio` (`"duck": true` lets speech sit on top of the mix).
- No user-defined templates in the JSON beyond `repeat` and `styles`; the four `arteria new` styles are built in.
- Clips are unpacked to disk while it works: up to 190 MB for each second of a full-screen clip at 60 fps.
- About half the time of a render is x264, and no drawing engine can take that away. `--gpu` gives that half to an NVIDIA card: a third sooner, but the file is 1.7 times as big.
- `check` looks at boxes and letters. It does not see poor contrast, dull scenes or text over a busy picture: look at the contact sheet.
- Tried on Linux x86-64 and, in CI, Windows x86-64. Blood is at 0.0.30, so a later version may need changes here.

## Documentation

- [SKILL.md](SKILL.md): complete guide for agents — every field, effect, and how to make a film worth watching
- [`skills/`](skills): full 10-skill bundle (`arteria`, `film-director`, `product-launch`, `showreel-trailer`, `data-stories`, `shot-book`, `motion-feel`, `art-direction`, `kinetic-type`, `sound-score`), also auto-discovered from `.claude/skills/` and `.agents/skills/`
- [BENCHMARKS.md](BENCHMARKS.md): measurements, VMAF tests, and reproduction scripts
- [DECISION.md](DECISION.md): design decisions, why Blood, and what was left out
- [video/STORYBOARD.md](video/STORYBOARD.md): plan for the launch film
- [CHANGELOG.md](CHANGELOG.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md)

## The name

*Arteria* is Spanish for artery — where the red comes from, and a nod to [Blood](https://github.com/anomalyco/blood). Arteria was called `bloodyframes` until 23 December 2026.

## Credits & license

[MIT](LICENSE). See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for bundled fonts (Archivo, Inter, JetBrains Mono — SIL OFL) and Blotion (MIT, in `bench/blotion`).

- Built-in music and effects are synthesised in the engine, no samples. The launch film's score in [`video/sound/score.py`](video/sound/score.py) is also synthesised from scratch with numpy, CC0.
- The game footage in `examples/promo` and `video/media/keys.mp4` belongs to the author of Under the Keycaps.
