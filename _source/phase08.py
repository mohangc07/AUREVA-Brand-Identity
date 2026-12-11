from render import *
from phase06 import PRODUCTS
import logo as LG, base64, json
D = f"{OUT}/07-Mockups"; os.makedirs(f"{D}/exports", exist_ok=True); os.makedirs(f"{D}/presentation", exist_ok=True)
tmp = os.path.expanduser("~/brand/tmp"); prev = json.load(open(f"{tmp}/p07_previews.json")); pages = []
WALL, FLOOR = "#E9E5DC", "#DED8CB"
def img(p, path, x, y, w, h=None, rot=0, shadow=True, crop=None):
    from PIL import Image
    im = Image.open(path)
    if crop: im = im.crop(crop)
    import io; bio = io.BytesIO(); im.save(bio, "PNG"); b = base64.b64encode(bio.getvalue()).decode()
    h = h or w*im.height/im.width
    p.raw(f'<g transform="rotate({rot} {x+w/2} {y+h/2})">')
    if shadow:
        for i in range(10): p.rect(x+4+i*1.6, y+6+i*1.6, w, h, "#2b2a22", opacity=0.018)
    p.raw(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{b}" preserveAspectRatio="none"/></g>')
def trim(path):
    from PIL import Image
    im = Image.open(path); c = round(11*300/25.4); return (c, c, im.width-c, im.height-c)
def caption(p, t): p.text(96, 1040, t + "  ·  Digital rendering — not a photograph of a manufactured item", "AV Sans", 14, C["stone"])
def light(p):  # soft window light from left
    p.raw('<defs><linearGradient id="lt" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.35"/><stop offset="0.6" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
    p.rect(0, 0, W, H, "url(#lt)")
scenes = []
# 1 logo deboss
p = Page(W, H, C["chalk"]); scene(p)
L = LG.stacked_logo(110)
x, y = (W-L.w)/2, (H-L.h)/2 - 30
p.logo(L, x-1.5, y-1.5, {"word": "#FFFFFF", "form": "#FFFFFF"}); p.logo(L, x+1.5, y+1.5, {"word": "#C9C4B8", "form": "#C9C4B8"})
p.logo(L, x, y, {"word": "#E7E3DA", "form": "#E7E3DA"})
light(p); caption(p, "Primary logo — blind deboss on uncoated chalk stock"); scenes.append(("Logo_Deboss", p))
# 2 serum hero on Form plinth
p = Page(W, H, WALL); scene(p); p.rect(0, 860, W, 220, FLOOR)
pw, ph = 520, 330; px = (W-pw)/2
side_shadow(p, px, 860-ph, pw, ph, 420, op=0.015)
p.raw(f'<path d="{form_d(pw, ph*1.0, px, 860-ph)}" fill="{C["celadon"]}"/>')
p.raw(f'<path d="{form_d(pw, ph*1.0, px, 860-ph)}" fill="url(#cyl)"/>')
product(p, PRODUCTS[1], (W-34*4.8)/2, 860-ph+ph*0.075, 4.8)
light(p); caption(p, "Renewal Serum on a Form plinth"); scenes.append(("Packaging_Hero", p))
# 3 collection
p = Page(W, H, WALL); scene(p); p.rect(0, 840, W, 240, FLOOR)
x = 560
for pr in PRODUCTS: w, h = product(p, pr, x, 840, 4.6); x += w + 120
light(p); caption(p, "The skincare collection"); scenes.append(("Collection", p))
# 4 stationery flat lay
p = Page(W, H, "#D9D3C6"); scene(p)
img(p, prev["letter"], 220, 80, 600, rot=-4, crop=trim(prev["letter"]))
img(p, prev["thanks"], 980, 120, 360, rot=6, crop=trim(prev["thanks"]))
img(p, prev["bc_front"], 1340, 560, 400, rot=-9, crop=trim(prev["bc_front"])); img(p, prev["bc_back"], 1010, 660, 400, rot=3, crop=trim(prev["bc_back"]))
img(p, prev["info"], 600, 560, 340, rot=10, crop=trim(prev["info"]))
light(p); caption(p, "Business stationery flat lay"); scenes.append(("Stationery", p))
# 5 social on phone
p = Page(W, H, C["celadon"]); scene(p)
for i, (k, x) in enumerate([("profile", 560), ("Story_Launch", 1060)]):
    p.rect(x-14, 80, 404, 860, C["ink"], rx=56)
    from PIL import Image
    img(p, prev[k], x, 100, 376, 820, shadow=False)
    p.rect(x+140, 92, 96, 20, C["ink"], rx=10)
light(p); caption(p, "Instagram profile and launch story on device"); scenes.append(("Social", p))
# 6 product advertising — bus shelter
p = Page(W, H, "#CFC9BC"); scene(p); p.rect(0, 900, W, 180, "#BDB6A8")
p.rect(360, 120, 1200, 760, "#3A3F3C"); p.rect(380, 140, 1160, 720, "#FFFFFF")
img(p, prev["launch"], 390, 150, 1140, 640, shadow=False)
p.rect(380, 800, 1160, 60, C["ink"]); p.rect(340, 880, 1240, 20, "#3A3F3C")
light(p); caption(p, "Product launch advertisement — 6-sheet / shelter format"); scenes.append(("Advertising", p))
# 7 campaign wall
p = Page(W, H, "#E3DED3"); scene(p); p.rect(0, 930, W, 150, FLOOR)
for i, k in enumerate(["camp1", "camp2", "camp3"]):
    img(p, prev[k], 260+i*480, 170, 420)
light(p); caption(p, "'Read the formula' campaign — poster series"); scenes.append(("Campaign", p))
for i, (n, p) in enumerate(scenes, 1):
    base = f"{D}/exports/AUREVA_Mockup_{i:02d}_{n}"
    open(f"{tmp}/m{i}.svg", "w").write(p.svg()); cairosvg.svg2png(bytestring=p.svg().encode(), write_to=base + ".png")
    cairosvg.svg2pdf(bytestring=p.svg().encode(), write_to=f"{tmp}/m{i}.pdf"); pages.append(f"{tmp}/m{i}.pdf")
merge_pdfs(pages, f"{D}/presentation/AUREVA_Phase08_Mockups.pdf"); print("ok")
