from common import *
pages = []; D = f"{OUT}/03-Logo-System/presentation"; os.makedirs(D, exist_ok=True)
tmp = os.path.expanduser("~/brand/tmp"); os.makedirs(tmp, exist_ok=True)

# p1 Moodboard
p = Page(W, H, C["chalk"]); chrome(p, "Phase 03 · Creative direction", 1)
title(p, "Moodboard", "Liquid at rest,\nread with care.", y=170, size=56)
p.para(96, 420, "Original abstract studies drawn for this project. No third-party imagery is used, so nothing here can be copied by accident.", 420, "AV Text", 20, fill=C["stone"])
kw = ["meniscus","measured","still","vessel","clarity","chalk","celadon","daylight","enough"]
yy = 560
for k in kw: p.text(96, yy, k, "AV Display Light Italic", 30, C["meniscus"]); yy += 44
# tiles
tx, ty = 620, 150
# tile 1 liquid at rest
p.rect(tx, ty, 560, 420, C["celadon"])
glass_vessel(p, tx+200, ty+70, 160, 218, 0.6)
p.text(tx+24, ty+400, "01  Liquid at rest", "AV Sans", 14, C["ink"])
# tile 2 measured
p.rect(tx+580, ty, 620, 420, C["white"])
for i in range(0, 21):
    L = 120 if i % 5 == 0 else 60
    p.line(tx+640, ty+40+i*16, tx+640+L, ty+40+i*16, C["oxide"], 2)
    if i % 5 == 0: p.text(tx+640+L+14, ty+45+i*16, f"{100-i*5} ml", "AV Sans", 14, C["oxide"])
p.raw(f'<path d="M{tx+900},{ty+120} L{tx+900},{ty+360} L{tx+1140},{ty+360} L{tx+1140},{ty+120} C{tx+1140},{ty+150} {tx+1120},{ty+158} {tx+1080},{ty+158} L{tx+960},{ty+158} C{tx+920},{ty+158} {tx+900},{ty+150} {tx+900},{ty+120} Z" fill="{C["meniscus"]}" opacity="0.9"/>')
p.text(tx+604, ty+400, "02  Measured, made soft", "AV Sans", 14, C["ink"])
# tile 3 mineral
p.rect(tx, ty+440, 380, 420, C["meniscus"])
p.text(tx+30, ty+520, "Extract", "AV Display Light", 54, C["chalk"])
p.text(tx+30, ty+580, "in glass", "AV Display Light Italic", 54, C["celadon"])
for i,(c,n) in enumerate([(C["chalk"],"Chalk"),(C["celadon"],"Celadon"),(C["oxide"],"Oxide")]):
    p.rect(tx+30+i*110, ty+700, 90, 90, c); p.text(tx+30+i*110, ty+815, n, "AV Sans", 13, C["chalk"])
p.text(tx+24, ty+840, "03  Mineral botanicals", "AV Sans", 14, C["chalk"])
# tile 4 daylight
p.rect(tx+400, ty+440, 800, 420, "#E9E5DC")
side_shadow(p, tx+600, ty+560, 120, 163, 320)
p.raw(f'<path d="{form_d(120, 163, tx+600, ty+560)}" fill="{C["chalk"]}"/>')
p.raw(f'<path d="{form_d(120, 163, tx+600, ty+560)}" fill="none" stroke="{C["ink"]}" stroke-opacity="0.12"/>')
p.text(tx+424, ty+840, "04  Low, raking daylight", "AV Sans", 14, C["ink"])
save(p, f"{tmp}/p03_1", png=False); pages.append(f"{tmp}/p03_1.pdf")

# p2 colour exploration
p = Page(W, H, C["chalk"]); chrome(p, "Phase 03 · Colour exploration", 2)
title(p, "Colour exploration", "Three directions, one chosen.", y=170, size=52)
dirs = [("A  Sage Brief", [("#87947B","Sage"),("#F4F0E7","Ivory"),("#292B27","Charcoal"),("#C6B99E","Champagne")], "Rejected — generic 'natural'; sage on ivory 2.8:1 fails AA."),
        ("B  Mineral Meniscus", [(C["meniscus"],"Meniscus"),(C["chalk"],"Chalk"),(C["celadon"],"Celadon"),(C["ink"],"Ink"),(C["oxide"],"Oxide")], "Selected — ownable deep green; all text pairs pass AA."),
        ("C  Oxide Clay", [("#B0644A","Terracotta"),("#EFE7DC","Bone"),("#3A2E28","Umber")], "Rejected — warm but category-generic DTC 2019–23.")]
