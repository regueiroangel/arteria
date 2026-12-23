# Storyboard of the launch film: "One drop"

48 seconds, 1920x1080, 60 fps, 26 shots. A drop of blood opens the film as a play button, runs through an artery, grows into whatever the engine can draw and lands as the name. *Arteria* is Spanish for artery, and its first three letters are ART.

There is no footage, no picture and no 3D model in it. Every image is a formula written in the JSON (`points` and `pixels` layers), and the film says so.

## Rules

- **Palette:** bone `#f4ebdf`, ink `#0a0708`, arteria red `#e3142b`, and black and white. Red is always the blood. Shots change between light on black and ink on bone, so each cut is a change of polarity.
- **Type:** Archivo (`flex`) for everything that is said, one short line at a time. JetBrains Mono only for code.
- **Clock:** 150 beats a minute. A beat is 0.4 s, or 24 frames; a bar is 1.6 s; a heartbeat is two beats. All cuts fall on a beat.
- **Figures:** only measured ones, read from `bench/compare/results.json` and `data/numbers.json` by `build_film.py`. Where each comes from is in [BENCHMARKS.md](../BENCHMARKS.md).
- **Words:** what somebody must read is at least 45 px high and titles at least 90, so that it reads on a phone without sound.

## Shots

| Time | On screen | What it is for |
|---|---|---|
| 0–1.6 | "An AI made this film." A play button of blood is there in frame 0. The last word rolls through text, image and app while the blood becomes lines, a picture and an icon. A frame locks on it, it is pressed, it swallows the camera. | Says what this is before anybody can scroll on, with a change every 0.18 s. |
| 1.6–2.4 | "No camera." Ink bursts on black. | What is missing, in one blow. |
| 2.4–3.2 | "No footage." The same burst on bone. | The second blow, with the light turned round. |
| 3.2–6.4 | "One text file." The picture falls apart into signs, and they are the film's own JSON. It curls into a tube. | What the film is made of. |
| 6.4–9.6 | The tube is an artery, with its cells. | The first journey. No words. |
| 9.6–16 | Eye, rose, jellyfish, tree, a bar each, with its name and one line of its formula | What a formula can be. |
| 16–19.2 | Butterfly, sea, galaxy, chaos, half a bar each | The same, twice as fast. |
| 19.2–20.8 | Shell, moon, knot, sunflower, helix, wave, blossom, star, 0.2 s each | The rush, up to the cut. |
| 20.8–27.2 | Silence. A heart that beats. "1,000,000 points." "One formula." | The breath in the middle, and the best picture. |
| 27.2–32 | "The same video, in real time." Three bars of blood fill at the speed each tool really has: Arteria 1.7 s, Remotion 8.0 s, MoviePy 30.8 s. Arteria's is full after a third of the shot. The music stops there, and the others are still at it while people read. | Fast. |
| 32–36.8 | A small drop with its figure, 3.8 MB, alone for a second and a half. Then the camera draws back: two drops, drawn to scale by area: Arteria, 3.8 MB plus ffmpeg; Remotion and its browser, 798 MB. | Light. |
| 36.8–40 | "Draws 880 frames a second." A drop lands and stands as a crown. | Fast enough to stop time. |
| 40–48 | A drop falls and is ART. It runs on and is ARTERIA. "Motion graphics from a JSON file." "Free and open source." | The name, what it is, and a still end. |

## Sound

`sound/score.py` makes all of it with numpy: no samples, no presets. CC0. One piece in D minor, whose rhythm is a heart. The picture is fast, so the music is not: drums at half speed, long low notes, cellos, horns and a choir of men, and a theme of two broad notes to a bar. It reads the times from `sound/cues.json`, which `build_film.py` writes, so a picture that moves takes its sound with it.

- The first frame has a stroke, and one low string runs under the whole claim. The wheel of words ticks and the liquid gulps.
- Each picture of the gallery has a colour of its own: a harp for the petals of the rose, bubbles for the jellyfish, low plucked strings that climb with the branches, wings, a wave, glass for the stars, broken digits for the chaos.
- There is nothing at all before the drop at 9.6, the heart at 20.8 and the name at 40.4.
- The eight quick pictures at 19.2 pass over one long chord, with a drum for each.
- When the race is won the drums and the bass stop, about 9 dB down. A clock ticks for the programs that are not done yet, with a heart and a piano, until the crown.
- At the name, where the harmony should fall back to D minor, it goes to B flat, then C, then D major.
- -14.0 LUFS, true peak -1.6 dB, measured on the MP4.
