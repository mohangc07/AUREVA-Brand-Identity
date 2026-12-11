# AUREVA — Project Review (Phases 04–09) and Handover

**Date:** 11 Dec 2026 · **Run mode:** you approved running Phases 02–09 straight through, so I made each decision as creative director. This document records every decision, the reasoning behind it, an honest review, and what still needs real-world verification.

---

## 1. What's in the repository

| Folder | Contents |
|---|---|
| `01-Research/` | Phase 01 research report (approved) |
| `02-Brand-Strategy/` | Strategy document · customer interview guide |
| `03-Logo-System/` | Naming validation and creative direction (md) · concept, evaluation and logo boards (PDF/PNG) · **logo exports: 6 logos × 4 colourways in SVG, PNG (transparent), EPS and PDF**, plus app icons |
| `04-Visual-Identity/` | Identity boards (colour, type, graphics, icons, photography) · colour tokens (JSON/CSS) · icon SVGs · fonts and OFL licences |
| `05-Packaging/` | **Print-ready labels** (front and back × 3, 3 mm bleed, crop marks, SVG + PDF) · **serum carton dieline** · packaging boards |
| `06-Marketing/` | Business card, letterhead, thank-you card, product info card (print PDFs) · Instagram profile, posts and stories · campaign · launch ad · landing page |
| `07-Mockups/` | 7 presentation renders plus a PDF |
| `08-Brand-Guidelines/` | **Brand guidelines PDF (34 pages)** · editable page SVGs |
| `09-Final-Exports/` | The key deliverables, collected in one place |
| `_source/` | The Python scripts that generate every file, so you can edit and regenerate anything |

**Working files vs. renders.** The SVG files are the editable source artwork (logos, labels, stationery, social templates). PNG files are exports. Everything in `07-Mockups/` and every packaging "photo" is a **digital rendering**, not a photograph of a manufactured product, and each one is labelled that way.

---

## 2. Decisions by phase

### Phase 04 — Logo
- **Three concepts:** Graduation (scale ticks + grotesk), Seed (phyllotaxis + lowercase serif), Meniscus (the Form + a meniscus A). Scored on your six criteria: Graduation 23/30, Seed 18/30, **Meniscus 27/30**.
- **Why Meniscus:** it's the only concept where the logo, the physical object and the brand story are the same idea. The other two use cues the whole category already uses ("science" ticks, "nature" dots).
- **The wordmark:** set in Newsreader Display Regular, outlined, tracked +16%, with a tightened V–A pair. Both A's have a **custom concave (meniscus) crossbar**, which is the one drawn detail that makes it ownable. It's built with boolean path operations, so the vector paths are clean single shapes.
- **System:** Primary = wordmark · Secondary = Form badge (Form with a knocked-out A) · Horizontal · Stacked · Monogram (meniscus A) · Brand icon (the Form) · Black / White / Monochrome / Full colour.
- **Rules:** clear space = cap height (x). Minimum sizes: wordmark 25 mm / 100 px, badge 8 mm / 24 px, Form icon 4 mm / 16 px. At 32 px and below, use the plain Form, because the A fills in.

### Phase 05 — Visual identity
- **Palette:** Meniscus Green #2F4B43 · Chalk #F3F1EB · Ink #24282A · Celadon #D6DFD6 · Oxide #A4543A (actives and measure only) · Stone #666B64. All text pairings were checked for WCAG AA. Stone was darkened from #8C918A, which failed (2.85:1), to pass (4.83:1).
- **Type:** Newsreader (display/text) + Instrument Sans, both OFL 1.1.
- **Graphic elements:** the Form as an image frame · the meniscus line · the **formula line** (actives as a % bar on a 0–10% scale) · the "Measured" pattern (vessels at different fill levels).
- **Icons:** 8 icons, 1.5 px line with rounded ends, two of them built on the Form.
- **Photography:** one light source, low from the left · ≥50% negative space · unretouched skin · a "meniscus close-up" signature shot.

### Phase 06 — Packaging
- **Constant:** the **Meniscus top shell**, a cap whose top is saddle-cut so its *front profile is the Form*. It is the single custom part, on stock bottles and jars.
- **Colour coding by step:** 01 Cleanse = Celadon label, 02 Treat = Meniscus label (reversed), 03 Moisturise = Chalk label. Coding by step rather than by skin concern means a fourth product slots in as 04.
- **Front label hierarchy:** brand → step → name → formula line → net content. **Back:** what it does → how to use → what it won't do → why each active → INCI → compliance.
- **Only the serum has a carton** (with a die-cut Form window). The collection box uses a pulp tray, no plastic film and an insert card.

