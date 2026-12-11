from common import *
import math, logo as LG
pages = []; D = f"{OUT}/03-Logo-System/presentation"; tmp = os.path.expanduser("~/brand/tmp")
def concept_frame(p, x, y, w, h, bg): p.rect(x, y, w, h, bg)

# ---- p1 concepts overview
p = Page(W, H, C["chalk"]); chrome(p, "Phase 04 · Logo concepts", 1)
title(p, "Three concepts", "Three genuinely different answers.", y=170, size=52)
cw, ch, cy = 560, 470, 330
# Concept 1 Graduation
x = 96; p.rect(x, cy, cw, ch, C["white"])
for i, L in enumerate([46, 30, 46, 30, 62]):
    p.rect(x+90, cy+150+i*16, L, 6, C["ink"])
p.text(x+180, cy+222, "AUREVA", "AV Sans SemiBold", 44, C["ink"], ls=10)
p.text(x+28, cy+ch-90, "1  Graduation", "AV Display", 28); p.para(x+28, cy+ch-52, "Measurement scale + tracked grotesk. Information-led.", 500, "AV Sans", 15, fill=C["stone"])
# Concept 2 Seed
x = 96+cw+40; p.rect(x, cy, cw, ch, C["white"])
cx, cyy = x+150, cy+190; ga = math.pi*(3-math.sqrt(5))
for n in range(1, 70):
    r = 7.2*math.sqrt(n); a = n*ga
    p.raw(f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cyy+r*math.sin(a):.1f}" r="{1.2+n*0.035:.2f}" fill="{C["meniscus"]}"/>')
p.text(x+250, cy+208, "aureva", "AV Display", 56, C["ink"])
p.text(x+28, cy+ch-90, "2  Seed", "AV Display", 28); p.para(x+28, cy+ch-52, "Phyllotaxis dot pattern + lowercase serif. Nature-led.", 500, "AV Sans", 15, fill=C["stone"])
# Concept 3 Meniscus
x = 96+2*(cw+40); p.rect(x, cy, cw, ch, C["white"], stroke=C["meniscus"], sw=2)
L = LG.horizontal_logo(54); p.logo(L, x+(cw-L.w)/2, cy+150, FULL)
p.text(x+28, cy+ch-90, "3  Meniscus  — selected", "AV Display", 28); p.para(x+28, cy+ch-52, "The Form + a wordmark whose A carries a meniscus.", 500, "AV Sans", 15, fill=C["stone"])
p.text(96, 880, "Why Meniscus wins", "AV Sans SemiBold", 15, C["oxide"], ls=2)
p.para(96, 920, "It is the only concept where the logo, the physical object and the brand story are the same idea. Graduation says 'science' the way every lab-look brand does; Seed says 'nature' the way every botanical brand does. Meniscus says 'measured nature' — and nobody else owns it.", 1500, "AV Text", 22)
save(p, f"{tmp}/p04_1", png=False); pages.append(f"{tmp}/p04_1.pdf")

# ---- p2 evaluation matrix
p = Page(W, H, C["chalk"]); chrome(p, "Phase 04 · Evaluation", 2)
title(p, "Evaluation", "Scored, not liked.", y=170, size=52)
crit = ["Originality","Legibility","Scalability","Reproducibility","Industry relevance","Visual consistency"]
scores = {"1 Graduation":[2,5,4,5,3,4], "2 Seed":[2,4,2,3,4,3], "3 Meniscus":[5,4,4,4,5,5]}
notes = {"1 Graduation":"Clear and practical, but scale ticks are a common 'science' cue and sit close to The Ordinary/Typology.",
         "2 Seed":"Phyllotaxis is a familiar 'nature' motif; dots fill in below 24 px; three things to remember (dots, lowercase, serif).",
         "3 Meniscus":"One idea expressed three ways (Form, A, story). Ownable silhouette. Slight risk: hairline crossbar needs a minimum size rule."}
