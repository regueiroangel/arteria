# Changelog

## 0.2.0, pictures from formulas (23 December 2026)

### Engine

- **`points`:** up to two million points of light or ink, each where a formula puts it, with depth, surfaces that hide what is behind them, and letters in place of dots.
- **`pixels`:** a picture worked out pixel by pixel. The formula can ask how far a place is inside a text or a path and how high it would stand if it was blown up, which is how letters become liquid.
- **The formula language** behind both: assignments, loops, functions, noise. It runs on eight points at once and works out only once what never changes. A line it does not understand is an error of `check`, with the word.
- **`cells`:** a layer, the whole picture or a transition as a grid of glyphs, dots, squares, bars or plain colour.
- **`track`:** frames that follow a layer, or each of its letters, and say where it is.
- **`tear` and `smear`** in `post`, and `form.grid` for particles in straight rows.
- **`examples/formulas.json`:** one of each.
- The other examples come out pixel for pixel the same as before. The program grew from 3.5 to 3.8 MB.

### Launch film, v15 to v17: "One drop"

A new film; nothing of the old one is left but its colours and its typeface. v14 explained the engine on a page. This one is made to be watched: everything in it is a formula, the score is a piece of music with its own theme, and the first second changes every 0.18 s. The figures about Arteria are new measurements against Remotion and MoviePy, and its size on the disk. See the [storyboard](video/STORYBOARD.md). `video/build_film.py` now writes the scene file and the times of the sounds. v16 stops for the figures: the music pauses when the race is won, and the three shots with numbers last twice as long (48 s in all). v17 has the same picture with a deeper and slower score: the band plays about an octave lower and at half the speed, with long notes in place of sixteenths.

## 0.1.0 (23 December 2026)

- First release: downloads for Linux x86-64, macOS (Apple silicon) and Windows x86-64, a Windows installer, and one-line install scripts.
- The engine is a Blood library (`engine/`); the `arteria` command is its own package (`engine/cli/`).

## Windows (23 December 2026)

