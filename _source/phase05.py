from common import *
import logo as LG, json, shutil
pages = []; D = f"{OUT}/04-Visual-Identity"; os.makedirs(f"{D}/presentation", exist_ok=True); os.makedirs(f"{D}/exports", exist_ok=True)
tmp = os.path.expanduser("~/brand/tmp")
PAL = [("Meniscus Green","meniscus","Primary · signature"),("Chalk","chalk","Primary · base"),("Ink","ink","Primary · text & wordmark"),
       ("Celadon","celadon","Secondary · tint"),("Oxide","oxide","Accent · actives & measure only"),("Stone","stone","Secondary · captions & rules")]
# tokens
tok = {k: {"name": n, "hex": C[k], "rgb": hex2rgb(C[k]), "cmyk_start_value": rgb2cmyk(hex2rgb(C[k])), "role": r} for n,k,r in PAL}
json.dump(tok, open(f"{D}/exports/AUREVA_colour-tokens.json","w"), indent=2)
open(f"{D}/exports/AUREVA_tokens.css","w").write(":root{\n"+"".join(f"  --aureva-{k}: {C[k]};\n" for n,k,r in PAL)+
  "  --aureva-font-display: 'Newsreader', Georgia, serif;\n  --aureva-font-text: 'Newsreader', Georgia, serif;\n  --aureva-font-sans: 'Instrument Sans', system-ui, sans-serif;\n}\n")
os.makedirs(f"{D}/exports/fonts", exist_ok=True)
for f in ["NewsreaderDisplay-Light","NewsreaderDisplay-Regular","NewsreaderDisplay-Medium","NewsreaderDisplay-LightItalic","NewsreaderText-Regular","NewsreaderText-Medium","NewsreaderText-Italic","InstrumentSans-Regular","InstrumentSans-Medium","InstrumentSans-SemiBold"]:
    shutil.copy(os.path.expanduser(f"~/.fonts/{f}.ttf"), f"{D}/exports/fonts/")
shutil.copy(os.path.expanduser("~/fonts-dl/newsreader_OFL.txt"), f"{D}/exports/fonts/Newsreader_OFL.txt")
shutil.copy(os.path.expanduser("~/fonts-dl/instrumentsans_OFL.txt"), f"{D}/exports/fonts/InstrumentSans_OFL.txt")

# p1 colour
p = Page(W, H, C["chalk"]); chrome(p, "Phase 05 · Colour", 1)
title(p, "Colour", "Mineral, measured, warm.", y=170, size=52)
for i,(n,k,r) in enumerate(PAL):
    x = 96 + i*292; y = 330
    p.rect(x, y, 272, 360, C[k], stroke="#0000001a" if k in ("chalk",) else None)
    rgb = hex2rgb(C[k]); cm = rgb2cmyk(rgb)
    p.text(x, y+400, n, "AV Display", 26); p.text(x, y+428, r, "AV Sans", 14, C["stone"])
    for j,l in enumerate([f"HEX  {C[k]}", f"RGB  {rgb[0]} {rgb[1]} {rgb[2]}", f"CMYK {cm[0]} {cm[1]} {cm[2]} {cm[3]}*", "PMS  match on press*"]):
        p.text(x, y+468+j*24, l, "AV Sans", 15)
p.text(96, 1000, "Proportion: Chalk 60 · Meniscus 20 · Ink 12 · Celadon 6 · Oxide ≤2.   * CMYK are starting values from an RGB conversion — verify with a printed proof (FOGRA39 / GRACoL) and specify Pantone from a physical drawdown.", "AV Sans", 14, C["stone"])
# proportion bar
x=96
for k,w in [("chalk",.60),("meniscus",.20),("ink",.12),("celadon",.06),("oxide",.02)]:
    p.rect(x, 290, 1728*w, 14, C[k], stroke="#0000001a" if k=="chalk" else None); x += 1728*w
save(p, f"{tmp}/p05_1", png=False); pages.append(f"{tmp}/p05_1.pdf")

# p2 typography
p = Page(W, H, C["chalk"]); chrome(p, "Phase 05 · Typography", 2)
title(p, "Typography", "A literate serif, a clear sans.", y=170, size=52)
rows = [("Display XL","AV Display Light",96,"Newsreader Display Light · 96/100 · −1%","Exactly enough."),
        ("Headline","AV Display",48,"Newsreader Display Regular · 48/56","Read the formula."),
        ("Lead","AV Text",26,"Newsreader Text Regular · 26/36","Every ingredient is there for a reason."),
        ("Body","AV Sans",18,"Instrument Sans Regular · 18/28","A gentle gel cleanser that removes the day without stripping."),
        ("Label caps","AV Sans SemiBold",15,"Instrument Sans SemiBold · 15 · +16% tracking · caps","RENEWAL SERUM · 30 ML"),
        ("Data","AV Sans Medium",18,"Instrument Sans Medium · tabular figures","Niacinamide 5.0%   Panthenol 1.0%")]
