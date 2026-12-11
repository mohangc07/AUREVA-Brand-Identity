from render import *
from phase06 import PRODUCTS, crop_marks, PT, label_page, mm_svg, BLEED, SLUG
import logo as LG, base64
D = f"{OUT}/06-Marketing"; [os.makedirs(f"{D}/{s}", exist_ok=True) for s in ("exports/print","exports/social","exports/web","presentation")]
tmp = os.path.expanduser("~/brand/tmp")
def save_print(p, w, h, name):
    crop_marks(p, SLUG+BLEED, SLUG+BLEED, w, h, BLEED+1)
    svg = mm_svg(p, w, h); base = f"{D}/exports/print/{name}"
    open(base+".svg","w").write(svg); cairosvg.svg2pdf(bytestring=svg.encode(), write_to=base+".pdf")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=base+"_preview.png", dpi=300); return base+"_preview.png"
def save_px(p, name, sub="social"):
    base = f"{D}/exports/{sub}/{name}"; open(base+".svg","w").write(p.svg()); cairosvg.svg2png(bytestring=p.svg().encode(), write_to=base+".png"); return base+".png"
previews = {}
# ---- Business card 85x55
w,h = 85,55
p,x0,y0 = label_page(w,h,C["meniscus"])
L = LG.badge_logo(100); s = 16/L.h; p.logo(L, x0+(w-L.w*s)/2, y0+14, {"word":C["chalk"],"form":C["chalk"]}, s)
p.text(x0+w/2, y0+42, "Exactly enough.", "AV Display Light Italic", 8*PT, C["celadon"], anchor="middle")
previews["bc_front"] = save_print(p,w,h,"AUREVA_BusinessCard_Front_85x55mm")
p,x0,y0 = label_page(w,h,C["chalk"])
L = LG.wordmark_logo(100); s = 26/L.w; p.logo(L, x0+6, y0+7, FULL, s)
p.text(x0+6, y0+30, "Name Surname", "AV Display", 10*PT, C["ink"]); p.text(x0+6, y0+34.5, "Role title", "AV Text Italic", 7*PT, C["stone"])
for i,t in enumerate(["name@aureva.example","+00 000 000 000","aureva.example"]): p.text(x0+6, y0+42+i*3.6, t, "AV Sans", 6.5*PT, C["ink"])
p.raw(f'<path d="{form_d(10, 13.6, x0+w-16, y0+h-19.6)}" fill="{C["meniscus"]}"/>')
previews["bc_back"] = save_print(p,w,h,"AUREVA_BusinessCard_Back_85x55mm")
# ---- Letterhead A4
w,h = 210,297
p,x0,y0 = label_page(w,h,"#FFFFFF")
L = LG.horizontal_logo(100); s = 46/L.w; p.logo(L, x0+20, y0+18, FULL, s)
p.text(x0+w-20, y0+22, "aureva.example", "AV Sans", 7.5*PT, C["stone"], anchor="end")
p.text(x0+20, y0+60, "11 December 2026", "AV Sans", 9*PT, C["stone"])
p.text(x0+20, y0+72, "Dear [Name],", "AV Text", 10.5*PT, C["ink"])
p.para(x0+20, y0+82, "Body copy is set in Newsreader Text 10.5/15 pt, ragged right, on a 25 mm left margin aligned with the logo. Keep letters short: one idea per paragraph, no more than one page.\nThis letterhead is supplied as an editable SVG and a print-ready PDF with 3 mm bleed.", 150, "AV Text", 10.5*PT, 1.45)
p.raw(f'<path d="M{x0+20},{y0+h-26} C{x0+20},{y0+h-24} {x0+22},{y0+h-23} {x0+26},{y0+h-23} L{x0+w-26},{y0+h-23} C{x0+w-22},{y0+h-23} {x0+w-20},{y0+h-24} {x0+w-20},{y0+h-26}" fill="none" stroke="{C["meniscus"]}" stroke-width="0.3"/>')
p.text(x0+20, y0+h-14, "AUREVA [Company legal name] · [Registered address] · [Company no.] — placeholders", "AV Sans", 6.5*PT, C["stone"])
previews["letter"] = save_print(p,w,h,"AUREVA_Letterhead_A4")
# ---- Thank-you card A6 105x148
w,h = 105,148
p,x0,y0 = label_page(w,h,C["celadon"])
p.raw(f'<path d="{form_d(40, 54.4, x0+(w-40)/2, y0+32)}" fill="{C["meniscus"]}"/>')
p.text(x0+w/2, y0+108, "Thank you.", "AV Display Light", 22*PT, C["ink"], anchor="middle")
p.text(x0+w/2, y0+118, "For reading the formula.", "AV Text Italic", 9*PT, C["meniscus"], anchor="middle")
L = LG.wordmark_logo(100); s = 22/L.w; p.logo(L, x0+(w-22)/2, y0+h-14, FULL, s)
previews["thanks"] = save_print(p,w,h,"AUREVA_ThankYouCard_A6_Front")
p,x0,y0 = label_page(w,h,C["chalk"])
p.text(x0+12, y0+22, "A note on your ritual", "AV Display", 12*PT)
p.para(x0+12, y0+36, "01 Cleanse, morning and evening.\n02 Treat, evenings only.\n03 Moisturise, then SPF by day.\nRefills: aureva.example/refill [placeholder]", 80, "AV Text", 9*PT, 1.5)
for i in range(6): p.line(x0+12, y0+92+i*8, x0+w-12, y0+92+i*8, C["stone"], 0.15)
p.text(x0+12, y0+h-10, "Handwritten note area — use a fine black pen.", "AV Sans", 6*PT, C["stone"])
previews["thanks_b"] = save_print(p,w,h,"AUREVA_ThankYouCard_A6_Back")
# ---- Product information card A6 (serum)
p,x0,y0 = label_page(w,h,C["chalk"])
p.rect(x0-BLEED, y0-BLEED, w+2*BLEED, 52+BLEED, C["meniscus"])
p.text(x0+10, y0+16, "02 · TREAT", "AV Sans SemiBold", 6.5*PT, C["celadon"], ls=0.5)
p.text(x0+10, y0+30, "Renewal Serum", "AV Display", 20*PT, C["chalk"]); p.text(x0+10, y0+40, "Texture & tone serum · 30 ml", "AV Text Italic", 9*PT, C["celadon"])
yy = y0+64
p.text(x0+10, yy, "WHAT'S INSIDE", "AV Sans SemiBold", 6.5*PT, C["oxide"], ls=0.5); yy += 8
for n,v,why in [("Niacinamide",5.0,"supports an even-looking tone and texture"),("N-acetyl glucosamine",2.0,"pairs with niacinamide for tone")]:
    p.text(x0+10, yy, n, "AV Sans Medium", 8*PT); p.text(x0+w-10, yy, f"{v:.1f}%", "AV Sans Medium", 8*PT, anchor="end")
    p.rect(x0+10, yy+1.5, (w-20)*v/10, 0.8, C["oxide"]); p.rect(x0+10+(w-20)*v/10, yy+1.8, (w-20)*(1-v/10), 0.2, C["ink"], opacity=0.3)
    p.text(x0+10, yy+6.5, why + " [placeholder]", "AV Text", 7.5*PT, C["stone"]); yy += 15
