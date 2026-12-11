from common import *
import base64, io, subprocess
from phase06 import PRODUCTS, front_label, BLEED, SLUG
_lab = {}
def label_png(pr):
    if pr["key"] in _lab: return _lab[pr["key"]]
    p, w, h = front_label(pr)
    # trim: render trim area only
    s = p.svg(); off = SLUG + BLEED
    s = s.replace(f'viewBox="0 0 {p.w} {p.h}" width="{p.w}" height="{p.h}"', f'viewBox="{off} {off} {w} {h}" width="{w*12}" height="{h*12}"', 1)
    png = cairosvg.svg2png(bytestring=s.encode())
    _lab[pr["key"]] = (base64.b64encode(png).decode(), w, h); return _lab[pr["key"]]

GRAD = '''<linearGradient id="cyl" x1="0" x2="1" y1="0" y2="0">
<stop offset="0" stop-color="#000" stop-opacity="0.16"/><stop offset="0.18" stop-color="#fff" stop-opacity="0.18"/>
<stop offset="0.5" stop-color="#fff" stop-opacity="0"/><stop offset="0.85" stop-color="#000" stop-opacity="0.10"/><stop offset="1" stop-color="#000" stop-opacity="0.24"/></linearGradient>'''

def product(p, pr, x, base_y, k, shadow=True):
    """Draw front elevation of product; x = left, base_y = floor line, k = px per mm. Returns (w,h) px."""
    b = pr["body"]; w = b["w"]*k; bh = b["h"]*k; ch = b["cap"]*k
    top = base_y - bh
    if shadow: side_shadow(p, x, top-ch, w, bh+ch, (bh+ch)*0.9, op=0.03)
    r = b["r"]*b["w"]*k
    glassc = "#ECEBE5"
    p.raw(f'<path d="M{x},{top+4} L{x+w},{top+4} L{x+w},{base_y-r} Q{x+w},{base_y} {x+w-r},{base_y} L{x+r},{base_y} Q{x},{base_y} {x},{base_y-r} Z" fill="{glassc}"/>')
    # label
    b64, lw, lh = label_png(pr); LW = lw*k*(1.0 if lw<b["w"] else b["w"]*0.92/lw); LH = lh*LW/lw
    lx = x + (w-LW)/2; ly = top + (bh-LH)*(0.55 if pr["key"]!="moisturiser" else 0.5)
    p.raw(f'<image x="{lx:.1f}" y="{ly:.1f}" width="{LW:.1f}" height="{LH:.1f}" xlink:href="data:image/png;base64,{b64}" preserveAspectRatio="none"/>')
    p.raw(f'<path d="M{x},{top+4} L{x+w},{top+4} L{x+w},{base_y-r} Q{x+w},{base_y} {x+w-r},{base_y} L{x+r},{base_y} Q{x},{base_y} {x},{base_y-r} Z" fill="url(#cyl)"/>')
    # neck / shoulder
    if pr["key"] != "moisturiser":
        p.rect(x+w*0.08, top-2, w*0.84, 7, "#DEDDD6")
    # cap: Form top (saddle) in Meniscus
    cw = w*(0.86 if pr["key"]!="moisturiser" else 1.02); cx = x + (w-cw)/2; cy = top - ch
    d = ch*0.16
    p.raw(f'<path d="M{cx},{cy} C{cx},{cy+d*0.75} {cx+cw*0.07},{cy+d} {cx+cw*0.26},{cy+d} L{cx+cw*0.74},{cy+d} C{cx+cw*0.93},{cy+d} {cx+cw},{cy+d*0.75} {cx+cw},{cy} L{cx+cw},{top+3} L{cx},{top+3} Z" fill="{C["meniscus"]}"/>')
    p.raw(f'<path d="M{cx},{cy} C{cx},{cy+d*0.75} {cx+cw*0.07},{cy+d} {cx+cw*0.26},{cy+d} L{cx+cw*0.74},{cy+d} C{cx+cw*0.93},{cy+d} {cx+cw},{cy+d*0.75} {cx+cw},{cy} L{cx+cw},{top+3} L{cx},{top+3} Z" fill="url(#cyl)"/>')
    return w, bh+ch

def scene(p): p.raw(f'<defs>{GRAD}</defs>')
