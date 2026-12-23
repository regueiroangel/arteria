# Decisions

## Gate: is Blood worth it?

Yes. On the same job, with the same algorithm and the same 16 threads, Blood draws 2.1 times faster than parallel Python, makes a loose frame 3.2 times faster and uses 37 % less memory while drawing. The caveat: the finished MP4 is only 1.3 times faster, because x264 alone takes 3.5 s of it whatever draws the frames. Figures in [BENCHMARKS.md](BENCHMARKS.md).

## Blotion or from scratch?

From scratch. [Blotion](https://github.com/OxFrancesco/blotion) (MIT) is short and clear, but its base is a different one:

- **Its scene is a Blood program that is compiled**, not a JSON file. JSON with errors that name the field is the heart of this project, and nothing in Blotion helps with it.
- **Missing:** pictures, opacity on text and clips, rotation and scaling, transitions, blur. Those are most of phase 2.
- **It draws straight into YUV 4:2:0**, so positions snap to even pixels and slow movements shake.
- **Its text needs the `ui` toolkit, wgpu and Vulkan**, with a list of system libraries, and `ui` built from source at one exact version. That is a lot to ask of a machine that only runs an agent.
- **It was slower on the trailer** than the Blood prototype (5.55 s against 5.19 s) while doing less: no blur, bloom, vignette or title pop.

What would have been left is the loop that sends frames to ffmpeg. Three ideas come from it, with thanks: a frame depends only on its number, values are keyframe tracks, and frames reach the encoder already in its own colour format.

## Arteria: what to add, and what to leave out

The question was what a professional motion graphics film needs that the first engine could not do. Each candidate was judged by how much a viewer notices it and what it costs per frame.

- **In:** motion blur, 3D with extrusion, a variable font that moves, paths that draw and morph, masks, glow and bloom, particles, springs, clipping with round corners. Motion blur and the variable font are what one notices most, in every movement of the film.
- **Out:** drawing on a GPU (it would tie the program to drivers, most servers and containers where agents work have no card, and the pixels would differ from one machine to the next; drawing is already about half of the render), imported 3D models, textures on extruded sides, expressions or code in the JSON (the file stays data; a script can write it; formulas came later, see below).

**The film shows fewer effects than the engine has.** The first version used them all and explained nothing. The one that stayed explains what was made and uses an effect only where it is the subject.

**GPU encoding is an option, `--gpu`, not the default.** NVENC finishes a third sooner, but its file is 1.7 times as big for the same VMAF, and a file is rendered once and downloaded many times.

**x264 `medium`, `crf 20`, `tune animation`** rather than a slower preset: `slow` saves 2 % more and takes 40 % longer, `veryfast` loses quality for nothing. Table in BENCHMARKS.md.

## Formulas in the JSON

The rule was that the file holds data and no expressions. `points` and `pixels` break it on purpose. A million points cannot be written down in a file, and a script that writes them out would make gigabytes of JSON for one second of video. The formula is the short form of that data.

It is kept small so that the rest of the rule holds:

- **Only numbers.** A formula sets the place, size and colour of its own points or pixels. It cannot read files or touch another layer, and loops have a fixed number of rounds, so it always ends.
- **Same picture every time.** Random numbers and noise depend on the point, not on the clock or the machine.
- **Errors like any other field.** `check` names the layer, the line and the word.
- **Everything else stays data.** Positions, colours and times of ordinary layers do not take formulas: a script that writes the JSON is still the way.