x0, y0 = 96, 360
p.text(x0, y0, "Criterion", "AV Sans SemiBold", 15, C["stone"], ls=1)
for j, k in enumerate(scores): p.text(x0+420+j*220, y0, k, "AV Sans SemiBold", 15, C["meniscus"] if j==2 else C["stone"], ls=1)
for i, c in enumerate(crit):
    y = y0+50+i*52; p.line(x0, y-34, x0+1080, y-34, "#00000018")
    p.text(x0, y, c, "AV Text", 22)
    for j, k in enumerate(scores):
        v = scores[k][i]
        for d in range(5): p.rect(x0+420+j*220+d*26, y-16, 18, 18, (C["meniscus"] if j==2 else C["ink"]) if d < v else "#00000014", rx=2)
y = y0+50+6*52; p.line(x0, y-34, x0+1080, y-34, C["ink"])
p.text(x0, y, "Total / 30", "AV Text Medium", 22)
for j, k in enumerate(scores): p.text(x0+420+j*220, y, str(sum(scores[k])), "AV Display", 34, C["meniscus"] if j==2 else C["ink"])
yy = 360
for k, n in notes.items():
    p.text(1300, yy, k, "AV Sans SemiBold", 15, C["meniscus"] if k.startswith("3") else C["ink"], ls=1)
    yy = p.para(1300, yy+32, n, 520, "AV Text", 19) + 20
save(p, f"{tmp}/p04_2", png=False); pages.append(f"{tmp}/p04_2.pdf")

# ---- p3 logo system
p = Page(W, H, C["chalk"]); chrome(p, "Phase 04 · Logo system", 3)
title(p, "The logo system", "One idea, six expressions.", y=170, size=52)
items = [("Primary — Wordmark", LG.wordmark_logo(64)), ("Secondary — Form badge", LG.badge_logo(150)),
         ("Horizontal", LG.horizontal_logo(48)), ("Stacked", LG.stacked_logo(46)),
         ("Monogram", LG.monogram_logo(130)), ("Brand icon — the Form", LG.icon_logo(150))]
