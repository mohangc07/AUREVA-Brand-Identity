import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
src = sys.argv[1]; out = sys.argv[2]
specs = [
 ("newsreader_Newsreader[opsz,wght].ttf", "Newsreader Display", {"opsz":72}, [(300,"Light"),(400,"Regular"),(500,"Medium")]),
 ("newsreader_Newsreader[opsz,wght].ttf", "Newsreader Text", {"opsz":14}, [(400,"Regular"),(500,"Medium")]),
 ("newsreader_Newsreader-Italic[opsz,wght].ttf", "Newsreader Text", {"opsz":14}, [(400,"Italic")]),
 ("newsreader_Newsreader-Italic[opsz,wght].ttf", "Newsreader Display", {"opsz":72}, [(300,"Light Italic")]),
 ("instrumentsans_InstrumentSans[wdth,wght].ttf", "Instrument Sans", {"wdth":100}, [(400,"Regular"),(500,"Medium"),(600,"SemiBold")]),
]
for fn, fam, fixed, ws in specs:
    for w, style in ws:
        f = TTFont(f"{src}/{fn}")
        loc = dict(fixed); loc["wght"] = w
        inst = instancer.instantiateVariableFont(f, loc)
        name = inst["name"]
        ps = (fam + "-" + style).replace(" ", "")
        for rec in list(name.names):
            if rec.nameID in (1,2,4,6,16,17,25): name.removeNames(nameID=rec.nameID)
        name.setName(fam,1,3,1,0x409); name.setName(style,2,3,1,0x409)
        name.setName(fam+" "+style,4,3,1,0x409); name.setName(ps,6,3,1,0x409)
        name.setName(fam,16,3,1,0x409); name.setName(style,17,3,1,0x409)
        inst["OS/2"].usWeightClass = w
        inst.save(f"{out}/{ps}.ttf"); print(ps)
