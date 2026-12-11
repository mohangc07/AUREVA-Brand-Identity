import sys, os; sys.path.insert(0, os.path.expanduser('~/brand'))
import brandlib as B, cairosvg, pathops
C = B.C
WM, WMB = B.wordmark("NewsreaderDisplay-Regular", depth=130)   # font units
CAP = 1400.0  # nominal cap height in font units
MONO_REC, MONO_W, (bx0, bx1, by0, by1, bth) = B.meniscus_A_rec("NewsreaderDisplay-Regular")
def monogram_path():
    body = B.path_from_pen(MONO_REC, (1,0,0,1,0,0))
    band = B.meniscus_band(bx0, bx1, (by0+by1)/2, bth*1.05, 130)
    band = pathops.op(band, B.outer_A("NewsreaderDisplay-Regular", 0), pathops.PathOp.INTERSECTION)
    return B.union([body, band])
MONO = monogram_path()
FORM_W, FORM_H = 100.0, 136.0
FORM = B.form_path(FORM_W, FORM_H)

def place(p, bounds, x, y, h_target, ref_h):
    """Place y-up path so that ref_h font units -> h_target px; (x,y) = left, baseline (svg coords)."""
    s = h_target / ref_h
    return B.flip_svg_path(p, s, x - bounds[0]*s, y), s

class Logo:
    def __init__(s, w, h, layers): s.w, s.h, s.layers = w, h, layers  # layers: list of (d, role)
    def svg(s, colors, bg=None, title="AUREVA logo", pad=0):
        W, H = s.w + 2*pad, s.h + 2*pad
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {H:.2f}" width="{W:.2f}" height="{H:.2f}">',
               f'<title>{title}</title>']
        if bg: out.append(f'<rect width="{W:.2f}" height="{H:.2f}" fill="{bg}"/>')
        out.append(f'<g transform="translate({pad},{pad})">')
        for d, role in s.layers:
            out.append(f'<path d="{d}" fill="{colors[role]}" fill-rule="nonzero"/>')
        out.append('</g></svg>'); return "\n".join(out)

def wordmark_logo(cap=100):
    s = cap / CAP; w = (WMB[2]-WMB[0])*s; top = (WMB[3])*s; bot = -WMB[1]*s
    d, _ = place(WM, WMB, 0, top, cap, CAP)
    return Logo(w, top+bot, [(d, "word")])

def icon_logo(h=136):
    s = h / FORM_H; d = B.flip_svg_path(FORM, s, 0, h)
    return Logo(FORM_W*s, h, [(d, "form")])

def monogram_logo(cap=100):
    b = MONO.bounds; s = cap / CAP
    d = B.flip_svg_path(MONO, s, -b[0]*s, b[3]*s)
    return Logo((b[2]-b[0])*s, (b[3]-b[1])*s, [(d, "word")])

def badge_logo(h=136):
    s = h / FORM_H; fd = B.flip_svg_path(FORM, s, 0, h)
    b = MONO.bounds; mh = h*0.40; ms = mh / CAP
    mw = (b[2]-b[0])*ms; mx = (FORM_W*s - mw)/2; base = h*0.80
    md = B.flip_svg_path(MONO, ms, mx - b[0]*ms, base)
    # knock-out monogram from form -> single compound path (true knockout = transparent)
    form_p = pathops.Path(); pen = form_p.getPen()
    from fontTools.pens.transformPen import TransformPen
    FORM.draw(TransformPen(pen, (s,0,0,-s,0,h)))
    mono_p = pathops.Path(); pen = mono_p.getPen(); MONO.draw(TransformPen(pen, (ms,0,0,-ms,mx-b[0]*ms,base)))
    ko = pathops.op(form_p, mono_p, pathops.PathOp.DIFFERENCE)
    return Logo(FORM_W*s, h, [(B.to_svg_d(ko), "form")])

def horizontal_logo(cap=100):
    fh = cap*1.30; s = fh/FORM_H; fw = FORM_W*s; gap = cap*0.62
    ws = cap/CAP; ww = (WMB[2]-WMB[0])*ws
    H = fh; base = fh - (fh-cap)/2   # vertically centre caps on form
    fd = B.flip_svg_path(FORM, s, 0, fh)
    wd, _ = place(WM, WMB, fw+gap, base, cap, CAP)
    return Logo(fw+gap+ww, H + max(0, -WMB[1]*ws - (fh-base)), [(fd, "form"), (wd, "word")])

def stacked_logo(cap=100):
    ws = cap/CAP; ww = (WMB[2]-WMB[0])*ws
    fh = cap*1.9; s = fh/FORM_H; fw = FORM_W*s; gap = cap*0.75
    fd = B.flip_svg_path(FORM, s, (ww-fw)/2, fh)
    base = fh + gap + cap
    wd, _ = place(WM, WMB, 0, base, cap, CAP)
    return Logo(ww, base + (-WMB[1]*ws), [(fd, "form"), (wd, "word")])

LOGOS = {
  "AUREVA_Primary-Wordmark": wordmark_logo,
  "AUREVA_Secondary-FormBadge": badge_logo,
  "AUREVA_Horizontal": horizontal_logo,
  "AUREVA_Stacked": stacked_logo,
  "AUREVA_Monogram": monogram_logo,
  "AUREVA_Icon-Form": icon_logo,
}
WAYS = {
  "FullColour": {"word": C["ink"], "form": C["meniscus"]},
  "Black": {"word": "#000000", "form": "#000000"},
  "White": {"word": "#FFFFFF", "form": "#FFFFFF"},
  "Mono-Meniscus": {"word": C["meniscus"], "form": C["meniscus"]},
}
if __name__ == "__main__":
    out = sys.argv[1]
    for sub in ("svg","png","eps","pdf"): os.makedirs(f"{out}/{sub}", exist_ok=True)
    for name, fn in LOGOS.items():
        L = fn()
        for way, cols in WAYS.items():
            svg = L.svg(cols, title=f"{name} {way}")
            base = f"{name}_{way}"
            open(f"{out}/svg/{base}.svg","w").write(svg)
            target_w = 2400 if L.w > L.h*1.5 else 1200
            cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{out}/png/{base}.png", output_width=target_w)
            cairosvg.svg2eps(bytestring=svg.encode(), write_to=f"{out}/eps/{base}.eps")
            cairosvg.svg2pdf(bytestring=svg.encode(), write_to=f"{out}/pdf/{base}.pdf")
    # favicon / app icon sizes for the badge
    L = badge_logo(); sq = max(L.w, L.h)
    for px in (16, 32, 180, 512, 1024):
        if px <= 32: L = icon_logo()
        else: L = badge_logo()
        sq = max(L.w, L.h); pad = sq*0.12
        svg = Logo(L.w, L.h, L.layers).svg(WAYS["FullColour"], bg=None, pad=pad)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{out}/png/AUREVA_AppIcon_{px}px.png", output_height=px)
    print("done")
