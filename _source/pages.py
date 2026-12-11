import sys, os, html; sys.path.insert(0, os.path.expanduser('~/brand'))
import brandlib as B, cairosvg
from fontTools.ttLib import TTFont
C = B.C
FONTMAP = {  # css family -> ttf for metrics
 "AV Display Light":"NewsreaderDisplay-Light","AV Display":"NewsreaderDisplay-Regular","AV Display Medium":"NewsreaderDisplay-Medium",
 "AV Display Light Italic":"NewsreaderDisplay-LightItalic","AV Text":"NewsreaderText-Regular","AV Text Medium":"NewsreaderText-Medium",
 "AV Text Italic":"NewsreaderText-Italic","AV Sans":"InstrumentSans-Regular","AV Sans Medium":"InstrumentSans-Medium","AV Sans SemiBold":"InstrumentSans-SemiBold"}
_m = {}
def metrics(fam):
    if fam not in _m:
        f = TTFont(os.path.expanduser(f"~/.fonts/{FONTMAP[fam]}.ttf")); _m[fam] = (f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
    return _m[fam]
def tw(s, fam, size, ls=0):
    cmap, hmtx, upm = metrics(fam); w = 0
    for ch in s:
        g = cmap.get(ord(ch)); w += (hmtx[g][0] if g else upm*0.5)
    return w*size/upm + ls*max(len(s)-1,0)

class Page:
    def __init__(s, w, h, bg=None):
        s.w, s.h, s.el = w, h, []
        if bg: s.rect(0, 0, w, h, bg)
    def raw(s, x): s.el.append(x); return s
    def rect(s, x, y, w, h, fill, rx=0, stroke=None, sw=1, opacity=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        return s.raw(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{fill}"{st} opacity="{opacity}"/>')
    def line(s, x1, y1, x2, y2, stroke, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return s.raw(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def text(s, x, y, t, fam="AV Sans", size=16, fill=None, anchor="start", ls=0, upper=False, opacity=1):
        fill = fill or C["ink"]; t = t.upper() if upper else t
        return s.raw(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{fam}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" opacity="{opacity}">{html.escape(t)}</text>')
    def para(s, x, y, t, width, fam="AV Sans", size=16, lh=1.45, fill=None, ls=0):
        """Wrapped paragraph(s); returns y after last line. '\n' = new paragraph."""
        yy = y
        for para in t.split("\n"):
            words = para.split(" "); line = ""
            for w in words:
                cand = (line + " " + w).strip()
                if tw(cand, fam, size, ls) > width and line:
                    s.text(x, yy, line, fam, size, fill, ls=ls); yy += size*lh; line = w
                else: line = cand
            if line: s.text(x, yy, line, fam, size, fill, ls=ls); yy += size*lh
            yy += size*lh*0.45
        return yy
    def logo(s, L, x, y, colors, scale=1.0):
        s.raw(f'<g transform="translate({x:.2f},{y:.2f}) scale({scale:.4f})">')
        for d, role in L.layers: s.raw(f'<path d="{d}" fill="{colors[role]}"/>')
        return s.raw('</g>')
    def path(s, d, fill, transform=""):
        return s.raw(f'<path d="{d}" fill="{fill}" transform="{transform}"/>')
    def svg(s, extra_defs=""):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}">'
                f'<defs>{extra_defs}</defs>' + "".join(s.el) + '</svg>')

def form_d(w, h, x=0, y=0):
    """SVG path of the Form fitted to box (x,y,w,h) — keeps master proportions if h is None."""
    p = B.form_path(100, 136); sx = w/100; sy = h/136
    import pathops
    from fontTools.pens.transformPen import TransformPen
    out = pathops.Path(); p.draw(TransformPen(out.getPen(), (sx, 0, 0, -sy, x, y + h)))
    return B.to_svg_d(out)

def save(page_or_svg, base, pdf=True, png=True, png_w=None, eps=False):
    svg = page_or_svg.svg() if isinstance(page_or_svg, Page) else page_or_svg
    os.makedirs(os.path.dirname(base), exist_ok=True)
    open(base + ".svg", "w").write(svg)
    if pdf: cairosvg.svg2pdf(bytestring=svg.encode(), write_to=base + ".pdf")
    if png: cairosvg.svg2png(bytestring=svg.encode(), write_to=base + ".png", output_width=png_w)
    if eps: cairosvg.svg2eps(bytestring=svg.encode(), write_to=base + ".eps")
    return base

def merge_pdfs(files, out):
    from pypdf import PdfWriter
    w = PdfWriter()
    for f in files: w.append(f)
    w.write(out)

def hex2rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def rgb2cmyk(rgb):
    r, g, b = [v/255 for v in rgb]; k = 1 - max(r, g, b)
    if k >= 1: return (0, 0, 0, 100)
    c = (1-r-k)/(1-k); m = (1-g-k)/(1-k); y = (1-b-k)/(1-k)
    return tuple(round(v*100) for v in (c, m, y, k))
