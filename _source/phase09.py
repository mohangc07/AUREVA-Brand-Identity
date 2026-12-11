from common import *
import logo as LG, re, cairosvg
D = f"{OUT}/08-Brand-Guidelines"; os.makedirs(f"{D}/exports", exist_ok=True); os.makedirs(f"{D}/working", exist_ok=True)
tmp = os.path.expanduser("~/brand/tmp"); seq = []
def new(fn): seq.append(("new", fn))
def old(name): seq.append(("old", name))
def section_page(n, kicker, ttl, body, side=None, dark=False):
    def f(num):
        p = Page(W, H, C["meniscus"] if dark else C["chalk"]); chrome(p, "Brand guidelines", num, dark=dark)
        y = title(p, f"{n:02d}  {kicker}", ttl, y=200, size=60, dark=dark)
        p.para(96, y+40, body, 820, "AV Text", 24, 1.5, fill=C["chalk"] if dark else C["ink"])
        if side: side(p)
        return p
    return f
def cover(num):
    p = Page(W, H, C["meniscus"])
    L = LG.stacked_logo(120); p.logo(L, (W-L.w)/2, 300, WHITE)
    p.text(W/2, 820, "Brand guidelines · v1.0 · December 2026", "AV Sans", 20, C["celadon"], anchor="middle", ls=3)
    p.text(W/2, 870, "Working name — see naming note, p. 3", "AV Sans", 15, C["celadon"], anchor="middle", opacity=0.8)
    return p
