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
- **Out:** drawing on a GPU (it would tie the program to drivers, most servers and containers where agents work have no card, and the pixels would differ from one machine to the next; drawing is already about half of the render), imported 3D models, textures on extruded sides, expressions or code in the JSON (the file stays data; a script can write it).

**The film shows fewer effects than the engine has.** The first version used them all and explained nothing. The one that stayed explains what was made and uses an effect only where it is the subject.

**GPU encoding is an option, `--gpu`, not the default.** NVENC finishes a third sooner, but its file is 1.7 times as big for the same VMAF, and a file is rendered once and downloaded many times.

**x264 `medium`, `crf 20`, `tune animation`** rather than a slower preset: `slow` saves 2 % more and takes 40 % longer, `veryfast` loses quality for nothing. Table in BENCHMARKS.md.