y = 330
for n,f,sz,spec,sample in rows:
    p.text(96, y, n, "AV Sans", 14, C["oxide"], ls=1); p.text(96, y+22, spec, "AV Sans", 13, C["stone"])
    p.text(560, y+ (sz*0.35 if sz>40 else 8), sample, f, sz, ls=2.4 if "caps" in n else 0)
    y += max(sz*1.25, 60) + 30
save(p, f"{tmp}/p05_2", png=False); pages.append(f"{tmp}/p05_2.pdf")

# p3 graphic elements
p = Page(W, H, C["chalk"]); chrome(p, "Phase 05 · Graphic elements", 3)
title(p, "Graphic elements", "The Form, the line, the measure.", y=170, size=52)
# A Form as frame
x, y = 96, 330
p.rect(x, y, 540, 600, C["celadon"])
p.raw(f'<path d="{form_d(300, 408, x+120, y+70)}" fill="{C["meniscus"]}"/>')
p.raw(f'<path d="{form_d(300, 408, x+120, y+70)}" fill="none" stroke="{C["chalk"]}" stroke-width="0"/>')
p.text(x+150, y+260, "Image", "AV Display Light Italic", 40, C["chalk"]); p.text(x+150, y+300, "frame", "AV Display Light Italic", 40, C["chalk"])
p.text(x+20, y+575, "A  The Form as image frame & container", "AV Sans", 14)
# B meniscus line
x = 676; p.rect(x, y, 540, 290, C["white"])
p.raw(f'<path d="M{x+40},{y+120} C{x+40},{y+150} {x+70},{y+160} {x+130},{y+160} L{x+410},{y+160} C{x+470},{y+160} {x+500},{y+150} {x+500},{y+120}" fill="none" stroke="{C["meniscus"]}" stroke-width="2"/>')
p.text(x+40, y+215, "Divider / underline / fill-level marker", "AV Sans", 15, C["stone"])
p.text(x+20, y+270, "B  The meniscus line", "AV Sans", 14)
# C formula line (info graphic)
x = 676; yy = y+310; p.rect(x, yy, 540, 290, C["white"])
def formula_line(p, x, y, w, items):
    p.line(x, y, x+w, y, C["ink"], 1)
    for i in range(0, 11): p.line(x+w*i/10, y, x+w*i/10, y+(10 if i%5==0 else 5), C["ink"], 1)
    for j,(nm,val,mx) in enumerate(items):
        xx = x + w*val/mx; p.rect(x, y-22-j*34, w*val/mx, 6, C["oxide"]); p.text(x, y-30-j*34, f"{nm}", "AV Sans", 13); p.text(x+w, y-30-j*34, f"{val:.1f}%", "AV Sans Medium", 13, anchor="end")
formula_line(p, x+40, yy+200, 460, [("Niacinamide",5.0,10),("N-acetyl glucosamine",2.0,10)])
p.text(x+40, yy+235, "scale 0–10%  ·  placeholder values", "AV Sans", 12, C["stone"])
p.text(x+20, yy+270, "C  The formula line (information graphic)", "AV Sans", 14)
# D pattern
x = 1256; p.rect(x, y, 568, 600, C["meniscus"])
import random; random.seed(4)
for r in range(6):
    for c in range(7):
        fx, fy = x+34+c*76, y+30+r*88; lvl = random.choice([0.35,0.5,0.62,0.75,0.88])
        p.raw(f'<path d="{form_d(44, 60, fx, fy)}" fill="none" stroke="{C["celadon"]}" stroke-width="1.2" opacity="0.7"/>')
        p.raw(f'<path d="{form_d(40, 60*lvl, fx+2, fy+60*(1-lvl))}" fill="{C["celadon"]}" opacity="0.55"/>')
p.text(x+20, y+575, "D  'Measured' pattern — tissue, box interiors, web", "AV Sans", 14, C["chalk"])
save(p, f"{tmp}/p05_3", png=False); pages.append(f"{tmp}/p05_3.pdf")

# p4 iconography + spacing
p = Page(W, H, C["chalk"]); chrome(p, "Phase 05 · Iconography & spacing", 4)
title(p, "Iconography & spacing", "1.5 px line, rounded ends, built on the Form.", y=170, size=52)
S = 'fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'.format(c=C["ink"])
icons = [("Cleanse", f'<path d="M24 8 C24 8 12 22 12 30 a12 12 0 0 0 24 0 C36 22 24 8 24 8 Z" {S}/>'),
         ("Treat", f'<path d="M20 6 h8 v8 h-8 z M22 14 v18 a2 2 0 0 0 4 0 v-18" {S}/><path d="M24 38 v2" {S}/>'),
         ("Moisturise", f'<path d="M10 20 h28 v16 a4 4 0 0 1 -4 4 h-20 a4 4 0 0 1 -4 -4 z M12 14 h24 v6 h-24 z" {S}/>'),
         ("Morning", f'<circle cx="24" cy="28" r="8" {S}/><path d="M24 12 v4 M10 28 h4 M34 28 h4 M14 18 l3 3 M34 18 l-3 3 M8 40 h32" {S}/>'),
         ("Evening", f'<path d="M30 10 a14 14 0 1 0 8 24 a11 11 0 0 1 -8 -24 z" {S}/>'),
         ("Refill", f'<path d="{form_d(20, 27, 14, 14)}" {S}/><path d="M24 4 v8 M20 8 l4 4 l4 -4" {S}/>'),
         ("Glass", f'<path d="{form_d(22, 30, 13, 10)}" {S}/><path d="M17 26 h14" {S}/>'),
         ("Fragrance-free", f'<circle cx="24" cy="24" r="14" {S}/><path d="M14 34 L34 14" {S}/>')]