new(cover)
def contents(num):
    p = Page(W, H, C["chalk"]); chrome(p, "Brand guidelines", num); title(p, "Contents", "What's inside.", y=200, size=60)
    items = ["Brand introduction","Brand story","Mission & vision","Target audience","Brand positioning","Logo system","Clear space & minimum size","Logo versions","Incorrect logo usage","Colour","Typography","Graphic elements","Iconography & spacing","Photography","Packaging","Stationery","Social media","Brand voice","Final applications"]
    for i, t in enumerate(items):
        x = 96 + (i // 10)*700; y = 380 + (i % 10)*56
        p.text(x, y, f"{i+1:02d}", "AV Sans Medium", 16, C["oxide"]); p.text(x+60, y, t, "AV Display", 28)
    return p
new(contents)
new(section_page(1, "Brand introduction", "Intelligent skincare.\nQuietly exceptional.",
 "AUREVA is accessible premium skincare for people who understand what they put on their skin, and want using it to feel considered. Three pillars hold the brand together: Intelligence (ingredient transparency, clear communication), Restraint (minimal, no exaggerated claims) and Experience (packaging, materials and everyday ritual).\nNaming note: AUREVA is a working name. Desk research found close class-3 marks (AUREVIA, US; Auriva, AU). Clear the name with a trademark attorney before any public use. The system is built so the wordmark can be reset.",
 side=lambda p: [p.text(1200, 420+i*120, t, "AV Display Light", 64, C["meniscus"]) for i, t in enumerate(["Intelligence","Restraint","Experience"])]))
new(section_page(2, "Brand story", "The meniscus.",
 "In a laboratory, you don't read a liquid at a glance. You lower your eyes to the level of the glass and find the meniscus: the quiet curve where the liquid meets its vessel. It's where measurement becomes exact.\nAUREVA is built around that moment of attention. We choose a few ingredients, measure them carefully, and tell you exactly what they are. Then we put them in a vessel shaped by that same curve, the AUREVA Form.",
 side=lambda p: (p.raw(f'<path d="{form_d(420, 571, 1240, 300)}" fill="{C["meniscus"]}"/>'))))
new(section_page(3, "Mission & vision", "Clarity is the luxury.",
 "Purpose — To make skincare you can understand, and want to use.\nMission — We formulate with a small number of well-chosen ingredients, explain every one of them in plain language, and make the daily act of using them quietly beautiful.\nVision — A category where people choose skincare because they understand it, not because they've been impressed by it.\nValues — Show the working · Exactly enough · Made to be kept · Honest limits.", dark=True))
new(section_page(4, "Target audience", "The Informed Editor.",
 "Core: 27–34, ingredient-literate, design-literate, value-conscious. Has 'graduated' from clinical brands but won't be fooled by pretty packaging. Splurges on serums, saves on cleansers, buys online after reading the INCI list.\nInsight: “I know too much about skincare to be fooled by pretty packaging — and I care too much about design to settle for a lab bottle.”\nSecondary: the Considered Minimalist (32–40, upgrade) and the Discerning Starter (20–26, trial via minis).\nStatus: hypothesis from secondary research — validate with customer interviews."))
def pos_side(p):
    x0, y0, s = 1100, 300, 620
    p.line(x0, y0+s/2, x0+s, y0+s/2, C["stone"], 1.5); p.line(x0+s/2, y0, x0+s/2, y0+s, C["stone"], 1.5)
    p.text(x0+s/2, y0-14, "Expressive", "AV Sans", 14, C["stone"], anchor="middle"); p.text(x0+s/2, y0+s+28, "Rational / clinical", "AV Sans", 14, C["stone"], anchor="middle")
    p.text(x0-10, y0+s/2+5, "Accessible", "AV Sans", 14, C["stone"], anchor="end"); p.text(x0+s+10, y0+s/2+5, "Luxury", "AV Sans", 14, C["stone"])
    for n, (a, b) in {"Rhode":(0.28,0.2),"Aesop":(0.85,0.18),"Typology":(0.3,0.68),"The Ordinary":(0.12,0.85)}.items():
        p.raw(f'<circle cx="{x0+a*s}" cy="{y0+b*s}" r="7" fill="{C["ink"]}"/>'); p.text(x0+a*s+14, y0+b*s+5, n, "AV Sans", 16)
    p.raw(f'<path d="{form_d(30, 41, x0+0.62*s-15, y0+0.40*s-20)}" fill="{C["meniscus"]}"/>'); p.text(x0+0.62*s+22, y0+0.40*s+6, "AUREVA", "AV Sans SemiBold", 16, C["meniscus"])
new(section_page(5, "Brand positioning", "Clear formulas,\nbeautifully kept.",
 "For ingredient-literate adults who want skincare they can understand and genuinely enjoy using, AUREVA is the accessible premium skincare brand that pairs focused, transparent formulas with a quietly beautiful daily ritual — because every product shows exactly what's in it and why, in a vessel designed to be kept and refilled.", side=pos_side))
for n in ["p04_3","p04_5","p04_4","p04_6","p05_1","p05_2"]: old(n)
new(section_page(11, "Typography — licensing", "Free to use, properly.",
 "Newsreader (Production Type) and Instrument Sans are licensed under the SIL Open Font License 1.1: free for commercial use in logos, packaging, print, web and embedded PDFs. Don't sell the fonts on their own; keep the licence file with any copy. Source: github.com/google/fonts (ofl/newsreader, ofl/instrumentsans). Static instances and licence texts are in 04-Visual-Identity/exports/fonts.\nWeb fallback: Georgia (serif), system-ui (sans). Minimum on-pack size: 5 pt for INCI, 6 pt for directions — confirm against the regulations of each market."))
for n in ["p05_3","p05_4","p05_5","p06_1","p06_2","p06_3","p06_4","p06_5","p07_1","p07_2"]: old(n)
new(section_page(17, "Social media", "Calm feed, clear numbers.",
 "Grid rhythm: Formula post → Quote → Product, repeating. Every formula post states one ingredient and its % with the formula line. No countdowns, no 'HURRY', no before/after images. Captions: plain, second person, under 60 words, one emoji maximum (or none). Stories: Ritual and Launch templates; text stays inside the central 1080×1420 safe zone. Avatar: the Form badge. Handle: to be verified before launch."))
for n in ["p07_3","p07_4"]: old(n)
def voice_side(p):
    rows = [("Do","A gentle gel cleanser that removes the day without stripping."),("Don't","Cleanse-sation! Your skin's new BFF."),("Do","5% niacinamide, 1% panthenol."),("Don't","Our most powerful serum ever."),("Do","Not a substitute for daily SPF."),("Don't","Erases fine lines.")]
    for i, (a, b) in enumerate(rows):
        y = 330 + i*100; p.text(1100, y, a.upper(), "AV Sans SemiBold", 14, C["meniscus"] if a == "Do" else C["oxide"], ls=3); p.para(1100, y+32, b, 700, "AV Text Italic", 22)
new(section_page(18, "Brand voice", "Plain. Specific. Calm. Honest.",
 "Plain over clever — wit allowed, puns not. Specific over superlative — numbers and names, not adjectives. Calm over urgent — no countdowns, no fear. Show limits — say what it doesn't do.\nUse: measured, clear, considered, daily, enough, kept, refill, formula.\nAvoid: miracle, flawless, toxin, chemical-free, 'clean' (undefined), clinically proven (unless it is), luxe.\nTagline: Exactly enough.  Campaign: Read the formula.", side=voice_side))
for n in ["m3","m6","m7","m5","m1"]: old(n)
def closing(num):
    p = Page(W, H, C["meniscus"]); L = LG.horizontal_logo(60); p.logo(L, (W-L.w)/2, 440, WHITE)
    p.text(W/2, 640, "Exactly enough.", "AV Display Light Italic", 48, C["celadon"], anchor="middle")
    p.text(W/2, 960, "All packaging and mockups are digital renderings. Formulations, claims and regulatory text are placeholders requiring real-world verification.", "AV Sans", 15, C["celadon"], anchor="middle")
    return p
new(closing)
pdfs = []
for i, (kind, x) in enumerate(seq, 1):
    if kind == "new": svg = x(i).svg()
    else:
        svg = open(f"{tmp}/{x}.svg").read()
        svg = re.sub(r'(font-size="15"[^>]*>)PHASE 0\d · ', r'\1', svg)
        svg = re.sub(r'PHASE 0\d · ', 'BRAND GUIDELINES · ', svg)
        svg = re.sub(r'(<text x="1824\.00" y="1024\.00"[^>]*>)\d+(</text>)', lambda m: f"{m.group(1)}{i:02d}{m.group(2)}", svg)
        svg = re.sub(r'(>)(Phase 0\d · [^<]*)(<)', lambda m: m.group(1) + m.group(2).split(" · ", 1)[1] + m.group(3), svg)
    open(f"{D}/working/page_{i:02d}.svg", "w").write(svg)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=f"{tmp}/gl_{i:02d}.pdf"); pdfs.append(f"{tmp}/gl_{i:02d}.pdf")
    if i in (1, 4, 7): cairosvg.svg2png(bytestring=svg.encode(), write_to=f"/tmp/gl_{i}.png", output_width=960)
merge_pdfs(pdfs, f"{D}/exports/AUREVA_Brand-Guidelines_v1.0.pdf"); print("pages", len(pdfs))
