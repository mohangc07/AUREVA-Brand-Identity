from render import *
from phase06 import PRODUCTS, D, crop_marks, PT
import logo as LG
tmp = os.path.expanduser("~/brand/tmp"); pages = []

def stage(p, floor_y, wall=C["chalk"], floor="#E6E1D6"):
    p.rect(0, 0, W, H, wall); p.rect(0, floor_y, W, H-floor_y, floor)

# ---------- Carton dieline (serum) in mm ----------
def carton_dieline():
    bw, bd, bh, glue, tuck = 38, 38, 112, 12, 16
    panels = [("side", bd), ("front", bw), ("side2", bd), ("back", bw)]
    Wd = glue + 2*bw + 2*bd + 40; Hd = bh + 2*(bd + tuck) + 40
    p = Page(Wd, Hd); p.rect(0, 0, Wd, Hd, "#FFFFFF")
    ox, oy = 20, 20 + bd + tuck
    CUT, FOLD = "#EC008C", "#00AEEF"
    # artwork with 3mm bleed behind panels
    x = ox + glue
    for name, pw in panels:
        col = C["meniscus"] if name in ("front", "back") else C["chalk"]
        p.rect(x-3 if name=="side" else x, oy-3, pw+(3 if name=="side" else 0)+(3 if name=="back" else 0), bh+6, col)
        x += pw
    fx = ox + glue + bd  # front panel x
    L = LG.wordmark_logo(100); s = 26/L.w; p.logo(L, fx+(bw-26)/2, oy+14, WHITE, s)
    p.text(fx+bw/2, oy+14+L.h*s+5, "02 · TREAT", "AV Sans SemiBold", 5.5*PT, C["chalk"], anchor="middle", ls=0.4)
    p.text(fx+bw/2, oy+52, "Renewal", "AV Display", 12*PT, C["chalk"], anchor="middle")
    p.text(fx+bw/2, oy+57, "Serum", "AV Display", 12*PT, C["chalk"], anchor="middle")
    # die-cut Form window
    p.raw(f'<path d="{form_d(14, 19, fx+(bw-14)/2, oy+70)}" fill="#FFFFFF" stroke="{CUT}" stroke-width="0.25"/>')
    p.text(fx+bw/2, oy+bh-6, "30 ml e · 1.0 fl oz", "AV Sans", 5.5*PT, C["chalk"], anchor="middle")
    # side panel: formula line
    sx = ox + glue + bd + bw + 4
    p.text(sx, oy+20, "Read the formula.", "AV Display Light Italic", 8*PT, C["meniscus"])
    for j, (n, v) in enumerate([("Niacinamide", 5.0), ("N-acetyl glucosamine", 2.0)]):
        yj = oy + 34 + j*9; p.text(sx, yj, n, "AV Sans", 5.5*PT, C["ink"]); p.text(sx+30, yj, f"{v:.1f}%", "AV Sans Medium", 5.5*PT, C["ink"], anchor="end")
        p.rect(sx, yj+1.2, 30*v/10, 0.8, C["oxide"])
    p.text(sx, oy+bh-8, "[placeholder values]", "AV Sans", 4.6*PT, C["stone"])
    # back panel
    bx = ox + glue + 2*bd + bw + 4
    p.para(bx, oy+14, "A lightweight fluid for uneven texture and tone. Evening, 3–4 drops before moisturiser. Not an exfoliant; not a substitute for SPF.", 30, "AV Sans", 5.4*PT, 1.3, fill=C["chalk"])
    p.para(bx, oy+52, "INCI: [placeholder]. [Responsible Person, origin, batch, GTIN — verify]. Carton: FSC-certified board [verify grade]. Recycle with paper.", 30, "AV Sans", 4.8*PT, 1.3, fill=C["celadon"])
    p.text(bx, oy+bh-6, "Exactly enough.", "AV Display Light Italic", 8*PT, C["chalk"])
    # dieline: body rectangle & folds
    x0 = ox; x1 = ox + glue + 2*bw + 2*bd
    p.raw(f'<path d="M{ox+glue},{oy} L{ox},{oy+4} L{ox},{oy+bh-4} L{ox+glue},{oy+bh}" fill="none" stroke="{CUT}" stroke-width="0.25"/>')
    xs = [ox+glue]; 
    for n, pw in panels: xs.append(xs[-1]+pw)
    for xx in xs[:-1]: p.line(xx, oy, xx, oy+bh, FOLD, 0.25, dash="1.5 1")
    p.line(xs[-1], oy, xs[-1], oy+bh, CUT, 0.25)
    # top: tuck flap on front panel, dust flaps on sides; bottom same mirrored (tuck on back)
    for (top) in (True, False):
        yb = oy if top else oy+bh; sg = -1 if top else 1
        for i, (n, pw) in enumerate(panels):
            xa = xs[i]; xb = xs[i+1]
            tuck_panel = "front" if top else "back"
            if n == tuck_panel:
                p.raw(f'<path d="M{xa},{yb} L{xa},{yb+sg*bd} L{xa+2},{yb+sg*(bd+tuck)} L{xb-2},{yb+sg*(bd+tuck)} L{xb},{yb+sg*bd} L{xb},{yb}" fill="none" stroke="{CUT}" stroke-width="0.25"/>')
                p.line(xa, yb, xb, yb, FOLD, 0.25, dash="1.5 1"); p.line(xa, yb+sg*bd, xb, yb+sg*bd, FOLD, 0.25, dash="1.5 1")
            elif n in ("side", "side2"):
                p.raw(f'<path d="M{xa},{yb} L{xa+1},{yb+sg*bd*0.55} L{xb-6},{yb+sg*bd*0.55} L{xb},{yb}" fill="none" stroke="{CUT}" stroke-width="0.25"/>')
                p.line(xa, yb, xb, yb, FOLD, 0.25, dash="1.5 1")
            else:
                p.line(xa, yb, xb, yb, CUT, 0.25)
    p.text(20, Hd-8, "AUREVA Renewal Serum carton · RTE 38×38×112 mm · magenta cut · cyan fold · 3 mm bleed · verify with converter", "AV Sans", 2.6, "#000")
    svg = p.svg().replace(f'width="{p.w}" height="{p.h}"', f'width="{Wd}mm" height="{Hd}mm"', 1)
    base = f"{D}/exports/print/AUREVA_Serum_Carton_Dieline_38x38x112mm"
    open(base+".svg","w").write(svg); cairosvg.svg2pdf(bytestring=svg.encode(), write_to=base+".pdf")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{D}/exports/preview/AUREVA_Serum_Carton_Dieline.png", dpi=300)
