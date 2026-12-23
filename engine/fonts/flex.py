# Nine masters of Archivo (width x weight), same points in each, so the engine can blend between them.
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
import sys
src = "archivo-Archivo[wdth,wght].ttf"
f = TTFont(src); print([(a.axisTag, a.minValue, a.defaultValue, a.maxValue) for a in f["fvar"].axes]); print(f["avar"].segments if "avar" in f else "no avar")
uni = list(range(0x20, 0x180)) + list(range(0x2010, 0x2060)) + [0x20ac, 0x2122, 0x2190, 0x2191, 0x2192, 0x2193, 0x2212, 0x2248, 0x2260, 0x2264, 0x2265, 0x2713]
for wd in (62, 100, 125):
    for wg in (100, 600, 900):
        f = instancer.instantiateVariableFont(TTFont(src), dict(wdth=wd, wght=wg), overlap=instancer.OverlapMode.KEEP_AND_DONT_SET_FLAGS)
        o = subset.Options(); o.layout_features = ["kern"]; o.hinting = False; o.name_IDs = ["*"]; o.notdef_outline = True; o.glyph_names = False; o.drop_tables += ["STAT", "GDEF", "GSUB", "gasp"]
        s = subset.Subsetter(o); s.populate(unicodes=uni); s.subset(f)
        f.save(f"../../engine/fonts/flex-{wd}-{wg}.ttf"); n = sum(len(f["glyf"][g].getCoordinates(f["glyf"])[0]) for g in f.getGlyphOrder())
        import os; print(wd, wg, len(f.getGlyphOrder()), n, os.path.getsize(f"../../engine/fonts/flex-{wd}-{wg}.ttf"), "GPOS" in f)
