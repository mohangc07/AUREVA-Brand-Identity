from common import *
import logo as LG
D = f"{OUT}/05-Packaging"; [os.makedirs(f"{D}/{s}", exist_ok=True) for s in ("exports/print","exports/preview","presentation","working")]
tmp = os.path.expanduser("~/brand/tmp")
PT = 0.3528  # mm per point
BLEED, SLUG = 3.0, 8.0

PRODUCTS = [
 dict(key="cleanser", step="01", verb="Cleanse", name="Purifying Cleanser", desc="Gentle gel cleanser", vol="150 ml", oz="5.07 fl oz",
      actives=[("Amino-acid surfactant blend", 8.0), ("Panthenol", 0.5)], scale=10, bg=C["celadon"], fg=C["ink"], acc=C["oxide"], sub=C["meniscus"],
      label=(48, 85), use="Massage onto damp skin, morning and evening. Rinse well.", what="Removes sunscreen, oil and the day without a tight feeling.",
      wont="Not a makeup remover for waterproof formulas.", pao="12M",
      body=dict(w=50, h=118, cap=24, r=0.16), container="150 ml PCR-PET cylinder bottle, frosted, 24/410 neck · disc-top dispensing closure with Meniscus top shell"),
 dict(key="serum", step="02", verb="Treat", name="Renewal Serum", desc="Texture & tone serum", vol="30 ml", oz="1.0 fl oz",
      actives=[("Niacinamide", 5.0), ("N-acetyl glucosamine", 2.0)], scale=10, bg=C["meniscus"], fg=C["chalk"], acc=C["celadon"], sub=C["celadon"],
      label=(38, 52), use="Evening. Three to four drops on clean, dry skin before moisturiser.", what="A lightweight fluid for uneven texture and tone.",
      wont="Not an exfoliant. Not a substitute for daily SPF.", pao="6M",
      body=dict(w=34, h=78, cap=24, r=0.16), container="30 ml frosted flint glass cylinder, 18/415 neck · push-button dropper with Meniscus top shell"),
 dict(key="moisturiser", step="03", verb="Moisturise", name="Daily Moisturizer", desc="Barrier cream, light", vol="50 ml", oz="1.7 fl oz",
      actives=[("Glycerin", 5.0), ("Squalane", 3.0), ("Ceramide NP", 0.2)], scale=10, bg=C["chalk"], fg=C["ink"], acc=C["oxide"], sub=C["meniscus"],
      label=(60, 30), use="Morning and evening, after serum. Follow with SPF by day.", what="Replenishes moisture and supports the skin barrier.",
      wont="Contains no SPF.", pao="12M",
      body=dict(w=66, h=40, cap=20, r=0.12), container="50 ml frosted glass jar, 58 mm · screw lid with concave Meniscus top; PP inner liner"),
]

def crop_marks(p, x, y, w, h, off):
    L = 5; c = "#000"
    for (cx, cy) in [(x, y), (x+w, y), (x, y+h), (x+w, y+h)]:
        sx = -1 if cx == x else 1; sy = -1 if cy == y else 1
        p.line(cx+sx*off, cy, cx+sx*(off+L), cy, c, 0.12); p.line(cx, cy+sy*off, cx, cy+sy*(off+L), c, 0.12)

def label_page(w, h, bg):
    W2, H2 = w + 2*(BLEED+SLUG), h + 2*(BLEED+SLUG)
    p = Page(W2, H2); p.rect(0, 0, W2, H2, "#FFFFFF")
    o = SLUG; p.rect(o, o, w+2*BLEED, h+2*BLEED, bg)
    return p, o + BLEED, o + BLEED

def mm_svg(p, w, h):
    s = p.svg(); W2, H2 = w + 2*(BLEED+SLUG), h + 2*(BLEED+SLUG)
    return s.replace(f'width="{p.w}" height="{p.h}"', f'width="{W2}mm" height="{H2}mm"', 1)

def front_label(pr):
    w, h = pr["label"]; p, x0, y0 = label_page(w, h, pr["bg"]); fg, acc = pr["fg"], pr["acc"]
    wide = w > h
    L = LG.wordmark_logo(100); cols = {"word": fg, "form": fg}
    if not wide:
        lw = w*0.62; s = lw/L.w; p.logo(L, x0+(w-lw)/2, y0+h*0.09, cols, s)
        p.text(x0+w/2, y0+h*0.09 + L.h*s + 5.2, f"{pr['step']}  ·  {pr['verb'].upper()}", "AV Sans SemiBold", 6*PT, fg, anchor="middle", ls=0.5)
        yy = y0 + h*0.42
        p.text(x0+w/2, yy, pr["name"].split()[0], "AV Display", 13.5*PT, fg, anchor="middle")
        p.text(x0+w/2, yy + 13.5*PT*1.05, pr["name"].split()[1], "AV Display", 13.5*PT, fg, anchor="middle")
        p.text(x0+w/2, yy + 13.5*PT*1.05 + 9*PT*1.4, pr["desc"], "AV Text Italic", 8*PT, fg, anchor="middle")
        # formula line
        fy = y0 + h*0.70; fx = x0 + w*0.14; fw = w*0.72
        for j, (n, v) in enumerate(pr["actives"][:2]):
            yj = fy + j*6.2
            p.text(fx, yj, n, "AV Sans", 5.6*PT, fg); p.text(fx+fw, yj, f"{v:.1f}%", "AV Sans Medium", 5.6*PT, fg, anchor="end")
            p.rect(fx, yj+1.0, fw*v/pr["scale"], 0.7, acc); p.rect(fx+fw*v/pr["scale"], yj+1.25, fw*(1-v/pr["scale"]), 0.2, fg, opacity=0.35)
        p.text(x0+w/2, y0+h-5.0, f"{pr['vol']} e  ·  {pr['oz']}", "AV Sans", 6*PT, fg, anchor="middle")
    else:  # jar band label
        lw = w*0.40; s = lw/L.w; p.logo(L, x0+4, y0+5, cols, s)
        p.text(x0+4, y0+5+L.h*s+4.2, f"{pr['step']}  ·  {pr['verb'].upper()}", "AV Sans SemiBold", 5.5*PT, fg, ls=0.5)
        p.text(x0+4, y0+h*0.70, pr["name"], "AV Display", 9.5*PT, fg)
        p.text(x0+4, y0+h*0.70+9.5*PT*1.3, pr["desc"], "AV Text Italic", 6.5*PT, fg)
        fx = x0 + w*0.60; fw = w*0.34
        for j, (n, v) in enumerate(pr["actives"]):
            yj = y0 + 7 + j*5.6
            p.text(fx, yj, n, "AV Sans", 5.4*PT, fg); p.text(fx+fw, yj, f"{v:.1f}%", "AV Sans Medium", 5.4*PT, fg, anchor="end")
            p.rect(fx, yj+0.9, fw*v/pr["scale"], 0.6, acc); p.rect(fx+fw*v/pr["scale"], yj+1.1, fw*(1-v/pr["scale"]), 0.2, fg, opacity=0.35)
        p.text(fx+fw, y0+h-3.5, f"{pr['vol']} e · {pr['oz']}", "AV Sans", 5.6*PT, fg, anchor="end")
    crop_marks(p, x0, y0, w, h, BLEED+1)
    return p, w, h

