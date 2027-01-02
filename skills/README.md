# Bundled Agent Skills

Arteria ships ten agent skills that teach an agent to make motion films from a compact JSON scene file. Each skill is a folder with a `SKILL.md` carrying standard Agent Skills YAML frontmatter (`name`, `description`). They work in Claude Code, Codex, OpenCode, Antigravity and any other agent that reads the Agent Skills convention.

## Catalog

| Skill | Where | Read it when | What it covers |
|---|---|---|---|
| **arteria** | [`../SKILL.md`](../SKILL.md) | Always, before writing any scene | The complete engine reference: JSON schema, layers, `animate`, `enter`/`exit`, formulas, cells, tracking, space, gradients, frosted glass (`backdropBlur`), outlined text (`stroke`/`strokeWidth`), shadows, blends, `post.grade`, sound, every CLI command and output format. |
| **film-director** | [`film-director/SKILL.md`](film-director/SKILL.md) | Directing a complete film end to end | Narrative arc, scene rhythm and beat budget, one visual world, continuous motion across cuts, camera discipline, and the `check`, `sheet`, `frame`, `sound`, `render` review loop. |
| **product-launch** | [`product-launch/SKILL.md`](product-launch/SKILL.md) | Making a product launch, feature film or social cutdown | Opening on the real product from frame 0, factual copy from real assets and captures, a shot table before authoring, `arteria new` scaffolding, polish, multi-aspect delivery (`16:9`, `9:16`, `1:1`) and pre-export verification. |
| **showreel-trailer** | [`showreel-trailer/SKILL.md`](showreel-trailer/SKILL.md) | Cutting a fast capability trailer, sizzle reel or high-energy promo | Show-don't-tell proof in every cut, cold open hooks, escalating state rhythm (establishing beats, rapid-fire montage, quiet breath, final title drop), beat-locked cuts at 120–132 BPM, number punches and review discipline. |
| **data-stories** | [`data-stories/SKILL.md`](data-stories/SKILL.md) | Animating numbers, counters, benchmarks, charts or live telemetry | Length and position over angle or area, shared zero baselines, zero-jitter numerals (`tabular`, intentional `decimals`, `motionBlur: 0`), benchmark bars, live `plot` curves with `{data.*}` readouts, and honest sources. |
| **shot-book** | [`shot-book/SKILL.md`](shot-book/SKILL.md) | Planning individual shots or reaching for a ready composition | Eight native Arteria compositions: frosted glass sweep, outline-to-solid type, tilted glass cards over conic light, product and CLI proof framing, beat-driven formula canvas, particles assembling a mark, colour-grade bloom, closing lockup, plus a transition pairing table. |
| **motion-feel** | [`motion-feel/SKILL.md`](motion-feel/SKILL.md) | Tuning how a film moves or making motion feel less generic | Easing choices with `linear` reserved for steady drifts, sibling and letter staggers, building depth in five passes, shutter motion blur 0.35–0.55, camera continuity and reusable JSON motion patterns. |
| **art-direction** | [`art-direction/SKILL.md`](art-direction/SKILL.md) | Defining visual identity, palette, type or material feel | 60/30/10 colour balance with four curated Arteria palettes, typographic weight and outline contrast, tactile surfaces (matte paper, glossy liquid, frosted glass, soft light), and a pre-render visual audit. |
| **kinetic-type** | [`kinetic-type/SKILL.md`](kinetic-type/SKILL.md) | Type is the main character | Embedded `flex` variable font (`weight`, `width`), per-letter choreography, masks, gradient fills, blend modes, shadows and glow, `stroke`/`strokeWidth` hollow-to-solid reveals, counters, beat timing, `post.grade`. |
| **sound-score** | [`sound-score/SKILL.md`](sound-score/SKILL.md) | The film needs music, cues or beat-reactive motion | The four moods, `tempo`, `key`, `motif`, per-bus mix, energy curves, auto and explicit cues, layer and scene cues, external audio with ducking, `onBeat`, and formula `beat`/`bar`/`hit`/`energy`. |

### How to combine them