for i,(n, sw, note) in enumerate(dirs):
    x = 96 + i*590; y = 340
    p.text(x, y, n, "AV Display", 30, C["ink"])
    sx = x
    for j,(c,nm) in enumerate(sw):
        ww = 540/len(sw); p.rect(sx, y+30, ww-6, 300, c, stroke="#00000010" if c in ("#F4F0E7",C["chalk"]) else None)
        p.text(sx+10, y+360, nm, "AV Sans", 14, C["ink"]); p.text(sx+10, y+380, c, "AV Sans", 13, C["stone"]); sx += ww
    p.para(x, y+430, note, 520, "AV Text", 19, fill=C["ink"])
    # in-use swatch
    bg = sw[1][0] if i!=1 else C["chalk"]; fg = sw[2][0] if i==0 else (C["meniscus"] if i==1 else sw[2][0])
    p.rect(x, y+520, 540, 160, sw[1][0] if i!=1 else C["chalk"], stroke="#0000001a")
    p.text(x+24, y+585, "Renewal Serum", "AV Display", 30, sw[0][0] if i!=1 else C["meniscus"])
    p.text(x+24, y+625, "Niacinamide 5%  ·  30 ml", "AV Sans", 17, sw[0][0] if i==0 else (C["oxide"] if i==1 else sw[2][0]))
    if i == 1: p.rect(x-12, 300, 564, 690, "none", stroke=C["meniscus"], sw=2)
save(p, f"{tmp}/p03_2", png=False); pages.append(f"{tmp}/p03_2.pdf")

# p3 typography exploration
p = Page(W, H, C["chalk"]); chrome(p, "Phase 03 · Typography exploration", 3)
title(p, "Typography exploration", "Literate, calm, precise.", y=170, size=52)
x=96; y=360
p.rect(x-24, y-50, 900, 620, C["white"], stroke=C["meniscus"], sw=2)
p.text(x, y, "1  Newsreader + Instrument Sans — selected", "AV Sans Medium", 15, C["oxide"], ls=1)
p.text(x, y+100, "Exactly enough.", "AV Display Light", 84, C["ink"])
p.text(x, y+170, "Read the formula.", "AV Display Light Italic", 48, C["meniscus"])
p.para(x, y+240, "A warm, editorial serif with optical sizes, paired with a clear, humane grotesk for information. Percentages set in tabular figures.", 780, "AV Text", 21)
p.text(x, y+380, "NIACINAMIDE 5%   ·   PANTHENOL 1%   ·   30 ML", "AV Sans SemiBold", 18, C["ink"], ls=2.5)
p.text(x, y+420, "Instrument Sans — information, labels, UI", "AV Sans", 18, C["stone"])
p.text(x, y+520, "Both OFL 1.1 — free for logos, packaging, print and web.", "AV Sans", 16, C["stone"])
x2 = 1060
p.text(x2, y, "2  Inter Display + JetBrains Mono — rejected", "AV Sans Medium", 15, C["stone"], ls=1)
p.raw(f'<text x="{x2}" y="{y+90}" font-family="Inter Display" font-size="64" fill="{C["ink"]}">Exactly enough.</text>')
p.raw(f'<text x="{x2}" y="{y+140}" font-family="JetBrains Mono" font-size="20" fill="{C["ink"]}">NIACINAMIDE 5% / ZINC 1%</text>')
p.para(x2, y+200, "Lab-notebook signal: too close to Typology's grotesk + mono system, and it reads cold.", 720, "AV Text", 19, fill=C["stone"])
p.text(x2, y+330, "3  Didone + geometric sans — rejected", "AV Sans Medium", 15, C["stone"], ls=1)
p.para(x2, y+370, "High-contrast fashion serif = 'generic luxury', which the brief forbids. Not rendered.", 720, "AV Text", 19, fill=C["stone"])
save(p, f"{tmp}/p03_3", png=False); pages.append(f"{tmp}/p03_3.pdf")
merge_pdfs(pages, f"{D}/AUREVA_Phase03_Creative-Direction.pdf")
import cairosvg
for i in (1,2,3): cairosvg.svg2png(url=f"{tmp}/p03_{i}.svg", write_to=f"{D}/AUREVA_Phase03_Board-{i}.png", output_width=1920)
print("ok")