def back_label(pr):
    w, h = pr["label"]; p, x0, y0 = label_page(w, h, pr["bg"]); fg = pr["fg"]
    m = 3.0; x = x0+m; cw = w-2*m; y = y0+m+2.2
    sz = 6*PT; sm = 5.5*PT
    def para(y, t, f="AV Sans", s=sm, lh=1.28, col=None):
        return p.para(x, y, t, cw, f, s, lh, fill=col or fg) - s*0.45*lh
    if w > h:  # jar: back label on base, keep shorter text
        y = para(y, f"{pr['name']} — {pr['desc']}.", "AV Sans SemiBold", sm)
        y = para(y, f"Use: {pr['use']} {pr['wont']}")
        y = para(y, "Ingredients (INCI): [placeholder — to be supplied by formulator]", s=5*PT)
        y = para(y, "[Responsible person, address, country of origin — verify] · Batch / Exp: [on base]", s=5*PT)
    elif h < 60:
        sz, sm = 5.6*PT, 4.9*PT
        y = para(y, pr["what"], "AV Text", sz) + 0.6
        y = para(y, f"Use — {pr['use']}", s=sm) + 0.4
        y = para(y, f"Won't — {pr['wont']}", s=sm) + 0.4
        y = para(y, "INCI: [placeholder — from formulator]", s=sm) + 0.4
        y = para(y, "External use only. Avoid eyes. [Warnings, Responsible Person, origin — verify]", s=4.6*PT)
    else:
        y = para(y, pr["what"], "AV Text", sz)
        y += 0.8
        y = para(y, f"How to use — {pr['use']}", "AV Sans", sm) + 0.8
        y = para(y, f"What it won't do — {pr['wont']}", "AV Sans", sm) + 0.8
        y = para(y, "Why it's here — " + "; ".join(f"{n} {v:.1f}%" for n, v in pr["actives"]) + ". [placeholder values]", "AV Sans", sm)
        y += 0.8
        y = para(y, "Ingredients (INCI): [placeholder — full list to be supplied by the formulator and checked by the safety assessor]", "AV Sans", 5*PT) + 0.8
        y = para(y, "For external use only. Avoid contact with eyes. Discontinue use if irritation occurs. [Warnings — verify]", "AV Sans", 5*PT)
        y = para(y, "[Responsible Person name & EU/UK address — verify]  ·  Made in [country — verify]  ·  Batch & Exp: see base", "AV Sans", 5*PT)
    # PAO + recycling + net content + barcode placeholder
    by = y0 + h - m - 7.5
    p.raw(f'<path d="{form_d(4.4, 6, x, by)}" fill="none" stroke="{fg}" stroke-width="0.25"/>')
    p.text(x+2.2, by+4.4, pr["pao"], "AV Sans SemiBold", 4.2*PT, fg, anchor="middle")
    p.rect(x+w-2*m-16, by-1, 16, 8.5, "#FFFFFF"); 
    for i in range(22): p.rect(x+w-2*m-15+i*0.65, by, 0.3 if i%3 else 0.45, 6, "#000")
    p.text(x+w-2*m-8, by+7.7, "[GTIN placeholder]", "AV Sans", 3.2*PT, "#000", anchor="middle")
    p.text(x+6.5, by+4.4, f"{pr['vol']} e", "AV Sans Medium", sm, fg)
    crop_marks(p, x0, y0, w, h, BLEED+1)
    return p, w, h

def export_labels():
  made = []
  for pr in PRODUCTS:
    for side, fn in (("Front", front_label), ("Back", back_label)):
        p, w, h = fn(pr)
        base = f"{D}/exports/print/AUREVA_{pr['key'].title()}_{side}-Label_{w}x{h}mm_3mm-bleed"
        svg = mm_svg(p, w, h)
        open(base + ".svg", "w").write(svg)
        cairosvg.svg2pdf(bytestring=svg.encode(), write_to=base + ".pdf")
        cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{D}/exports/preview/AUREVA_{pr['key'].title()}_{side}-Label.png", dpi=600)
        made.append(base)
  return made
if __name__ == "__main__": export_labels()