p.text(x0+10, yy+4, "HOW TO USE", "AV Sans SemiBold", 6.5*PT, C["oxide"], ls=0.5)
p.para(x0+10, yy+12, "Evening, 3–4 drops on clean, dry skin, before moisturiser. Not an exfoliant. Not a substitute for daily SPF.", w-20, "AV Text", 8.5*PT, 1.4)
p.text(x0+10, y0+h-10, "Placeholder formulation — claims and percentages require substantiation.", "AV Sans", 5.5*PT, C["stone"])
previews["info"] = save_print(p,w,h,"AUREVA_ProductInfoCard_A6_Serum")

# ---- Social: posts 1080x1350
def post_formula():
    p = Page(1080,1350,C["chalk"]); p.text(80,130,"READ THE FORMULA","AV Sans SemiBold",22,C["oxide"],ls=5)
    p.text(80,300,"Niacinamide","AV Display Light",110); p.text(80,450,"5.0%","AV Display Light",170,C["meniscus"])
    p.rect(80,520,920*0.5,10,C["oxide"]); p.rect(80+460,524,460,2,C["ink"],opacity=0.3)
    for i in range(11): p.line(80+92*i,540,80+92*i,555 if i%5==0 else 548,C["ink"],2)
    p.para(80,650,"Why it's here: helps the look of uneven texture and tone. Why 5%: an effective, well-tolerated level in published cosmetic use. [placeholder — substantiate before posting]",880,"AV Text",34,1.4)
    L=LG.horizontal_logo(34); p.logo(L,80,1220,FULL); p.text(1000,1250,"02 · Renewal Serum","AV Sans",24,C["stone"],anchor="end"); return p