- CI builds and tries `arteria.exe` for Windows x86-64.
- Paths with `\` and drive letters work for the scene file and for the files it names.
- Text files with Windows line endings show without stray characters.

## Arteria (23 December 2026)

The project was called bloodyframes. Folder, command, package, docs, tests and examples now say Arteria. The first film and its ten versions are in `video/archive-bloodyframes/`.

### Engine

What the audit found missing for a professional film, and what was added:

- **Space:** `z`, `rotateX`, `rotateY` on every layer, a camera per scene with perspective, depth of field and fog, `extrude` for text, rects and paths with lit sides, `sort` by depth.
- **Light:** `blur`, `glow`, blend modes (`add`, `screen`, `multiply`, `difference`), `mask` with any layer (also inverted), and for the finished picture `bloom`, `vignette`, `aberration`, `grain`.
- **Motion:** motion blur, springs in three strengths, `elastic` and `circ` curves, looping and ping-pong keys, `wiggle`, `follow` along a path, `repeat` with steps, delays and scatter.
- **Type:** a variable font (`flex`: weight 100 to 900, width 62 to 125, both can move), `letters` that move each letter by itself, text along a path, gradients over text.
- **Shapes:** SVG paths with `trimStart`/`trimEnd`, dashes, taper, `morph`, and `plot`, a line chart from data with a moving `tip`.
- **Particles:** streams along a path, bursts, and forms that gather into a text.
- **Transitions:** `iris`, `slant-left/right`, `blinds-left/right`.
- **Data:** `data` lists, `{data.name}`, `{frame}` and `{time}` in texts; `--timings` writes how long each frame took.
- **Check:** `"check": false` for what is wrong on purpose; it knows that a clip cuts things off; "half on and half off" only counts the last thing drawn below a letter.
- **Groups** fade as one picture, can have round corners, and a still group is no longer smeared because something in it moves.
- **`render --gpu`:** encodes on an NVIDIA card (NVENC). A third sooner, a bigger file. The default stays on the CPU.
- **`bench/compare/`:** one scene in Arteria, Remotion and MoviePy, with the script that times them.
- **MP4 size:** default `--crf 20` with x264 tuned for drawn pictures. A third smaller than before with nearly the same VMAF.
- **Speed:** motion blur adds up in strips that fit the cache, runs of whole pixels are filled eight at a time, shadows and extruded sides are cheaper. The final film drew in 10.8 s before this work and in 6.6 s after it, pixel for pixel the same.

Found by an agent that had read only `SKILL.md` and made `examples/tidepool` with it, and fixed: a clip of no width showed everything; a clip whose `w` or `h` is only in `animate` was refused; `flex` had no accents, `€` or `°`; `boxes` left out layers with `"check": false`; seven gaps in the guide.

### Launch film

**First attempt, "pulse"** (`video/archive-pulse/`, v01 to v03): 36 s of blood cells, big words and effects. The person it was made for wanted it cleaner, without slogans, and to explain what was made. It was dropped.

**The film** (`video/versions/`): one page, one card. In every review a new agent without context got the finished MP4 cut into pictures and was asked for what would stop a professional from publishing it.

| Version | What the review or I found | What changed |
|---|---|---|
| v01, v02 | Important: the chart had no scale. Small: list and panels of different height, ghost digits in the counter. | Scale, names for median and slowest. **Engine:** still groups are not smeared; `motionBlur` per layer. |
| v03 | (mine) The counter jumped when it got a digit more. | Anchored, layout on a grid. |
| v04 | Review 1: no important problems, 8/10. | Warning text larger, less waiting. |
| v05 | Review 2: no important problems, 8/10. | "Clips" panel, headline and terminal earlier, ffmpeg is named. |
| v06, v07 | Review 3: no important problems, 8/10. Small: a still opening, a dense chart, an off-palette 3D panel. | |
| v08 | (mine) The name of the slowest frame ran into the next peak. | Second line half a second sooner, chart half a second longer, "13 ms" three times as large, a phone in the film's colours, how much of the render is drawing. |
| v09 | Review 4: no important problems, 7.5/10. Small: heart, circle and star look like a test. | The label avoids peaks. |
| v10, v11 | Review 5: no important problems, 8/10. Small: the "Video" panel looked like one more chart. (mine) Sound peaked at -0.6 dB. | A download button for shapes, light on the glass, a dot on the slowest frame, the fix 0.5 s sooner, larger notes. Peak -1.2 dB. |
| v12 | (mine) The "Video" panel had no footage, "44 s" was missing its median, and the last list said little. | Real footage with a caption, the total beside the median, larger second line, "SKILL.md teaches them to use it." |
| v13 | Asked for: the time with the GPU, the time on the CPU, and other tools. | Two figures that race against the 42 s of the film; one scene in three tools. 42 s long. |
| v14 | Review 6: no important problems, 8/10. Small: the grey bars had no name, "44 s" and "8.3 s" seemed to disagree, "GPU encodes" read badly. | "A full bar is the 42 s this video lasts", "The GPU only encodes", "typical frame"; smaller figures with more air. |

## bloodyframes (before)

Ten rounds. In each one the video was rendered, its contact sheet and doubtful frames were looked at, and a new agent with no context watched the frames as someone scrolling X on a phone without sound. The worst faults were fixed, in the engine when the scene file could not fix them. Every version is in `video/archive-bloodyframes/` as MP4 and JSON.

| Version | What the viewer or I found | What changed |
|---|---|---|
| v01 | Code ran out of its panel. "0.12 s" and a headline were cut at the right edge. The Python comparison made no sense because Blood was never explained. | First version, 32 s. |
| v02 | "It built the engine too." was cropped on both sides. The trailer covered a headline. The bug story could not be read. | **Engine:** `fitWidth`; `lines` finds code by its words and removes the shared indent. **Video:** a scene about a real bug, the trailer inside the race. |
| v03 | Nobody could tell who won the race. A card covered the code. | **Engine:** `check` warns about covered text and text at the edge. **Video:** the bug scene uses the headline that really was cropped in v02. Larger code. |
| v04 | A headline ran into the game clip. The benchmark was confusing. Little to look at. | **Engine:** covered text is judged letter by letter; a clip that ends keeps its last frame in every command. **Video:** result before the race, "2.1×" and "4.2× faster" labels, "video engine" in place of "engine". |
| v05 | "4.73 s" ran into the picture and a label covered "2.27 s". "Same method, better method" was not understood. | **Engine:** clips are decoded at the size they are shown. **Video:** a card that says what Blood is, a wall of 16 live clips, 30 s. |
| v06 | Serious: "Same job" stood above a row with a different algorithm, which looked like cheating. | **Engine:** clips load in parallel; `check` only judges what stands still, and finds text half on and half off a shape. **Video:** frame tunnel behind the hook, the real one-line fix (`"fitWidth": 1640`). |
| v07 | White text on cream and yellow (found by me). The render time on screen (8.7 s) was no longer true. | **Video:** the race in two steps, a burst of type, footage and charts. |
| v08 | Nothing serious. Minor: the bars start slowly, "the job" is never defined. | **Engine:** a loose frame only reads the clips and pictures it shows (0.45 s down to 0.06 s); pictures blend four channels at once. **Video:** measured figures, no Spanish text inside the trailer clip. `make.sh` stops when `check` has a warning: it had just caught a cut headline. |
| v09 | Nothing serious. Minor: "Why so fast? It is written in Blood" gave the language all the credit while the chart gives half to the algorithm. | **Video:** three bars that start together, each labelled with its algorithm; "It handles" above type, footage and charts. |
| v10 | Nothing serious. Minor: no link at the end, the race outlasts its result. | **Video:** "A new language, Blood, and better algorithms"; the fix stays on screen longer. |

The loop stopped at v10: three rounds in a row found nothing serious, and ten was the limit. The missing link is on purpose, because nothing is published.

v07 has no JSON of its own: it was edited before it was saved. The closest is `v08.json`.

## After the test with a new agent

Between v09 and v10 an agent that had read only `SKILL.md` made `examples/promo/promo.mp4` in four rounds. What it stumbled on was changed:

- "cannot run ffmpeg" appeared when the disk was full. The message now tells the two apart.
- A contact sheet unpacked whole clips at full size. It now unpacks them at twice the thumbnail's size.
- `check` missed a "p" that touched a button. It now counts the tails of letters.
- `check` now says when a clip ends before its layer does.
- New fields: `thousands` for counters, `focus` to choose what a crop keeps.
- Mono sound lost 3 dB. Fixed.
- `--help` and `--at .2` work.
- `SKILL.md` explains volume, the direction of wipes, the `zoom` transition, `crisp` on moving pictures and disk use.

One of these changes made a loose frame three times slower (0.19 s), because it looked at the sound file too. The final measurements caught it; sound is now only looked at by `render` and `check`.