carton_dieline()

# ---------- Board 1: collection ----------
p = Page(W, H); scene(p); stage(p, 820)
title(p, "Phase 06 · Packaging", "The collection.", y=150, size=52)
k = 3.9; x = 700
for pr in PRODUCTS:
    w, h = product(p, pr, x, 820, k); x += w + 100
p.text(96, 1000, "Digital rendering of the packaging design — not a photograph of a manufactured product.", "AV Sans", 14, C["stone"])
chrome(p, "Phase 06 · Packaging", 1)
save(p, f"{tmp}/p06_1", png=False); pages.append(f"{tmp}/p06_1.pdf")

# ---------- Board 2: system logic ----------
p = Page(W, H, C["chalk"]); scene(p); chrome(p, "Phase 06 · System", 2)
title(p, "Naming & colour coding", "Step, function, formula.", y=170, size=52)
rows = [("01 · Cleanse","Purifying Cleanser","Celadon label","150 ml PCR-PET, frosted · disc-top","Amino-acid surfactants 8% · Panthenol 0.5%"),
        ("02 · Treat","Renewal Serum","Meniscus label (reversed)","30 ml frosted glass · push-button dropper","Niacinamide 5% · NAG 2%"),
        ("03 · Moisturise","Daily Moisturizer","Chalk label","50 ml frosted glass jar · concave lid","Glycerin 5% · Squalane 3% · Ceramide NP 0.2%")]
