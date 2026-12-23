# Security

## Reporting a problem

Please report security issues **privately**, through *Security › Report a vulnerability* of the [repository](https://github.com/regueiroangel/arteria/security/advisories/new), rather than opening a public issue. Describe what an attacker can do, with which version, and include a minimal scene JSON if possible.

Arteria is maintained in spare time. You will get a response and a fix as soon as feasible, with credit if you want it.

Only the latest version on `main` receives fixes.

## Scope

Arteria reads scene JSON files and media paths referenced by them, and invokes `ffmpeg` to decode video/audio clips and encode MP4 output. Issues worth reporting privately include:

- A crafted scene JSON causing a crash, out-of-bounds memory access, or unexpected command/argument injection into `ffmpeg`.
- Path handling issues that allow reading or overwriting unintended files when rendering untrusted scenes.

Vulnerabilities inside `ffmpeg` itself belong upstream, though please report them here if Arteria invokes `ffmpeg` in a way that makes them worse.
