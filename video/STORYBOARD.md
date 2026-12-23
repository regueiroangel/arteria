# Storyboard of the launch film

42 seconds, 1920x1080, 60 fps. It is a presentation: it says what was made, how it works, what it can draw and how fast it is. No slogans, no decoration that explains nothing.

## The idea

There is one page and one card on it. The card is the video itself. It starts as the whole frame, shrinks into the page next to the file that describes it, changes when the file changes, shows what the engine can draw, gets checked and fixed, and leaves. Nothing else is needed, so nothing else is there.

## Look

- **Page** bone `#f4ebdf`, **words** ink `#140a0c`, **the video** red `#e3142b`. Red is always the video or a figure about it. The name Arteria is Spanish for artery, which is where the red comes from.
- **Type:** Archivo, the variable one (`flex`), for everything that is said. JetBrains Mono for everything that is typed.
- **Grid:** left margin 110 px, headline at y 150, right edge 1810. Every part keeps the same headline place, so the eye never has to search.
- **Movement:** 0.4 to 0.8 s, always `out-expo` or `in-out-expo`. Panels go up, the page's own things come from the left. Motion blur at half a frame.
- **Sound:** a marimba, a kick and a room, 120 beats a minute, C, A minor, F, G. Every change on the page is a sound; the figure and the name get the loudest ones. The drums stop under the chart. `sound/score.py` makes it from nothing. CC0.

## Shots

| Time | On screen | What it is for |
|---|---|---|
| 0–2.6 | Red frame: "An AI made this video." Then "With an engine it built: Arteria." | Says what this is in the first frame, readable without sound. |
| 2.6–5 | The frame shrinks beside `video.json`. "The video is a JSON file." | The whole product in one picture. |
| 5–9 | "Edit the file, the video changes." Colour, angle and width change in the file, then in the video. | Cause and effect, three times. |
| 9–20 | "What it can draw": type, shapes, charts, 3D, video, particles | One panel each. The chart is the real time each frame of this film took to draw. The phone plays this film; the footage is a game capture with a caption drawn over it. |
| 20–26 | "The AI checks its own work." The title is too wide, `check` says so, one line fixes it. | The part that matters when an agent makes the video. The output is the program's own, from `demo/video.json` and `demo/fixed.json`. |
| 26–29.6 | "This whole video rendered in": 10.6 s with the RTX 4050 laptop GPU, 15.8 s on the CPU alone, each with a bar against the 42 s it takes to watch. | The speed, measured on this film. |
| 29.6–33.5 | "One 5 s scene, three tools": Arteria 2.0 s, Remotion 8.7 s, MoviePy 31.9 s. | What that means next to what people use now. |
| 33.5–37.8 | "What it is": one program, written in Blood, made for agents. | The facts somebody needs before trying it. |
| 37.8–42 | "Arteria. Motion graphics from a JSON file. Get it: link in the post." | Name, one line, what to do next. |

## Rules

- Every figure is measured by `make.sh vNN measure` and written into the film by `figures.py`. Nobody types one.
- `check` must report 0 warnings. The one wide title that is wrong on purpose has `"check": false`.
- There is no link on screen, because nothing is published yet. The post carries it.
