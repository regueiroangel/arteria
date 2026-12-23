# Measurements

Laptop with an Intel i7-13620H (16 threads), an RTX 4050 Laptop GPU, 15 GB of memory, Fedora 45, Blood 0.0.19, ffmpeg 9.0.3. Medians unless it says otherwise. The laptop was in use, so the same command can differ by 10 to 15 % from one hour to the next, and more when memory runs out.

## The figures in the film

`video/build_film.py` reads them from `bench/compare/results.json` and `video/data/numbers.json`. None is typed in.

| On screen | Where it comes from |
|---|---|
| "1.7 s", "8.0 s", "30.8 s" | The table below, fastest run of each. The bars fill at that speed: the shot is in real time |
| "3.8 MB" | Size of `bin/arteria`: 3,754,400 bytes. ffmpeg is apart, and the film says so |
| "798 MB", Remotion and its browser | What it needs on the disk for the same scene: its `node_modules`, 494,742,858 bytes, and the headless Chromium it draws with, 303,480,141 bytes. The two drops have those areas |
| "Draws 880 frames a second" | The 300 frames of the scene below with `render --draw-only`, start to finish, fastest of ten: 0.34 s. The middle one took 0.52 s, or 580 a second. It is a simple scene and nothing is encoded; with the MP4 it is 180 a second |
| "1,000,000 points" | `count` of the heart in `video/arteria.json` |

The film itself is a much heavier scene than the one in the table: most of its shots have half a million points or more. On the same laptop with little else running (one run each unless it says otherwise):

| The film, 48 s, 2,880 frames | |
|---|---|
| `render`, with sound | 72.5 s and 76.5 s, two runs |
| `render --draw-only`, 16 threads | 50.7 s |
| `render --draw-only --jobs 1` | 373 s |
| Typical frame, one thread | 99 ms |
| Slowest frame, one thread | 2.7 s, at 1.28 s: the liquid swallows the camera, with motion blur |

The times of all frames are in `video/data/ms.json`; the row with one thread is their sum. The shots with figures (27.2 to 40 s) were timed again when they became longer, the other frames are from the run before. With other programs on half of the processor the `render` of an earlier cut, 41.6 s long, took 145 s.

## Against other tools

One scene of five seconds, 300 frames of 1920x1080, made in each tool: a title that comes in word by word, a card with a shadow that travels, a counter and a bar. No motion blur, because not every tool has it. The time is that of the whole command, from start to finished MP4. All encode with x264 `medium`, `crf 20`. Scenes and script in `bench/compare/`; `run.sh TOOL` repeats it, and the runs are in `results.json`.

| Tool | Fastest | Median | All runs, in order |
|---|---|---|---|
| Arteria | 1.7 s | 1.9 s | 2.0, 1.7, 1.7, 6.3, 1.8, 1.8, 2.1, 2.1, 1.9 |
| Arteria `--gpu` | 1.3 s | 1.5 s | 1.5, 1.5, 1.3 |
| Arteria, drawing only | 0.34 s | 0.52 s | 0.34, 0.57, 0.62, 0.76, 0.43, 0.40, 0.39, 0.49, 0.55, 0.54 |
| Remotion 4.0.551 | 8.0 s | 8.7 s | 16.9, 8.0, 9.2, 10.4, 8.2, 8.0 |
| MoviePy 2.2.1 | 30.8 s | 40.1 s | 40.1, 30.8, 45.0 |

- All were measured on 23 December 2026 while other programs used about half of the processor. That is why the runs differ so much and why the film shows the fastest of each: it is the one that was disturbed least. By medians the order and the rough distance are the same.
- Arteria ran more often than the others, which gives it a better chance of a quiet moment. No run was left out.
- Remotion starts a browser and bundles the scene in each command. That is part of the wait, but in a longer film it weighs less, so the factor would be smaller. With 16 tabs it was slower on an earlier day (14.9 s, against 8.7 s without).
- MoviePy draws with one process. Someone who splits the work by hand gets more out of it.
- Arteria's scene is a kind of scene it is made for. Remotion can draw anything a browser can.
- One frame of the scene (`frame scene.json --at 2.5`) takes 0.03 s and 20 MB of memory at most.

## GPU

`--gpu` lets NVENC encode. The drawing stays on the CPU, so the card saves only the encoding.

| The film of v12 (40 s) | Render | MP4 | VMAF mean / worst 1 % |
|---|---|---|---|
| x264 `medium` `crf 20` (default) | 14.2 s | 8.0 MB | 97.42 / 96.08 |
| `--gpu` (NVENC `p4`, `cq 26`) | 9.3 s | 13.8 MB | 97.50 / 95.71 |
| NVENC `p7`, `cq 26` | 11.7 s | 13.1 MB | 97.48 / 95.67 |
| NVENC `p7`, `cq 30` | 11.6 s | 9.8 MB | 96.82 / 94.36 |
| x264 `veryfast` `crf 20` | 11.5 s | 7.8 MB | 96.54 / 94.69 |

A third sooner, but 1.7 times the size for the same quality. That is why it is an option and not the default.

## Size of the MP4

A 12 s excerpt of the first Arteria film, against a lossless copy. `bench/x264.sh REF NAME ARGS` repeats a row.

| x264 | MP4 | VMAF mean / worst 1 % |
|---|---|---|
| `medium` `crf 16` (the old default) | 18.79 MB | 98.84 / 93.45 |
| `medium` `crf 20` | 12.46 MB | 97.91 / 91.06 |
| **`medium` `crf 20` `tune animation`** (the default now) | 12.27 MB | 98.38 / 92.45 |
| `slow` `crf 20` | 12.06 MB | 97.95 |
| `fast` `crf 20` | 13.53 MB | 97.77 |
| `veryfast` `crf 20` | 12.47 MB | 96.33 |
| `tune animation` `crf 21` | 11.14 MB | 98.09 / 91.75 |
| `tune animation` `crf 22` | 10.16 MB | 97.74 / 90.95 |

