import os, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
import pathops

FONTDIR = os.path.expanduser("~/.fonts")
_fonts = {}
def font(name):
    if name not in _fonts:
        f = TTFont(f"{FONTDIR}/{name}.ttf"); _fonts[name] = (f, f.getGlyphSet(), f.getBestCmap())
    return _fonts[name]

# ---------- Colour system ----------
C = dict(
    ink="#24282A",        # Ink — primary text / logo
    meniscus="#2F4B43",   # Meniscus Green — signature colour
    celadon="#D6DFD6",    # Celadon — light tint
    chalk="#F3F1EB",      # Chalk — primary background
    oxide="#A4543A",      # Oxide — actives / measure accent (small use)
    stone="#666B64",      # Stone — secondary text / rules (AA on Chalk)
    white="#FFFFFF",
)

def path_from_pen(rec, tf):
    p = pathops.Path(); pen = p.getPen()
    tp = TransformPen(pen, tf); rec.replay(tp); return p

def glyph_rec(fname, ch):
    f, gs, cmap = font(fname); rec = RecordingPen(); gs[cmap[ord(ch)]].draw(rec)
    return rec, gs[cmap[ord(ch)]].width

def meniscus_A_rec(fname, dip=0.0, rise=None):
    """A glyph whose crossbar is replaced by a meniscus (concave) band."""
    rec, w = glyph_rec(fname, "A")
    # split contours
    conts, cur = [], []
    for op, args in rec.value:
        cur.append((op, args))
        if op in ("closePath", "endPath"): conts.append(cur); cur = []
    bar = [c for c in conts if len(c) <= 6][0]
    rest = [c for c in conts if c is not bar]
    xs = [a[0][0] for op, a in bar if a]; ys = [a[0][1] for op, a in bar if a]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    th = y1 - y0
    r = RecordingPen(); r.value = [e for c in rest for e in c]
    return r, w, (x0, x1, y0, y1, th)

def hull(pts):
    pts = sorted(set(pts))
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]

def outer_A(fname, dx):
    rec, w = glyph_rec(fname, "A")
    conts, cur = [], []
    for op, args in rec.value:
        if args: cur += list(args)
        if op in ("closePath", "endPath"): conts.append(cur); cur = []
    pts = hull([q for q in max(conts, key=len) if q[1] > 45])
    p = pathops.Path(); pen = p.getPen(); pen.moveTo((pts[0][0]+dx, pts[0][1]))
    for q in pts[1:]: pen.lineTo((q[0]+dx, q[1]))
    pen.closePath(); return p

def meniscus_band(x0, x1, ymid, th, depth, extend=40):
    """Concave band: edges higher by `depth` than the centre. Returns pathops Path."""
    p = pathops.Path(); pen = p.getPen()
    xa, xb = x0 - extend, x1 + extend; xm = (xa + xb) / 2
    ye = ymid + depth*0.55; yc = ymid - depth*0.45
    k = (xb - xa) * 0.30
    pen.moveTo((xa, ye + th/2))
    pen.curveTo((xa + k, yc + th/2), (xm - k*0.6, yc + th/2), (xm, yc + th/2))
    pen.curveTo((xm + k*0.6, yc + th/2), (xb - k, yc + th/2), (xb, ye + th/2))
    pen.lineTo((xb, ye - th/2))
    pen.curveTo((xb - k, yc - th/2), (xm + k*0.6, yc - th/2), (xm, yc - th/2))
    pen.curveTo((xm - k*0.6, yc - th/2), (xa + k, yc - th/2), (xa, ye - th/2))
    pen.closePath(); return p

def union(paths):
    out = pathops.Path()
    for p in paths: out = pathops.op(out, p, pathops.PathOp.UNION)
    out.simplify(); return out

def to_svg_d(p):
    from fontTools.pens.svgPathPen import SVGPathPen
    class GS(dict): pass
    pen = SVGPathPen(None); p.draw(pen); return pen.getCommands()

def wordmark(fname="NewsreaderDisplay-Regular", text="AUREVA", tracking=0.16, meniscus=True,
             depth=150, pair_adj=None):
    """Returns (pathops Path in font units with y-up, width, capheight)."""
    f, gs, cmap = font(fname); upm = f["head"].unitsPerEm
    pair_adj = pair_adj or {"VA": -0.06, "AU": 0.0}
    x = 0; parts = []
    for i, ch in enumerate(text):
        if ch == "A" and meniscus:
            rec, w, (x0, x1, y0, y1, th) = meniscus_A_rec(fname)
            body = path_from_pen(rec, (1, 0, 0, 1, x, 0))
            band = meniscus_band(x0 + x, x1 + x, (y0 + y1) / 2, th * 1.05, depth)
            band = pathops.op(band, outer_A(fname, x), pathops.PathOp.INTERSECTION)
            parts.append(union([body, band]))
        else:
            rec, w = glyph_rec(fname, ch)
            parts.append(path_from_pen(rec, (1, 0, 0, 1, x, 0)))
        nxt = text[i+1] if i + 1 < len(text) else None
        adv = w
        if nxt:
            adv += tracking * upm + pair_adj.get(ch + nxt, 0) * upm
        x += adv
    p = union(parts)
    b = p.bounds
    return p, b

def form_path(w=100, h=150, depth=0.075, r=0.16):
    """The AUREVA Form: a vessel-column filled to a meniscus.
    Flat liquid surface that climbs the walls (vertical tangency at the walls), softly rounded base.
    Units arbitrary, y-up, origin bottom-left."""
    p = pathops.Path(); pen = p.getPen()
    d = h * depth; rr = w * r; k = 0.5523
    pen.moveTo((rr, 0)); pen.lineTo((w - rr, 0))
    pen.curveTo((w - rr + rr*k, 0), (w, rr - rr*k), (w, rr))
    pen.lineTo((w, h))
    pen.curveTo((w, h - d*0.75), (w - w*0.07, h - d), (w - w*0.26, h - d))
    pen.lineTo((w*0.26, h - d))
    pen.curveTo((w*0.07, h - d), (0, h - d*0.75), (0, h))
    pen.lineTo((0, rr))
    pen.curveTo((0, rr - rr*k), (rr - rr*k, 0), (rr, 0))
    pen.closePath(); return p

def flip_svg_path(p, scale, tx, ty):
    """Return SVG d for path p (y-up) scaled & translated into SVG (y-down) coords: X = tx + x*s, Y = ty - y*s."""
    out = pathops.Path(); pen = out.getPen()
    tp = TransformPen(pen, (scale, 0, 0, -scale, tx, ty)); p.draw(tp)
    return to_svg_d(out)
