"""Writes ../fonts.blood: the fonts of this folder as base64 text, so the program is one file."""
import base64, pathlib
here = pathlib.Path(__file__).parent
names = ["display", "display-medium", "sans", "sans-bold", "mono", "mono-bold"]
masters = [f"flex-{w}-{g}" for w in (62, 100, 125) for g in (100, 600, 900)]
out = ["namespace arteria", "", "// Made by fonts/embed.py. Do not edit.", ""]
for n in names + masters:
    b = base64.b64encode((here / f"{n}.ttf").read_bytes()).decode()
    c = "FONT_" + n.upper().replace("-", "_")
    out.append(f'pub const {c}: str = "{b}"')
out += ["", "pub const FONT_NAMES: [str; 7] = [" + ", ".join(f'"{n}"' for n in names + ["flex"]) + "]", ""]
out += ["/// A font that comes with the engine, as base64.", "pub fn built_in_font(name: str) -> Option<str> {"]
for n in names + masters: out.append(f'    if name == "{n}" {{ return .Some(FONT_{n.upper().replace("-", "_")}.clone()) }}')
out += ["    .None", "}", ""]
(here.parent / "fonts.blood").write_text("\n".join(out))