def post_quote():
    p = Page(1080,1350,C["meniscus"]); p.raw(f'<path d="{form_d(560, 762, 260, 300)}" fill="{C["celadon"]}" opacity="0.14"/>')
    p.text(540,560,"Exactly","AV Display Light",150,C["chalk"],anchor="middle"); p.text(540,720,"enough.","AV Display Light Italic",150,C["celadon"],anchor="middle")
    p.para(220,860,"Three products. Every active on the front. Nothing you don't need.",680,"AV Text",34,1.4,fill=C["chalk"])
    L=LG.horizontal_logo(34); p.logo(L,540-L.w/2,1220,WHITE); return p
def post_product():
    p = Page(1080,1350); scene(p); p.rect(0,0,1080,1350,"#E9E5DC"); p.rect(0,1030,1080,320,"#E1DCD1")
    product(p, PRODUCTS[1], 430, 1030, 6.2)
    p.text(80,140,"02 · TREAT","AV Sans SemiBold",22,C["oxide"],ls=5); p.text(80,240,"Renewal Serum","AV Display Light",80)
    p.text(80,1200,"Digital rendering — not a product photograph","AV Sans",20,C["stone"]); return p
for n,f in [("Post_Formula",post_formula),("Post_Quote",post_quote),("Post_Product",post_product)]: previews[n]=save_px(f(),f"AUREVA_IG_{n}_1080x1350")
# stories 1080x1920
def story_ritual():
    p = Page(1080,1920,C["celadon"]); p.text(80,200,"THE MEASURED RITUAL","AV Sans SemiBold",26,C["meniscus"],ls=6)
    for i,(st,nm,t) in enumerate([("01","Cleanse","AM · PM"),("02","Treat","PM"),("03","Moisturise","AM · PM")]):
        y=420+i*380; p.raw(f'<path d="{form_d(150,204,80,y)}" fill="{C["meniscus"]}"/>'); p.text(155,y+150,st,"AV Display Light",60,C["chalk"],anchor="middle")
        p.text(290,y+110,nm,"AV Display Light",84); p.text(290,y+170,t,"AV Sans",32,C["stone"])
    p.text(80,1800,"Swipe up — the full formula","AV Sans",30,C["ink"]); return p
def story_launch():
    p = Page(1080,1920); scene(p); p.rect(0,0,1080,1920,C["meniscus"])
    p.text(540,360,"Read the","AV Display Light",120,C["chalk"],anchor="middle"); p.text(540,500,"formula.","AV Display Light Italic",120,C["celadon"],anchor="middle")
    p.rect(0,1380,1080,540,"#24392F"); x=200
    for pr in PRODUCTS: w,h=product(p,pr,x,1380,4.0,shadow=False); x+=w+70
    p.text(540,1600,"LAUNCHING [DATE]","AV Sans SemiBold",34,C["chalk"],anchor="middle",ls=6)
    L=LG.horizontal_logo(40); p.logo(L,540-L.w/2,1760,WHITE); return p
