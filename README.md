<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" alt="Arteria — Motion graphics for agents: one JSON file in, one 60 fps MP4 out." width="860">
</picture>

<br>

[![CI](https://github.com/regueiroangel/arteria/actions/workflows/ci.yml/badge.svg)](https://github.com/regueiroangel/arteria/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/regueiroangel/arteria?color=e3142b&label=release)](https://github.com/regueiroangel/arteria/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-e3142b)](LICENSE)
[![Built in Blood](https://img.shields.io/badge/written%20in-Blood-140a0c?labelColor=2a161c)](https://github.com/anomalyco/blood)
[![Zero Browser](https://img.shields.io/badge/browser-none-140a0c?labelColor=2a161c)](#compared)

**Motion graphics for agents: one JSON file in, one 60 fps MP4 out.**
No headless browser, no Node.js, and no GPU required. Written in [Blood](https://github.com/anomalyco/blood).

<p>
  <a href="#showcase">Showcase</a> ·
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#four-styles">Styles</a> ·
  <a href="#bundled-agent-skills">Agent Skills</a> ·
  <a href="#compared">Benchmarks</a> ·
  <a href="#limits">Limits</a> ·
  <a href="#documentation">Docs</a>
</p>

<br>

<img src="assets/showcase-reel.gif" alt="Arteria live showreel: frosted glass, kinetic variable type, syntax-highlighted code, karaoke captions, animated charts, and million-point formulas" width="820">

<sub><i>100% rendered natively by <code>bin/arteria</code> in 0.76 s on CPU (202 fps) — zero browser, zero GPU.</i></sub>

</div>

---

## Why Arteria

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>Built for agents</strong><br>
      Read <a href="SKILL.md"><code>SKILL.md</code></a>, write one JSON scene, run <code>check</code> to catch clipped or covered text, inspect a contact sheet, and render. Ships with <a href="#bundled-agent-skills">10 auto-discovered agent skills</a>.
    </td>
    <td width="50%" valign="top">
      <strong>From a few words</strong><br>
      <code>arteria new --style liquid|signal|editorial|kinetic</code> writes a complete scene file with timed type, motion and procedural music in <code>16:9</code>, <code>9:16</code> or <code>1:1</code>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Native code, charts &amp; captions</strong><br>
      Syntax-highlighted <code>code</code> cards (7 languages), animated <code>chart</code> layers (<code>hbar</code>, <code>bar</code>, <code>donut</code>) and word-timed karaoke <code>captions</code> from inline timings or <code>.srt</code>/<code>.vtt</code> files.
    </td>
    <td width="50%" valign="top">
      <strong>Alpha &amp; broadcast formats</strong><br>
      <code>--alpha</code> exports transparent WebM (<code>yuva420p</code>), Apple ProRes 4444 <code>.mov</code> and RGBA PNG sequences, plus <code>frame --alpha</code> for transparent stills.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Procedural sound built in</strong><br>
      Four moods (<code>warm</code>, <code>epic</code>, <code>club</code>, <code>ambient</code>), tempo, key, motifs, per-bus mix, scene energy curves, layer cues, voiceover ducking and <code>onBeat</code> reactive visuals.
    </td>
    <td width="50%" valign="top">
      <strong>Fast &amp; self-contained</strong><br>
      One <strong>4.7 MB</strong> native binary with embedded fonts + <code>ffmpeg</code>. Renders 5 s of 1080p60 in <strong>1.58 s</strong> on CPU (<strong>1.12 s</strong> with <code>--gpu</code>), vs 8.0 s in Remotion and 30.8 s in MoviePy.
    </td>
  </tr>
</table>

---

## Showcase

### Native studio layers — straight from JSON

Syntax-highlighted `code` cards, animated `chart` layers (`hbar`, `bar`, `donut`), word-timed karaoke `captions`, frosted glass (`backdropBlur`), outlined variable typography (`flex` + `stroke`), and true transparent `--alpha` export — no React, no CSS engine, no plugins.

<div align="center">
  <img src="assets/screen-studio.png" alt="Arteria native studio layers: syntax-highlighted code with karaoke captions, animated hbar and donut charts, frosted glass with outlined variable typography, and transparent RGBA alpha export" width="860">
</div>

<br>

### Formulas, light & million-point art — zero footage

Write mathematical formulas directly in JSON to render up to **2,000,000 points** of light or ink (`points`), per-pixel liquid/SDF shaders (`pixels`), 3D space with camera depth of field and extruded shapes, conic gradients, nine blend modes, animated colour grading, particles assembling marks, `cells` grids, `track` overlays and 20 transitions.

<div align="center">
  <img src="assets/screen-generative.png" alt="Arteria generative formula engine: 1,000,000-point anatomical heart, procedural ink rose on warm paper, bioluminescent 3D jellyfish, and fibrous iris with specular catchlight" width="860">
</div>

<br>

### Four styles

Scaffold a complete, scored, multi-scene film from a short brief or CLI flags with `arteria new --style liquid|signal|editorial|kinetic` in `16:9`, `9:16` or `1:1`, then edit the generated JSON freely.

<div align="center">
  <img src="assets/screen-styles.png" alt="Arteria built-in styles from arteria new: liquid, signal, editorial, and kinetic" width="860">
</div>

---

## Compared

One 5 s, 1080p60 scene (300 frames, x264 `medium`, `crf 20`), whole command from start to finished MP4. Scenes and reproduction script in [`bench/compare/`](bench/compare/):

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmark-dark.svg">
  <img src="assets/benchmark-light.svg" alt="Render time for a 5 second 1080p60 scene: Arteria GPU 1.12 s, Arteria CPU 1.58 s, Remotion 8.0 s, MoviePy 30.8 s" width="820">
</picture>

</div>

| Tool | Fastest | Median | vs Remotion |
| --- | ---: | ---: | ---: |
| **Arteria `--gpu`** | **1.12 s** | 1.24 s | **7.1× faster** |
| **Arteria (CPU)** | **1.58 s** | 1.69 s | **5.1× faster** |
| Remotion 4.0.551 | 8.0 s | 8.7 s | 1.0× |
| MoviePy 2.2.1 | 30.8 s | 40.1 s | 0.26× |

One single frame (`arteria frame --at 2.5`) renders in **0.02 s** using **21 MB** of memory; drawing without encoding runs at **1,034 fps** (`0.29 s` for 300 frames). Full numbers, per-effect SIMD timings, VMAF quality measurements and methodology in [BENCHMARKS.md](BENCHMARKS.md).

---

## Install

**Windows** (x86-64): download [arteria-windows-x86_64-setup.exe](https://github.com/regueiroangel/arteria/releases/latest/download/arteria-windows-x86_64-setup.exe) and open it, or paste this into PowerShell:

```powershell
irm https://raw.githubusercontent.com/regueiroangel/arteria/main/install.ps1 | iex
```

**Linux** (x86-64) and **macOS** (Apple silicon): paste this into a terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/regueiroangel/arteria/main/install.sh | sh
```

Then run `arteria --help`. Videos need `ffmpeg`: the scripts install it where they can and say how where they cannot. Binaries and `SHA256SUMS.txt` are on the [Releases](https://github.com/regueiroangel/arteria/releases/latest) page. The binaries are not signed, so Windows SmartScreen may ask you to confirm the first run of the installer.

To uninstall: **Settings → Apps → Installed apps** on Windows, `rm -r ~/.local/share/arteria ~/.local/bin/arteria` elsewhere.

<details>
<summary><strong>Build from source</strong> (Linux, macOS, or cross-emit LLVM IR for Windows)</summary>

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

</details>

---

## Usage

```sh
# Generate a complete scored video from a short brief
bin/arteria new --style liquid --name "Tidepool" \
  --line "Backups that explain themselves" \
  --point "bolt: Restores in seconds" --figure "4.2x=faster restores" \
  --link tidepool.dev -o tidepool.json
bin/arteria new --from examples/brief.json --style signal -o brief.json

# Lint, preview, score and render
bin/arteria check examples/showcase.json          # validate JSON & catch layout warnings
bin/arteria sound examples/sound.json -o sound.wav # hear the score alone and list every cue
bin/arteria frame examples/effects.json --at 1.5 -o frame.png
bin/arteria sheet examples/effects.json -o sheet.png
bin/arteria render examples/effects.json -o effects.mp4

# Pro formats & transparent alpha
bin/arteria render examples/effects.json -o effects.webm --format webm   # --format mov, png; --gpu for NVENC
bin/arteria render examples/effects.json --alpha -o overlay.mov          # ProRes 4444 with alpha
bin/arteria render examples/effects.json --alpha -o overlay.webm         # VP9 yuva420p
bin/arteria frame examples/effects.json --at 1.5 --alpha -o still.png    # transparent PNG
```

Tests and per-effect frame benchmarks:

```sh
. ./env.sh && cd engine && blood test
. ./env.sh && cd engine && blood bench --samples 11
```

### As a library

The engine in `engine/` is a Blood package; the command line in `engine/cli/` uses it.

```sh
blood pkg add github:regueiroangel/arteria --path engine --name arteria
```

`blood pkg add` prints the access lines to paste into your `package.blood`.

---

## Bundled Agent Skills

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/workflow-dark.svg">
  <img src="assets/workflow-light.svg" alt="The Agent Loop: Brief and Skills to scene.json, arteria check, arteria sheet, and arteria render" width="860">
</picture>

</div>

<br>

The repository ships ten bundled skills: the complete engine guide [`SKILL.md`](SKILL.md) and nine craft skills in [`skills/`](skills). All ten are auto-discovered inside the repository from both `.claude/skills/` and `.agents/skills/` via relative symlinks, and are bundled beside the binary in release downloads.

| Skill | Focus |
| --- | --- |
| [`arteria`](SKILL.md) | Full engine reference: JSON schema, layers, formulas, gradients, frosted glass (`backdropBlur`), outlined type (`stroke`), shadows, `post.grade`, sound and CLI commands. |
| [`film-director`](skills/film-director) | Direct, animate, score and review a film end to end: narrative arc, scene rhythm, visual coherence, continuous cuts, camera discipline and the review loop. |
| [`product-launch`](skills/product-launch) | Short product and feature films: opening on the real product, factual copy from real assets, shot tables, `arteria new` scaffolding, multi-aspect delivery and pre-export checks. |
| [`showreel-trailer`](skills/showreel-trailer) | Fast capability trailers and sizzle reels: live show-don't-tell proof in every cut, cold open hooks, rapid-fire montage, quiet breath and 120–132 BPM title drops. |
| [`data-stories`](skills/data-stories) | Numbers, counters, benchmarks and live telemetry: shared zero baselines, zero-jitter `tabular` numerals, benchmark bars, live `plot` curves and `{data.*}` readouts. |
| [`shot-book`](skills/shot-book) | Eight copy-pasteable compositions and a transition pairing table: glass sweep, outline-to-solid type, tilted glass cards, CLI proof, formula canvas, particle assembly, bloom and closing lockup. |
| [`motion-feel`](skills/motion-feel) | Timing, weight and depth craft: eased entrances, 3–6 frame staggers, five-pass depth separation, shutter motion blur, camera continuity and reusable JSON patterns. |
| [`art-direction`](skills/art-direction) | Visual identity and material taste: 60/30/10 palette balance with four curated pairings, typographic weight and outline contrast, tactile surfaces and pre-render visual audit. |
| [`kinetic-type`](skills/kinetic-type) | Type-led motion: variable `flex` weight and width, per-letter choreography, masks, outlined-to-solid reveals, sizing, reading time and beat-locked timing. |
| [`sound-score`](skills/sound-score) | Procedural score and reactive visuals: mood, tempo, key, motif, per-bus mix, energy curves, cue placement, voiceover ducking, `onBeat` and beat formulas. |

---

## What it draws

Text (with a variable `flex` font whose weight and width animate letter by letter), syntax-highlighted `code` cards, animated `chart` layers (`hbar`, `bar`, `donut`), word-timed `captions`, rects with `backdropBlur` frosted glass, SVG paths that draw themselves or morph, line charts from data, images, video clips and particles — including particles that gather into text, an SVG path or a picture. Up to two million points of light or ink, and pixel-by-pixel shaders from formulas written directly in JSON. All of it in 3D space with camera depth of field, extruded shapes and shadows on every layer type. Linear, radial and conic gradients, nine blend modes, blur, glow, bloom, grain, colour grading, masks, motion blur, springs, loops, copies, `cells` grids, `track` frames and twenty transitions. A built-in procedural score with moods, keys, motifs, per-bus mix, scene energy curves and beat-reactive layers and formulas. Output as MP4, WebM, Apple ProRes 4444 MOV or PNG sequences, with transparent `--alpha` export for WebM, MOV and PNG.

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

---

## Limits

- 3D means flat sheets and extruded shapes: no 3D mesh models, no side textures, no cast shadows between objects.
- No emoji, no right-to-left or complex scripts, no `.otf` fonts. Only the built-in `flex` font has variable weight and width.
- Music and effects are synthesised in the engine (no sampled instruments). Bring your own tracks and voices with `audio` (`"duck": true` ducks the score under speech).
- No user-defined templates in JSON beyond `repeat` and `styles`; the four `arteria new` styles are built in.
- Video clips are unpacked to disk during rendering: up to 190 MB per second of full-screen 60 fps footage.
- Roughly half of render time is x264 encoding. `--gpu` hands that half to an NVIDIA card: about a third faster, at ~1.7× the file size.
- `check` checks bounding boxes and glyph coverage; it does not judge contrast or composition — inspect the contact sheet.
- Tested on Linux x86-64 and, in CI, Windows x86-64. Built against Blood 0.0.30.

## Documentation

- [SKILL.md](SKILL.md) — complete guide for agents: every field, effect, and craft checklist
- [`skills/`](skills) — full 10-skill bundle (auto-discovered from `.claude/skills/` and `.agents/skills/`)
- [BENCHMARKS.md](BENCHMARKS.md) — measurements, VMAF quality tests and reproduction scripts
- [DECISION.md](DECISION.md) — design decisions, why Blood, and what was left out
- [video/STORYBOARD.md](video/STORYBOARD.md) — plan for the launch film
- [CHANGELOG.md](CHANGELOG.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md)

## The name

*Arteria* is Spanish for artery — where the red comes from, and a nod to [Blood](https://github.com/anomalyco/blood). Arteria was called `bloodyframes` until 23 December 2026.

## Credits & license

[MIT](LICENSE). See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for bundled fonts (Archivo, Inter, JetBrains Mono — SIL OFL) and Blotion (MIT, in `bench/blotion`).

- Built-in music and effects are synthesised in the engine with no samples. The launch film's score in [`video/sound/score.py`](video/sound/score.py) is also synthesised from scratch with numpy, CC0.
- The game footage in `examples/promo` and `video/media/keys.mp4` belongs to the author of Under the Keycaps.