### Phase 07–08 — Applications and mockups
Stationery, social and web all reuse the same few moves: the Form, the formula line, Newsreader headlines and Chalk/Meniscus grounds. The campaign is **"Read the formula."** (8.0% / 5.0% / 0%). The sign-off is **"Exactly enough."**

### Phase 09 — Guidelines
34 pages in the 19 sections you specified, plus a cover, contents, a licensing page and a closing page.

---

## 3. Critical review (as I would give it to a client)

**What's strong**
1. **One idea runs through everything.** The meniscus is the story, the logo detail, the cap, the image frame, the pattern and the campaign. That coherence is what makes an identity feel professional rather than decorated.
2. **Transparency is designed, not claimed.** The formula line turns "we're honest" into something visible on every pack.
3. **The distinctive asset isn't the logo.** That's correct for this category (Phase 01 §6).

**What's weak or unproven, and what to do about it**
1. **The name.** AUREVA has close class-3 conflicts (AUREVIA in the US, Auriva in Australia). This is the biggest risk in the whole project. → Clear it with an attorney. LIMNA is my recommended alternative.
2. **The meniscus crossbar is a hairline.** It's elegant at large sizes but fragile below 25 mm. → Follow the minimum-size rule strictly. A Medium-weight wordmark variant for small print would be a worthwhile refinement.
3. **The Form at small sizes reads as "a rounded rectangle".** Its concave top is subtle (7.5% depth). → I chose subtlety for calm. If shelf tests show it isn't recognised, increase the depth to about 10%.
4. **Green + chalk is calm but not loud.** The recognition depends on the physical cap. → In e-commerce thumbnails, always show the cap.
5. **The renders are illustrative.** They're vector renders with simple shading, not photoreal 3D. → For investor or retail presentations, commission 3D renders (KeyShot or Blender) from the SVG labels, or photograph physical prototypes.
6. **Personas aren't validated yet.** → Run the interviews. I've listed what each answer would change in the strategy doc, §12.

---

## 4. Technical notes and tool limitations

| Requirement | Status |
|---|---|
| SVG editable vectors | ✅ Logos are outlined paths. Labels, stationery and social templates keep live text, so they're editable. |
| PNG transparent | ✅ Verified: every logo PNG has an alpha channel and transparent background pixels |
| EPS | ✅ Generated (cairo, EPSF-3.0). Open in Illustrator to confirm before sending to a printer. |
| PDF | ✅ Vector, fonts embedded |
| **CMYK PDFs** | ⚠️ **Not produced.** My tools export RGB PDFs. CMYK values are provided as *starting values* only. **Fix:** in Illustrator or InDesign, convert using your printer's profile (FOGRA39 or GRACoL), or ask the printer to do it, then sign off a hard proof. Specify Pantone from a physical swatch book. |
| **Figma files** | ✅ **Produced.** An editable Figma file with colour variables, text styles, logo and icon components, packaging and marketing pages: [AUREVA Brand Identity](https://www.figma.com/design/Oqtpe0UFxe9fMeHlnENEur). See `10-Figma/README.md`. A `.fig` backup has to be saved from Figma by the owner (File → Save local copy). |
| Bleed and safe areas | ✅ 3 mm bleed and crop marks on all print items. Keep text ≥3 mm inside the trim. |
| Image resolution | ✅ Print previews at 300–600 dpi. Social at native 1080 px. |

---

## 5. Verification checklist (before anything is made for real)

- [ ] Trademark clearance for the brand name (attorney) · domains · social handles
- [ ] Formulations, percentages and every claim, substantiated by a cosmetic chemist
- [ ] Safety assessment / CPSR (EU/UK), Responsible Person, and FDA/MoCRA requirements (US)
- [ ] INCI lists, warnings, PAO, batch and expiry formats, net-content rules per market
- [ ] Meniscus top shell: tooling cost, MOQ, thread orientation (supplier)
- [ ] Bottle, jar and dropper compatibility with each formula (stability testing)
- [ ] Label substrate in shower conditions · carton board grade · FSC claim
- [ ] Printer's dieline · CMYK conversion · hard proof · Pantone drawdown
- [ ] GTIN barcodes from GS1