- **Unknown engine field?** Start with `arteria` (`../SKILL.md`).
- **Whole film, end to end:** `arteria` + `film-director`, then `motion-feel` for the movement system, `art-direction` for palette, type and materials, `shot-book` for specific shots, and `sound-score` for the score.
- **Product launch film:** `arteria` + `product-launch` + `art-direction` + `shot-book` + `sound-score`; add `kinetic-type` when type carries the beats.
- **Capability trailer or sizzle reel:** `showreel-trailer` + `shot-book` + `motion-feel` + `sound-score` + `data-stories` for number punches.
- **Metrics, benchmarks or live data:** `data-stories` + `art-direction` + `sound-score`; add `showreel-trailer` for rapid benchmark cuts.
- **Brand reel or promo:** `art-direction` + `shot-book` + `motion-feel` + `sound-score`.
- **Motion feels robotic or generic:** `motion-feel` first (easing, stagger, depth passes, motion blur), then `shot-book` for compositions and `art-direction` for taste.
- **Type-led piece:** `kinetic-type` + `motion-feel` + `sound-score` for on-beat motion.
- **Score-led piece:** `sound-score` + `film-director` for the visual arc.
- **One specific shot:** `shot-book` and its transition pairing table, checked against `motion-feel`.

## Auto-discovery

Inside this repository, relative symlinks expose every skill in **both** `.claude/skills/` and `.agents/skills/` so Claude Code and other Agent Skills clients find them automatically:

```
.claude/skills/
├── arteria/
│   └── SKILL.md -> ../../../SKILL.md
├── film-director -> ../../skills/film-director
├── product-launch -> ../../skills/product-launch
├── showreel-trailer -> ../../skills/showreel-trailer
├── data-stories -> ../../skills/data-stories
├── shot-book -> ../../skills/shot-book
├── motion-feel -> ../../skills/motion-feel
├── art-direction -> ../../skills/art-direction
├── kinetic-type -> ../../skills/kinetic-type
└── sound-score -> ../../skills/sound-score

.agents/skills/
├── arteria/
│   └── SKILL.md -> ../../../SKILL.md
├── film-director -> ../../skills/film-director
├── product-launch -> ../../skills/product-launch
├── showreel-trailer -> ../../skills/showreel-trailer
├── data-stories -> ../../skills/data-stories
├── shot-book -> ../../skills/shot-book
├── motion-feel -> ../../skills/motion-feel
├── art-direction -> ../../skills/art-direction
├── kinetic-type -> ../../skills/kinetic-type
└── sound-score -> ../../skills/sound-score
```

- **Claude Code:** discovers `.claude/skills/<name>/SKILL.md` automatically when working inside the repository. The `arteria` skill points at the root `SKILL.md`; the other nine point at their folders under `skills/`.
- **Codex, OpenCode, Antigravity and other Agent Skills clients:** all read the same `SKILL.md` + YAML frontmatter format. Point the agent at `skills/<name>/SKILL.md` directly, or let it discover the `.agents/skills/` (or `.claude/skills/`) symlinks. Both trees point at the same ten `skills/` folders.
- **Outside the repository (installed release):** `skills/` ships beside the binary and examples; pass the folder or read `skills/<name>/SKILL.md` directly.

Verify the symlinks resolve:

```sh
head -n 4 .claude/skills/*/SKILL.md .agents/skills/*/SKILL.md
```

## Conventions every skill follows

- Clean YAML frontmatter with `name` and `description` only.
- Concrete, copy-pasteable Arteria JSON verified against the engine schema, with no invented fields.
- Commands are real CLI commands: `arteria new`, `arteria check`, `arteria sheet`, `arteria frame`, `arteria boxes`, `arteria sound`, `arteria render`.
- Output formats: `mp4`, `webm`, `png`; aspects: `16:9`, `9:16`, `1:1`; styles for `arteria new`: `liquid`, `signal`, `editorial`, `kinetic`; sound moods: `warm`, `epic`, `club`, `ambient`, `none`.
- Every skill is written in Arteria's own terms and uses only the native scene model.