hd = ["Step","Product name","Colour code","Primary pack","Key actives [placeholder]"]; xs = [96, 330, 640, 920, 1380]
for i, h_ in enumerate(hd): p.text(xs[i], 350, h_.upper(), "AV Sans SemiBold", 13, C["stone"], ls=2)
for r, row in enumerate(rows):
    y = 410 + r*90; p.line(96, y-40, 1824, y-40, "#0000001c")
    sw = [C["celadon"], C["meniscus"], C["chalk"]][r]; p.rect(xs[2], y-22, 28, 28, sw, stroke="#00000030")
    for i, t in enumerate(row):
        p.text(xs[i] + (40 if i == 2 else 0), y, t, "AV Display" if i == 1 else "AV Sans", 26 if i == 1 else 17)
p.para(96, 720, "Why this works: the cap is the constant — always Meniscus Green, always the Form — so the range reads as one family from across a room. The label colour tells you which step you are holding; the step number tells you the order. Names stay plain and functional so the actives can be the hero.", 1100, "AV Text", 22)
p.para(1300, 720, "Mentor note: colour-coding by step (not by skin concern) keeps the system extendable — a fourth product slots in as 04 without a new colour.", 520, "AV Text Italic", 20, fill=C["meniscus"])
save(p, f"{tmp}/p06_2", png=False); pages.append(f"{tmp}/p06_2.pdf")

# ---------- Board 3: label hierarchy ----------
p = Page(W, H, C["chalk"]); chrome(p, "Phase 06 · Information hierarchy", 3)
title(p, "Front & back label", "Read in four seconds, trust in forty.", y=170, size=52)
for i, (img, x) in enumerate([("Cleanser_Front", 96), ("Cleanser_Back", 560)]):
    import base64
    b = base64.b64encode(open(f"{D}/exports/preview/AUREVA_{img}-Label.png","rb").read()).decode()
    p.raw(f'<image x="{x}" y="300" width="420" height="{420*(85+22)/(48+22):.0f}" xlink:href="data:image/png;base64,{b}"/>')
steps = [("1","Brand","Wordmark, top centre — recognition, not shouting."),("2","Step & function","01 · CLEANSE — the order of the ritual."),
         ("3","Product name","Newsreader Display — the human name."),("4","Formula line","Key actives with % and scale bar — the proof."),
         ("5","Net content","Legal requirement, ml + fl oz [verify by market]."),("6","Back: explain","What it does, how to use, what it won't do."),
         ("7","Back: comply","INCI, warnings, Responsible Person, PAO, batch, GTIN — all marked [verify].")]
y = 330
for n, h_, t in steps:
    p.text(1080, y, n, "AV Display", 34, C["oxide"]); p.text(1130, y-6, h_, "AV Sans SemiBold", 16); p.para(1130, y+20, t, 640, "AV Text", 19); y += 92
save(p, f"{tmp}/p06_3", png=False); pages.append(f"{tmp}/p06_3.pdf")

# ---------- Board 4: materials & verification ----------
p = Page(W, H, C["chalk"]); chrome(p, "Phase 06 · Materials & specification", 4)
title(p, "Materials & specification", "Stock components, one custom part.", y=170, size=52)
spec = [("The Meniscus top shell","Custom PP injection moulded shell with a saddle-cut concave top, colour Meniscus Green (masterbatch match). Snaps onto stock closures in 2 diameters. Needs thread/lug orientation so the concave faces the label.","Tooling cost, MOQ, orientation — VERIFY with supplier"),
        ("Cleanser bottle","150 ml PCR-PET cylinder, frosted finish, 24/410. Disc-top dispensing closure (stock).","PCR %, compatibility with formula — VERIFY"),
        ("Serum bottle","30 ml frosted flint glass, 18/415, push-button dropper (stock).","Dropper compatibility & dose — VERIFY"),
        ("Moisturiser jar","50 ml frosted glass jar, 58 mm, PP inner liner. Lid takes the Meniscus top. Consider airless if actives are oxidation-sensitive.","Format choice with chemist — VERIFY"),
        ("Labels","Uncoated textured paper PS label, water-resistant varnish on cleanser. Printed CMYK + Meniscus spot where possible.","Substrate in shower conditions — VERIFY"),
        ("Carton (serum only)","FSC-certified folding boxboard, uncoated, with die-cut Form window. Cleanser and moisturiser ship without cartons.","Board grade & FSC claim — VERIFY")]