for i, (n, L) in enumerate(items):
    cx = 96 + (i%3)*590; cy = 320 + (i//3)*370
    p.rect(cx, cy, 560, 340, C["white"])
    s = min(1, 460/L.w, 220/L.h)
    p.logo(L, cx+(560-L.w*s)/2, cy+(300-L.h*s)/2, FULL, s)
    p.text(cx+20, cy+322, n, "AV Sans", 14, C["stone"])
save(p, f"{tmp}/p04_3", png=False); pages.append(f"{tmp}/p04_3.pdf")

# ---- p4 colourways & backgrounds
p = Page(W, H, C["chalk"]); chrome(p, "Phase 04 · Colour versions", 4)
title(p, "Versions", "Full colour, black, white, monochrome.", y=170, size=52)
bgs = [("Full colour on Chalk", C["chalk"], FULL), ("Black", "#FFFFFF", LG.WAYS["Black"]), ("White on Meniscus", C["meniscus"], WHITE),
       ("White on Ink", C["ink"], WHITE), ("Monochrome Meniscus", C["celadon"], LG.WAYS["Mono-Meniscus"]), ("White on photography (test)", "#7E8A80", WHITE)]
for i, (n, bg, cols) in enumerate(bgs):
    cx = 96 + (i%3)*590; cy = 320 + (i//3)*370
    p.rect(cx, cy, 560, 340, bg, stroke="#00000014")
    L = LG.horizontal_logo(44); p.logo(L, cx+(560-L.w)/2, cy+130, cols)
    p.text(cx+20, cy+322, n, "AV Sans", 14, C["chalk"] if bg in (C["meniscus"], C["ink"], "#7E8A80") else C["stone"])
save(p, f"{tmp}/p04_4", png=False); pages.append(f"{tmp}/p04_4.pdf")

# ---- p5 construction, clear space, min size
p = Page(W, H, C["chalk"]); chrome(p, "Phase 04 · Construction & use", 5)
title(p, "Clear space & minimum size", "Room to breathe.", y=170, size=52)
L = LG.horizontal_logo(80); x, y = 220, 420; xh = 80  # x = cap height
p.rect(x-xh, y-xh, L.w+2*xh, L.h+2*xh, C["celadon"], opacity=0.6)
p.rect(x, y, L.w, L.h, C["chalk"])
p.logo(L, x, y, FULL)
for (a, b, c2, d) in [(x-xh, y-xh/2, x, y-xh/2)]: p.line(a, b, c2, d, C["oxide"], 2)
p.text(x-xh+6, y-xh/2-10, "x", "AV Text Italic", 22, C["oxide"])
p.para(220, y+L.h+xh+70, "Clear space = x, the cap height of the wordmark, on all sides. Nothing enters this zone, including image edges.", 760, "AV Text", 20)
# min sizes
mx = 1200
p.text(mx, 400, "Minimum sizes", "AV Sans SemiBold", 15, C["stone"], ls=1)
rows = [("Primary wordmark", LG.wordmark_logo(10), "25 mm print · 100 px screen"), ("Horizontal", LG.horizontal_logo(9), "30 mm print · 120 px screen"),
        ("Form badge", LG.badge_logo(28), "8 mm print · 24 px screen"), ("Form icon (no monogram)", LG.icon_logo(16), "4 mm print · 16 px screen")]
yy = 450
for n, Lm, spec in rows:
    p.logo(Lm, mx, yy, FULL); p.text(mx+260, yy+12, n, "AV Sans Medium", 16); p.text(mx+260, yy+34, spec, "AV Sans", 15, C["stone"]); yy += 90
p.para(mx, yy+20, "Below these sizes the meniscus crossbar of the A closes up. Use the Form icon alone.", 560, "AV Text", 18, fill=C["stone"])
save(p, f"{tmp}/p04_5", png=False); pages.append(f"{tmp}/p04_5.pdf")

# ---- p6 incorrect use
p = Page(W, H, C["chalk"]); chrome(p, "Phase 04 · Incorrect use", 6)
title(p, "Incorrect use", "Don't.", y=170, size=52)
bad = [("Don't stretch or condense", "scale(1.35,0.8)", FULL, C["white"]), ("Don't recolour outside the palette", "", {"word":"#C9A227","form":"#C9A227"}, C["white"]),
       ("Don't add effects or gradients", "", FULL, C["white"]), ("Don't rotate", "rotate(-8)", FULL, C["white"]),
       ("Don't place on busy or low-contrast grounds", "", {"word":C["celadon"],"form":C["celadon"]}, "#B9C4B9"), ("Don't rebuild the A with a straight bar", "", FULL, C["white"])]
for i, (n, tf, cols, bg) in enumerate(bad):
    cx = 96 + (i%3)*590; cy = 320 + (i//3)*370
    p.rect(cx, cy, 560, 340, bg)
    L = LG.horizontal_logo(40)
    p.raw(f'<g transform="translate({cx+280},{cy+150}) {tf} translate({-L.w/2},{-L.h/2})">')
    if i == 2:
        for k in range(6): p.raw(f'<g transform="translate({k*1.5},{k*1.5})" opacity="0.15">' + "".join(f'<path d="{d}" fill="#000"/>' for d, r in L.layers) + '</g>')
    if i == 5:
        p.raw(f'<path d="{L.layers[0][0]}" fill="{C["meniscus"]}"/>'); p.raw(f'<text x="63" y="46" font-family="AV Display" font-size="57.1" letter-spacing="9.1" fill="{C["ink"]}">AUREVA</text>')
    else:
        for d, r in L.layers: p.raw(f'<path d="{d}" fill="{cols[r]}"/>')
    p.raw('</g>')
    p.raw(f'<line x1="{cx+20}" y1="{cy+20}" x2="{cx+60}" y2="{cy+60}" stroke="{C["oxide"]}" stroke-width="3"/><line x1="{cx+60}" y1="{cy+20}" x2="{cx+20}" y2="{cy+60}" stroke="{C["oxide"]}" stroke-width="3"/>')
    p.text(cx+20, cy+322, n, "AV Sans", 14, C["ink"])
save(p, f"{tmp}/p04_6", png=False); pages.append(f"{tmp}/p04_6.pdf")
merge_pdfs(pages, f"{D}/AUREVA_Phase04_Logo-Development.pdf")
import cairosvg
for i in range(1,7): cairosvg.svg2png(url=f"{tmp}/p04_{i}.svg", write_to=f"{D}/AUREVA_Phase04_Board-{i}.png", output_width=1920)
print("ok")