for n,f in [("Story_Ritual",story_ritual),("Story_Launch",story_launch)]: previews[n]=save_px(f(),f"AUREVA_IG_{n}_1080x1920")
# profile mock
def profile():
    p = Page(1080,1920,"#FFFFFF"); L=LG.badge_logo(170); 
    p.raw(f'<circle cx="190" cy="300" r="120" fill="{C["chalk"]}"/>'); p.logo(L,190-L.w/2,300-L.h/2,FULL)
    p.text(360,270,"aureva","AV Sans SemiBold",40); p.text(360,330,"Skincare · [handle to be verified]","AV Sans",30,C["stone"])
    p.para(80,500,"Intelligent skincare. Quietly exceptional.\nEvery active, with its %, on the front. 01 Cleanse · 02 Treat · 03 Moisturise.\n↓ Read the formula",920,"AV Sans",32,1.35)
    hl=["Formula","Ritual","Refill","FAQ"]
    for i,t in enumerate(hl):
        cx=150+i*240; p.raw(f'<circle cx="{cx}" cy="820" r="80" fill="{[C["meniscus"],C["celadon"],C["chalk"],C["ink"]][i]}"/>')
        p.raw(f'<path d="{form_d(44,60,cx-22,790)}" fill="{C["chalk"] if i in (0,3) else C["meniscus"]}"/>'); p.text(cx,950,t,"AV Sans",28,anchor="middle")
    tiles=[post_formula,post_quote,post_product,post_quote,post_product,post_formula]
    for i,f in enumerate(tiles):
        sub=f(); x=(i%3)*361; y=1040+(i//3)*451
        b=base64.b64encode(cairosvg.svg2png(bytestring=sub.svg().encode(),output_width=358)).decode()
        p.raw(f'<image x="{x}" y="{y}" width="358" height="448" xlink:href="data:image/png;base64,{b}"/>')
    return p
previews["profile"]=save_px(profile(),"AUREVA_IG_Profile_Mockup_1080x1920")
# ---- Campaign / launch ad: landscape 1920x1080 + poster
def launch_ad():
    p = Page(1920,1080); scene(p); p.rect(0,0,1920,1080,"#E9E5DC"); p.rect(0,860,1920,220,"#E1DCD1")
    x=1000
    for pr in PRODUCTS: w,h=product(p,pr,x,860,4.6); x+=w+90
    p.text(120,330,"Read the","AV Display Light",130); p.text(120,470,"formula.","AV Display Light Italic",130,C["meniscus"])
    p.para(120,580,"Three products. Every active, with its percentage, on the front. Nothing you don't need.",620,"AV Text",30,1.4)
    p.text(120,760,"LAUNCHING [DATE] · AUREVA.EXAMPLE","AV Sans SemiBold",20,C["oxide"],ls=4)
    L=LG.horizontal_logo(30); p.logo(L,120,960,FULL); p.text(1800,1000,"Exactly enough.","AV Display Light Italic",30,C["ink"],anchor="end")
    p.text(1800,1050,"Digital rendering — not a product photograph","AV Sans",14,C["stone"],anchor="end"); return p
previews["launch"]=save_px(launch_ad(),"AUREVA_Launch-Ad_1920x1080","web")
def campaign(i,word,sub,bg,fg,acc):
    p = Page(1080,1350,bg); p.text(80,130,"READ THE FORMULA  ·  0"+str(i),"AV Sans SemiBold",22,acc,ls=5)
    p.text(80,520,word,"AV Display Light",150,fg); p.para(80,640,sub,880,"AV Text",36,1.4,fill=fg)
    p.raw(f'<path d="{form_d(180,245,820,1000)}" fill="{acc}" opacity="0.9"/>')
    L=LG.horizontal_logo(30); p.logo(L,80,1240,{"word":fg,"form":fg}); return p
camp=[(1,"8.0%","The amount of cleanser that does the cleaning. The rest is water, care and nothing loud. [placeholder]",C["celadon"],C["ink"],C["meniscus"]),
      (2,"5.0%","Niacinamide, stated plainly. If we can't explain an ingredient, it isn't there.",C["meniscus"],C["chalk"],C["celadon"]),
      (3,"0%","Things we added to look premium. Exactly enough.",C["chalk"],C["ink"],C["oxide"])]
for c in camp: previews[f"camp{c[0]}"]=save_px(campaign(*c),f"AUREVA_Campaign_ReadTheFormula_0{c[0]}_1080x1350")
# ---- Website landing page 1440 x 3200
def landing():
    Wl=1440; p = Page(Wl,3300,C["chalk"]); scene(p)
    L=LG.horizontal_logo(22); p.logo(L,64,40,FULL)
    for i,t in enumerate(["Shop","The formula","Ritual","Refill","About"]): p.text(620+i*130,64,t,"AV Sans",17)
    p.rect(1260,38,120,40,C["meniscus"],rx=20); p.text(1320,64,"Bag (0)","AV Sans Medium",16,C["chalk"],anchor="middle")
    p.rect(0,110,Wl,780,"#E9E5DC"); p.rect(0,740,Wl,150,"#E1DCD1")
    x=800
    for pr in PRODUCTS: w,h=product(p,pr,x,740,3.2); x+=w+60
    p.text(64,320,"Intelligent skincare.","AV Display Light",72); p.text(64,410,"Quietly exceptional.","AV Display Light Italic",72,C["meniscus"])
    p.para(64,480,"Three products, every active on the front. Exactly enough.",560,"AV Text",24)
    p.rect(64,560,220,56,C["meniscus"],rx=28); p.text(174,595,"Shop the ritual","AV Sans Medium",18,C["chalk"],anchor="middle")
    p.text(320,595,"Read the formula →","AV Sans Medium",18,C["meniscus"])
    # formula section
    p.text(64,1010,"READ THE FORMULA","AV Sans SemiBold",15,C["oxide"],ls=4); p.text(64,1080,"Every percentage, out loud.","AV Display Light",52)
    for i,pr in enumerate(PRODUCTS):
        x=64+i*450; p.rect(x,1140,420,420,C["white"]); p.text(x+30,1190,f"{pr['step']} · {pr['verb'].upper()}","AV Sans SemiBold",13,C["stone"],ls=3)
        p.text(x+30,1240,pr["name"],"AV Display",30)
        for j,(n,v) in enumerate(pr["actives"]):
            yy=1320+j*60; p.text(x+30,yy,n,"AV Sans",16); p.text(x+390,yy,f"{v:.1f}%","AV Sans Medium",16,anchor="end"); p.rect(x+30,yy+10,360*v/10,5,C["oxide"]); p.rect(x+30+360*v/10,yy+12,360*(1-v/10),1,C["ink"],opacity=0.3)
        p.text(x+30,1530,"Full INCI →","AV Sans Medium",15,C["meniscus"])
    # story band
    p.rect(0,1660,Wl,640,C["meniscus"]); p.raw(f'<path d="{form_d(300,408,1020,1780)}" fill="{C["celadon"]}" opacity="0.18"/>')
    p.text(64,1780,"THE MENISCUS","AV Sans SemiBold",15,C["celadon"],ls=4)
    p.para(64,1860,"In a laboratory you read a liquid at its meniscus — the quiet curve where it meets the glass. It's where measurement becomes exact. We built AUREVA around that moment of attention.",820,"AV Display Light",40,1.3,fill=C["chalk"])
    # ritual
    p.text(64,2440,"The measured ritual","AV Display Light",52)
    for i,(st,nm,t) in enumerate([("01","Cleanse","AM · PM"),("02","Treat","PM"),("03","Moisturise","AM · PM")]):
        x=64+i*450; p.raw(f'<path d="{form_d(90,122,x,2520)}" fill="{C["meniscus"]}"/>'); p.text(x+45,2610,st,"AV Display Light",36,C["chalk"],anchor="middle")
        p.text(x+120,2570,nm,"AV Display",32); p.text(x+120,2610,t,"AV Sans",16,C["stone"])
    p.rect(0,2800,Wl,500,C["ink"]); L=LG.horizontal_logo(30); p.logo(L,64,2880,WHITE)
    p.text(64,3000,"Exactly enough.","AV Display Light Italic",40,C["celadon"])
    for i,t in enumerate(["Shop","Ingredients","Refill programme","Contact","[Legal & regulatory links — verify]"]): p.text(820,2900+i*40,t,"AV Sans",17,C["chalk"])
    return p
previews["landing"]=save_px(landing(),"AUREVA_Website_Landing_1440","web")
# ---- Phase 07 presentation
pages=[]
def board(n, ttl, kick, imgs, note=None, bg=C["chalk"]):
    p=Page(W,H,bg); chrome(p,"Phase 07 · Brand applications",n); title(p,kick,ttl,y=170,size=48)
    x=96; maxh=640; total=sum(iw/ih for iw,ih,_ in imgs); gap=30
    s_=min(maxh,(W-192-gap*(len(imgs)-1))/total)
    for iw,ih,path in imgs:
        ww=s_*iw/ih; b=base64.b64encode(open(path,"rb").read()).decode()
        p.raw(f'<image x="{x:.0f}" y="320" width="{ww:.0f}" height="{s_:.0f}" xlink:href="data:image/png;base64,{b}"/>'); x+=ww+gap
    if note: p.text(96,1010,note,"AV Sans",14,C["stone"])
    save(p,f"{tmp}/p07_{n}",png=False); pages.append(f"{tmp}/p07_{n}.pdf")
from PIL import Image
def sz(k): im=Image.open(previews[k]); return (im.width, im.height, previews[k])
board(1,"Stationery.","Business card · letterhead",[sz("bc_front"),sz("bc_back"),sz("letter")],"Print PDFs include 3 mm bleed and crop marks. Contact details are placeholders.")
board(2,"Cards in the box.","Thank-you card · product information card",[sz("thanks"),sz("thanks_b"),sz("info")])
board(3,"Instagram.","Profile · post templates",[sz("profile"),sz("Post_Formula"),sz("Post_Quote"),sz("Post_Product")],"Handle availability not verified.")
board(4,"Stories & campaign.","Story templates · 'Read the formula' campaign",[sz("Story_Ritual"),sz("Story_Launch"),sz("camp1"),sz("camp2"),sz("camp3")])
board(5,"Launch advertisement.","Product launch",[sz("launch")],"Digital rendering of packaging — not a photograph of manufactured product.")
board(6,"Website direction.","Landing page · 1440 desktop",[sz("landing")],"Visual direction only — not a coded site.")
merge_pdfs(pages, f"{D}/presentation/AUREVA_Phase07_Brand-Applications.pdf")
import json; json.dump(previews, open(f"{tmp}/p07_previews.json","w"))
print("ok", len(previews))
