import sys, os; sys.path.insert(0, os.path.expanduser('~/brand'))
import brandlib as B, cairosvg
fn = sys.argv[1] if len(sys.argv)>1 else "NewsreaderDisplay-Regular"; dep=float(sys.argv[2]) if len(sys.argv)>2 else 130
p,b = B.wordmark(fn, depth=dep)
s=0.1; W=(b[2]-b[0])*s+80; H=(b[3]-b[1])*s+80
d=B.flip_svg_path(p,s,40-b[0]*s,40+b[3]*s)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="{B.C["chalk"]}"/><path d="{d}" fill="{B.C["ink"]}"/></svg>'
cairosvg.svg2png(bytestring=svg.encode(), write_to="/tmp/wm2.png", scale=2)
cairosvg.svg2png(bytestring=svg.encode(), write_to="/tmp/wm2_small.png", scale=0.12)