35 % less than before. The whole of that film went from 32.0 to 20.2 MB.

## The engine, before and after

The launch film as it was at v03 (40 s, 2,400 frames, motion blur everywhere), before and after the speed work. All frames that were compared are the same, pixel by pixel.

| | Before | After |
|---|---|---|
| Drawing only, 16 threads | 10.8 s | 6.6 s |
| Drawing only, one thread | 54.9 s | 38.8 s |
| Whole render | 17.4 s | 13.6 s |
| Drawing a film full of extruded letters | 49.6 s | 12.6 s |

What an effect costs on a full HD frame, one thread (`. ./env.sh && cd engine && blood bench --samples 11`):

| | Median | p95 |
|---|---|---|
| Grid of 100 pictures | 0.82 ms | 0.82 ms |
| Colour split at the edges | 2.24 ms | 2.33 ms |
| Layer with `screen` blending | 1.83 ms | 1.85 ms |
| Bloom | 8.03 ms | 8.17 ms |
| Blurred layer | 2.79 ms | 2.99 ms |
| Grain | 0.63 ms | 0.63 ms |
| One sample of motion blur | 0.21 ms | 0.22 ms |
| Line chart with 2,400 points | 8.89 ms | 9.04 ms |
| Working out a formula for 102,400 points | 0.78 ms | |
| Turning the frame into YUV for ffmpeg | 2.42 ms | 2.42 ms |
| Vignette | 2.33 ms | 2.36 ms |

## Phase 1: the same five seconds, several ways

The job is five seconds of a real game trailer: 300 frames of 1080x1920 with captures, blurred background, bloom, vignette, a sprite and a pixel title. All use x264 `slow`, `crf 15`. The scripts are in `bench/`, the raw results in `bench/results/phase1.jsonl`; `bench/phase1.sh` repeats them.

| Version | MP4 | Drawing only | One loose frame | Peak memory: MP4 / drawing / frame |
|---|---|---|---|---|
| The trailer's script (one thread) | 34.31 s | 32.97 s | 0.326 s * | 1146 / 119 / 81 MB |
| Python in parallel (16 processes) | 6.87 s | 4.73 s | 0.326 s | 2058 / 929 / 81 MB |
| **Blood, same algorithm** | **5.19 s** | **2.27 s** | **0.101 s** | 1700 / 584 / 26 MB |
| Blotion ** | 5.55 s | not measured | 0.600 s | 1984 / – / 189 MB |
| Python in parallel, better algorithm | 6.34 s | 3.84 s | 0.264 s | 1929 / 902 / 81 MB |
| Blood, better algorithm | 4.02 s | 1.12 s | 0.081 s | 1684 / 566 / 26 MB |
| x264 alone, frames ready | 3.47 s | | | 1112 MB |

\* The script cannot make a loose frame. This is its drawing code called for one frame.
\** Blotion does less: no blur, bloom, vignette or title pop, because it cannot.

### What comes from Blood and what from the design

"Better algorithm" is one change, made in both languages: the blurred background is worked out at an eighth of the size.

| | Drawing | MP4 |
|---|---|---|
| Blood in place of Python, same algorithm | 2.1× | 1.3× |
| The better algorithm, in Python | 1.2× | 1.1× |
| The better algorithm, in Blood | 2.0× | 1.3× |
| Both together, against parallel Python | 4.2× | 1.7× |

### Same quality

Against the original's frames: Blood with the same algorithm 64.3 dB PSNR (99.96 % of the samples identical), Blood with the better algorithm 60.5 dB. Both are far beyond what the eye can tell apart.

## The first engine and its film

The first engine (bloodyframes) on its film, now in `video/archive-bloodyframes/source/video.json`: 32 s, 1,920 frames of 1920x1080, x264 `medium`, `crf 16`. Raw results in `bench/results/engine.jsonl`.

| | Median | Range | Peak memory |
|---|---|---|---|
| `render` to MP4 | 14.9 s | 14.4 to 15.5 | 1753 MB |
| `render --draw-only` | 7.0 s | 7.0 to 7.2 | 791 MB |
| `frame --at 31` | 0.059 s | 0.057 to 0.064 | not measured, too short to sample |
| `frame --at 3`, with 16 clips on screen | 0.75 s | 0.71 to 0.83 | 222 MB |
| `sheet`, 40 frames | 1.7 s | 1.6 to 2.1 | 591 MB |
| `check` | 0.51 s | 0.49 to 0.62 | 149 MB |

## The figures in the first film

| On screen | Where it comes from |
|---|---|
| 0.07 s | `frame --at 31`. Four series gave medians of 0.066, 0.063, 0.059 and 0.059 s. The highest was rounded up. |
| 16 s | `render`. Series of seven gave medians of 15.9, 15.5 and 14.9 s, depending on how hot the laptop was. The slowest was rounded up. |
| 1,920 frames, 1080p | `ffprobe` on the file. |
| 4.73, 2.27 and 1.12 s | "Drawing only" in the first table. **They come from the phase 1 prototype (`bench/proto`), which draws this trailer and nothing else, not from the finished engine.** The video says "Drawing". For a finished MP4 the gain is 1.3× and 1.7×. |
| 2.1× and 4.2× faster | 4.731 / 2.270 and 4.731 / 1.124. |
