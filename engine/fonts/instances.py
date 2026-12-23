# Static instances of three OFL variable fonts, cut to Latin text, punctuation and a few symbols.
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
out = "../../engine/fonts/"
jobs = [("archivo-Archivo[wdth,wght].ttf", dict(wdth=112, wght=800), "display"),
        ("archivo-Archivo[wdth,wght].ttf", dict(wdth=100, wght=600), "display-medium"),
        ("inter-Inter[opsz,wght].ttf", dict(opsz=28, wght=500), "sans"),
        ("inter-Inter[opsz,wght].ttf", dict(opsz=28, wght=700), "sans-bold"),
        ("jetbrainsmono-JetBrainsMono[wght].ttf", dict(wght=500), "mono"),
        ("jetbrainsmono-JetBrainsMono[wght].ttf", dict(wght=800), "mono-bold")]
uni = list(range(0x20, 0x250)) + list(range(0x2010, 0x2060)) + [0x20ac, 0x2122, 0x2190, 0x2191, 0x2192, 0x2193, 0x2212, 0x00d7, 0x2248, 0x2260, 0x2264, 0x2265, 0x25cf, 0x25b6, 0x2713, 0x2717, 0x2715]
for src, loc, name in jobs:
    f = instancer.instantiateVariableFont(TTFont(src), loc)
    o = subset.Options(); o.layout_features = ["kern"]; o.hinting = False; o.name_IDs = ["*"]; o.notdef_outline = True
    s = subset.Subsetter(o); s.populate(unicodes=uni); s.subset(f)
    f.save(out + name + ".ttf"); print(name, f["head"].unitsPerEm, len(f.getGlyphOrder()), "GPOS" in f, "kern" in f)