y = 330
for a, b, c in spec:
    p.text(96, y, a, "AV Display", 24); y2 = p.para(520, y-6, b, 820, "AV Text", 18); p.text(1400, y-6, c, "AV Sans Medium", 14, C["oxide"]); y = max(y2, y+40) + 28
save(p, f"{tmp}/p06_4", png=False); pages.append(f"{tmp}/p06_4.pdf")

# ---------- Board 5: carton + collection box / unboxing ----------
p = Page(W, H); scene(p); stage(p, 860, C["celadon"], "#C9D3C9"); chrome(p, "Phase 06 · Box & unboxing", 5)
title(p, "Box & unboxing", "Open, lift, read.", y=170, size=52)
# collection box open: base tray with three products, lid leaning
bx, by, bw_, bh_ = 760, 560, 860, 300
p.rect(bx, by, bw_, bh_, C["meniscus"])
p.rect(bx+18, by+18, bw_-36, 40, "#24392F")
k = 2.6; xx = bx + 120
for pr in PRODUCTS:
    w, h = product(p, pr, xx, by+80, k, shadow=False); xx += w + 150
p.rect(bx, by+80, bw_, bh_-80, C["meniscus"])
L = LG.horizontal_logo(26); p.logo(L, bx+(bw_-L.w)/2, by+170, WHITE)
p.text(bx+bw_/2, by+250, "THE MEASURED RITUAL · 01 02 03", "AV Sans SemiBold", 14, C["celadon"], anchor="middle", ls=3)
side_shadow(p, bx, by, bw_, bh_, 300, op=0.015)
# insert card
p.rect(250, 600, 360, 250, C["chalk"]); p.text(280, 660, "Read the formula.", "AV Display Light Italic", 30, C["meniscus"])
p.para(280, 710, "Three steps. Every active, with its percentage, on the front. Refills for the serum and moisturiser are on their way. [placeholder]", 300, "AV Text", 16)
steps = ["1  Sleeve slides off — Form die-cut reveals the caps", "2  Lift lid — insert card: 'Read the formula.'", "3  Products sit in a pulp tray, caps aligned at one height — the meniscus line", "4  No plastic film, no tissue: printed 'Measured' pattern inside the lid"]
y = 350
for s_ in steps: p.text(96, y, s_, "AV Sans", 17); y += 34
save(p, f"{tmp}/p06_5", png=False); pages.append(f"{tmp}/p06_5.pdf")

# ---------- Board 6: dieline preview ----------
p = Page(W, H, C["chalk"]); chrome(p, "Phase 06 · Carton dieline", 6)
title(p, "Serum carton", "Reverse tuck end with Form window.", y=170, size=52)
b = base64.b64encode(open(f"{D}/exports/preview/AUREVA_Serum_Carton_Dieline.png","rb").read()).decode()
p.raw(f'<image x="96" y="300" width="1300" height="700" preserveAspectRatio="xMinYMin meet" xlink:href="data:image/png;base64,{b}"/>')
p.para(1440, 330, "Print-ready PDF in 05-Packaging/exports/print. Magenta = cut, cyan dashed = fold, 3 mm bleed. Confirm against the converter's own dieline before release.", 380, "AV Text", 19)
save(p, f"{tmp}/p06_6", png=False); pages.append(f"{tmp}/p06_6.pdf")

merge_pdfs(pages, f"{D}/presentation/AUREVA_Phase06_Packaging.pdf")
for i in range(1, 7): cairosvg.svg2png(url=f"{tmp}/p06_{i}.svg", write_to=f"{D}/presentation/AUREVA_Phase06_Board-{i}.png", output_width=1920)
print("ok")
