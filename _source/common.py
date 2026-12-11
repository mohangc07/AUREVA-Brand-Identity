import sys, os; sys.path.insert(0, os.path.expanduser('~/brand'))
from pages import *
import logo as LG
W, H = 1920, 1080
OUT = os.path.expanduser('~/brand/out')
FULL = LG.WAYS["FullColour"]; WHITE = LG.WAYS["White"]

def chrome(p, section, num, dark=False):
    fg = C["chalk"] if dark else C["stone"]
    p.text(96, 72, "AUREVA", "AV Sans SemiBold", 13, fg, ls=3)
    p.text(200, 72, section.upper(), "AV Sans", 13, fg, ls=2)
    p.text(W-96, H-56, f"{num:02d}", "AV Sans", 13, fg, anchor="end", ls=1)
    p.path(form_d(12, 16.3, W-96-12, 58), C["chalk"] if dark else C["meniscus"])
    return p

def title(p, kicker, t, y=200, x=96, dark=False, size=64):
    p.text(x, y, kicker.upper(), "AV Sans Medium", 15, C["oxide"] if not dark else C["celadon"], ls=3)
    yy = y + size*1.15
    for line in t.split("\n"):
        p.text(x, yy, line, "AV Display Light", size, C["chalk"] if dark else C["ink"]); yy += size*1.1
    return yy

def glass_vessel(p, x, y, w, h, fill_level=0.62, liquid=None, glass="#FFFFFF", glass_op=0.55, shadow=True, uid="v"):
    """Rendered frosted vessel with liquid at a meniscus (illustration, not identity)."""
    liquid = liquid or C["meniscus"]
    if shadow:
        for i in range(10):
            p.raw(f'<ellipse cx="{x+w/2+ w*0.35 + i*3:.1f}" cy="{y+h:.1f}" rx="{w*0.62 + i*7:.1f}" ry="{w*0.06+i*1.4:.1f}" fill="#000" opacity="0.025"/>')
    p.raw(f'<path d="{form_d(w, h, x, y)}" fill="{glass}" opacity="{glass_op}"/>')
    lh = h*fill_level; ly = y + h - lh
    p.raw(f'<path d="{form_d(w*0.9, lh, x+w*0.05, ly)}" fill="{liquid}" opacity="0.92"/>')
    p.raw(f'<path d="{form_d(w, h, x, y)}" fill="none" stroke="{C["ink"]}" stroke-opacity="0.18" stroke-width="1.5"/>')
    p.raw(f'<rect x="{x+w*0.12:.1f}" y="{y+h*0.12:.1f}" width="{w*0.05:.1f}" height="{h*0.7:.1f}" rx="{w*0.025:.1f}" fill="#fff" opacity="0.35"/>')

def side_shadow(p, x, y, w, h, length=None, op=0.02, layers=22):
    """Soft cast shadow to the right of an object whose box is (x,y,w,h); light from the left."""
    length = length or w*2.2
    for i in range(layers):
        t = i/layers
        p.raw(f'<path d="M{x+w*0.15:.1f},{y+h:.1f} L{x+w:.1f},{y+h-h*0.02:.1f} L{x+w+length*(1-t*0.5):.1f},{y+h-h*0.10*(1-t):.1f} L{x+w+length*(1-t*0.5):.1f},{y+h+2:.1f} Z" fill="#2b2a22" opacity="{op}"/>')