for i,(n,svg) in enumerate(icons):
    x = 96 + i*150; y = 330
    p.rect(x, y, 128, 128, C["white"]); p.raw(f'<g transform="translate({x+24},{y+24}) scale(1.6667)">{svg}</g>')
    p.text(x, y+156, n, "AV Sans", 14)
    open(f"{D}/exports/icon_{n.lower().replace('-','_')}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48">{svg}</svg>')
p.text(96, 560, "Spacing system", "AV Sans SemiBold", 15, C["oxide"], ls=2)
units = [4, 8, 12, 16, 24, 32, 48, 64, 96]
for i,u in enumerate(units):
    x = 96 + sum(units[:i])*1.6 + i*30
    p.rect(x, 600, u*1.6, u*1.6, C["meniscus"]); p.text(x, 600+u*1.6+28, str(u), "AV Sans", 14)
p.para(96, 860, "Base unit 4 px (1 mm in print ≈ 4 px at 96 dpi for planning). Use only these steps. Margins: 1/12 of the shortest side on print, 96 px on 1920-wide screens. Columns: 12, gutter 24.", 1200, "AV Text", 20)
save(p, f"{tmp}/p05_4", png=False); pages.append(f"{tmp}/p05_4.pdf")

# p5 photography
p = Page(W, H, C["chalk"]); chrome(p, "Phase 05 · Photography", 5)
title(p, "Photography direction", "One light. Long shadows. Real skin.", y=170, size=52)
rules = [("Light","Single source, low and from the left (≈ 30°), daylight 5000–5500 K. No flash, no ring light."),
         ("Surface","Chalky plaster, uncoated paper, frosted glass, still water. Never marble, gold or petals."),
         ("Composition","Generous negative space (≥ 50% of frame). Product on the lower third. Horizon of the meniscus aligned to a grid line."),
         ("People","Mixed genders, ages 25–40, visible skin texture. No retouching of pores. Hands in use, not posing."),
         ("Treatment","Neutral grade, slight warmth (+200 K), lifted blacks to Ink #24282A, highlights capped at Chalk. No filters, no grain overlays."),
         ("Signature shot","The meniscus close-up: product liquid at eye level in glass, curve visible. One per campaign.")]
y = 320
for n,t in rules:
    p.text(96, y, n, "AV Sans SemiBold", 15, C["oxide"], ls=2); y = p.para(330, y, t, 620, "AV Text", 20) + 14
# illustrative frames
fx, fy = 1080, 320
p.rect(fx, fy, 744, 420, "#E6E2D8")
side_shadow(p, fx+380, fy+180, 110, 150, 300)
glass_vessel(p, fx+380, fy+180, 110, 150, 0.7, shadow=False)
p.line(fx, fy+420*0.667, fx+744, fy+420*0.667, C["oxide"], 1, dash="6 6")
p.text(fx+12, fy+446, "Composition sketch: light from left, product on lower third, 60% negative space (illustration, not a photograph)", "AV Sans", 13, C["stone"])
p.rect(fx, fy+480, 360, 200, C["meniscus"]); p.text(fx+20, fy+530, "Meniscus close-up", "AV Display Light Italic", 30, C["chalk"])
p.raw(f'<path d="M{fx+20},{fy+640} L{fx+20},{fy+560} C{fx+20},{fy+590} {fx+50},{fy+600} {fx+110},{fy+600} L{fx+250},{fy+600} C{fx+310},{fy+600} {fx+340},{fy+590} {fx+340},{fy+560} L{fx+340},{fy+640}" fill="none" stroke="{C["celadon"]}" stroke-width="2"/>')
p.rect(fx+384, fy+480, 360, 200, C["celadon"]); p.text(fx+404, fy+590, "Skin, unretouched", "AV Display Light Italic", 30, C["ink"])
save(p, f"{tmp}/p05_5", png=False); pages.append(f"{tmp}/p05_5.pdf")
merge_pdfs(pages, f"{D}/presentation/AUREVA_Phase05_Visual-Identity.pdf")
import cairosvg
for i in range(1,6): cairosvg.svg2png(url=f"{tmp}/p05_{i}.svg", write_to=f"{D}/presentation/AUREVA_Phase05_Board-{i}.png", output_width=1920)
print("ok")
