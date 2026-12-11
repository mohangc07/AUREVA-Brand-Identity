# 10 · Figma design file

**Open the file:** [AUREVA Brand Identity on Figma](https://www.figma.com/design/Oqtpe0UFxe9fMeHlnENEur)

The Figma file is the editable, design-team version of this identity. Everything in it was built from the source artwork in this repository: colours are variables, type is set with text styles, and logos are components, so anyone can reuse the system without redrawing it.

> **Viewing access:** the link opens for anyone only after the file owner sets *Share → Anyone with the link → can view*. If the link asks you to request access, use the PDFs and PNGs in this repository instead.

---

## What's in the file

The file has 3 pages, which is the limit on Figma's Starter plan, so each page covers several project phases.

### 01 · Identity System
| Part | Details |
|---|---|
| **Colour variables** | Collection `AUREVA / Colour`, mode `Brand`: `colour/ink` #24282A · `colour/meniscus` #2F4B43 · `colour/celadon` #D6DFD6 · `colour/chalk` #F3F1EB · `colour/oxide` #A4543A · `colour/stone` #666B64 · `colour/white` #FFFFFF. Paint styles `AUREVA/…` are bound to them. |
| **Text styles** | `AUREVA/Display XL` (Newsreader Light 96/100) · `Headline` (Newsreader 48/56) · `Lead` (Newsreader 26/36) · `Quote` (Newsreader Light Italic 32/40) · `Body` (Instrument Sans 18/28) · `Label caps` (Instrument Sans SemiBold 15, +16%, uppercase) · `Data` (Instrument Sans Medium 18/24) · `Caption` (Instrument Sans 13/18) |
| **Logo components** | 6 component sets: Primary Wordmark, Horizontal, Stacked, Secondary Form Badge, Icon-Form, Monogram. Each has a `Colourway` variant: Full colour / Black / Mono meniscus / White. Fills are bound to the colour variables. |
| **Icons** | 8 components: cleanse, treat, moisturise, morning, evening, fragrance-free, glass, refill. Strokes are bound to `colour/ink`. |
| **Boards** | Cover · Foundations: Colour (with WCAG contrast notes) · Foundations: Typography |

### 02 · Packaging
Front and back labels for the Purifying Cleanser (150 ml), Renewal Serum (30 ml) and Daily Moisturizer (50 ml), plus the serum carton dieline. The wordmarks on the labels are live instances of the logo components. All text is editable.

### 03 · Marketing
- **Print:** business card (front and back), A4 letterhead, thank-you card (front and back), product information card.
- **Social:** 3 "Read the formula" campaign posts, 3 Instagram posts (quote, formula, product), 2 stories, an Instagram profile mock-up.
- **Web:** a 1920 × 1080 launch ad and a 1440 px landing page.

---

## How to use it

1. **Install the fonts first.** Newsreader and Instrument Sans are free under the SIL Open Font License 1.1. They're in [`04-Visual-Identity/exports/fonts`](../04-Visual-Identity/exports/fonts) and on Google Fonts.
2. **Duplicate the file** (*File → Duplicate to your drafts*) so you can edit your own copy.
3. **Change a brand colour once** under *Local variables*, and every swatch, logo, icon and label that uses it updates.
4. **Place logos from Assets** (*Assets → Logo/…*) and choose the colourway in the right panel. Don't redraw or stretch them.
5. **Product photos are placeholders.** The flat celadon blocks in the social and web frames mark where a product image goes. Replace them with real photography, or with the renders in [`07-Mockups/exports`](../07-Mockups/exports), which are digital renderings and must be labelled that way.

## Keep a `.fig` backup in this repository

A `.fig` file can only be saved from inside Figma, so the owner needs to add it by hand:

1. In Figma, open the file and choose **File → Save local copy…** to get `AUREVA Brand Identity.fig`.
2. Put it in this folder as `10-Figma/AUREVA_Brand-Identity.fig` and commit it. You can also drag it into this folder using GitHub's web *Add file → Upload files*.

## `import-scripts/`

These are the scripts used to build the Figma file through the Figma Plugin API (`figma.createNodeFromSvg`) from this repository's SVG artwork. They are kept as a record of how the file was made.

| File | What it does |
|---|---|
| `prep.py`, `mini.py`, `mk.py` | Prepare the SVGs: map font names to Figma font styles, convert millimetre sizes to pixels (1 px = 0.1 mm), shorten numbers, swap raster images for placeholder blocks, and replace outlined wordmarks with logo instances |
| `gen.py` + `body.js` | Write a plugin script that imports each SVG, binds its colours to the variables, applies Figma fonts and places logo instances |
| `01_logos.json`, `02_icons.json` | The logo and icon SVGs that became components |
| `03_…` to `06_…` | The generated import scripts for the packaging and marketing pages |

The scripts refer to node and variable IDs in the original file, so they're a reference, not a one-click rebuild for a new file.
