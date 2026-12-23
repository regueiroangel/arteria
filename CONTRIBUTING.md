# Contributing

Bug reports are the most useful contribution: a scene that renders wrong, a layout bug `check` missed, a crash, or a confusing error message. Attach the smallest JSON file that shows it.

## Setting up

You need Linux on x86-64, [Blood](https://github.com/anomalyco/blood) 0.0.19, Clang 19 or later, LLD (`ld.lld` on `PATH`), and `ffmpeg`.

```sh
./build.sh                            # builds bin/arteria
. ./env.sh && cd engine && blood test # engine unit tests
cd engine && blood bench --samples 11 # per-effect frame benchmarks
```

Check the examples after engine changes:

```sh
bin/arteria check examples/tour.json
bin/arteria check examples/effects.json
bin/arteria check examples/formulas.json
bin/arteria sheet examples/effects.json -o .tmp/sheet.png
```

## Design rules

Read [DECISION.md](DECISION.md) before proposing new features. Two constraints keep Arteria useful for agents:

- **The scene stays plain JSON.** No scripting inside scene files; generate JSON from a script if needed. The one exception is the `formula` of a `points` or `pixels` layer: it can only work out numbers for its own layer, and it cannot read files, change other layers or run without end.
- **No GPU drawing dependency.** Drawing stays deterministic on the CPU so it works identically in headless servers and containers. `--gpu` is only for optional NVENC encoding.
- **Every error names the field.** If a JSON value is wrong, `check` and `render` should point directly at what to fix.
- **Keep [SKILL.md](SKILL.md) in sync.** If you add or change a field, document it there so agents can use it without reading engine code.
