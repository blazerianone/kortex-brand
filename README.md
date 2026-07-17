# Kortex — Brand Assets

The official Kortex logo, colours, and typography. Everything here is production-ready: drop it into a website, a deck, or send it straight to a printer.

**The mark is the "K-Badge"** — a solid clay squircle with the **K** knocked out of it. Chosen by the team from 18 candidates ([see the full gallery](https://kortex-logos-v2.vercel.app/), concept **09**).

<img src="logo/png/kortex-lockup-horizontal-1024.png" alt="Kortex logo" width="420">

---

## 1. Which file do I use?

| I need… | Use this |
|---|---|
| The logo on a **light/cream** background | `logo/svg/kortex-lockup-horizontal.svg` |
| The logo on a **dark/ink** background | `logo/svg/kortex-lockup-horizontal-dark.svg` |
| Just the **icon** (app icon, avatar, social profile) | `logo/svg/kortex-mark-clay.svg` |
| The icon on **dark** | `logo/svg/kortex-mark-tan.svg` (or `-cream` for single-colour) |
| **One colour only** (engraving, stamp, single-colour print) | `logo/svg/kortex-lockup-horizontal-mono-ink.svg` |
| A **vertical / square** space | `logo/svg/kortex-lockup-stacked.svg` |
| **Favicon** | `logo/favicon/favicon.ico` + `logo/favicon/apple-touch-icon.png` |
| **PNG** for slides/docs (transparent) | `logo/png/` — up to 2048px |

> **Always prefer the SVG.** It is infinitely sharp and tiny. Only use PNG where SVG is not supported (some slide tools, some print portals).

**About the files:** every logo is a *flattened compound path* — no masks, no strokes, no font dependency. It opens correctly in Illustrator, Figma, Inkscape, and any print RIP without surprises. The K is a real hole, so the background shows through it.

---

## 2. Using this repo with Claude or any AI tool

This repo is written to be read by an AI. Paste a prompt like this:

```
Use the Kortex brand assets in this repo: https://github.com/blazerianone/kortex-brand

Read brand.json and CLAUDE.md first, then follow them exactly.

Task: design a business card for <name>, <title>, <email>, <phone>.
```

`CLAUDE.md` holds the hard rules. `brand.json` holds every colour, font, and constraint in machine-readable form. `print/business-card.html` is a working, print-ready reference implementation — an AI can copy its structure for other printables.

---

## 3. Colours

The palette is warm and earthy. **Clay is the only accent** — everything else is a neutral ground. If a design feels busy, you are probably using too much clay.

| Name | Hex | CMYK | Use for |
|---|---|---|---|
| **Clay** | `#C15F3C` | 0/51/69/24 | The mark on light. The one accent. |
| Clay Deep | `#A8492A` | 0/57/75/34 | Hover/pressed, higher-contrast clay |
| **Tan** | `#DB8A5F` | 0/37/57/14 | The mark **on dark** (clay goes muddy on dark) |
| **Cream** | `#F4F1E8` | 0/1/5/4 | The default background — *not* white |
| Paper | `#FAF9F4` | — | Cards/surfaces sitting on cream |
| **Ink** | `#1C1916` | 0/11/21/89 | All text, and the dark ground |
| Warm Grey | `#6E6D66` | — | Secondary text, captions |
| Line | `#E4E0D3` | — | Hairlines, borders |

Ink is a **warm near-black — never use pure `#000000`.** Cream is the Kortex ground — **never use pure `#FFFFFF`** for large areas.

---

## 4. Typography

| Role | Font | Notes |
|---|---|---|
| **Wordmark & headlines** | **Fraunces**, weight 600, `opsz 144` | The Kortex voice. Supplied in `fonts/`. |
| Body, UI, contact details | **Geist** | Supplied in `fonts/`. |
| Small technical labels | Geist Mono | Optional, sparingly. |

Both are **SIL Open Font License** — free to use and embed, including commercially.

The wordmark in the supplied SVGs is **already outlined to vectors**, so you do *not* need Fraunces installed to use the logo. You only need the font if you are setting *other* headline text.

---

## 5. Clear space & minimum size

**Clear space:** keep a margin of **half the badge height** on all four sides. If the mark is 40px tall, keep 20px clear. Nothing — text, edges, other logos — enters that zone.

**Minimum sizes:**

|  | Digital | Print |
|---|---|---|
| Mark alone | 16px | 6mm |
| Full lockup | 90px wide | 25mm wide |

Below these the K stops reading. Use the mark alone rather than shrinking the lockup.

---

## 6. Do / Don't

**Do**
- Scale proportionally, from the SVG.
- Put the clay mark on cream/paper, and the tan mark on ink.
- Give it room. The mark works because it is simple.

**Don't**
- ❌ Add gradients, shadows, glows, bevels, or outlines.
- ❌ Rotate, skew, stretch, or squash it.
- ❌ Recolour it outside the palette (no purple, no blue).
- ❌ Redraw or re-space the K — use the supplied files.
- ❌ Put the **clay** mark on a dark background (use **tan**).
- ❌ Set the wordmark in any font other than Fraunces 600.
- ❌ Use the old **purple/indigo K** from the internal dashboard — it is retired.

---

## 7. Print

- Send **vector** (SVG or PDF). Only use raster at **350 dpi** at final size if forced.
- The CMYK values above are a **naive conversion** — have the printer convert via a proper ICC profile (FOGRA39 / GRACoL) for the job.
- **Pantone:** deliberately not specified. Ask the printer to match a physical swatch to `#C15F3C` rather than trusting a guessed Pantone number.
- **Business cards:** see [`print/BUSINESS-CARD.md`](print/BUSINESS-CARD.md) for specs, and [`print/business-card.html`](print/business-card.html) for a ready-to-print template (open in Chrome → Print → Save as PDF).

---

## 8. Repo layout

```
brand.json              Machine-readable tokens (colours, fonts, rules)
CLAUDE.md               Hard rules for AI tools
logo/svg/               Vector logos — start here
logo/png/               Raster exports, transparent, 64–2048px
logo/favicon/           favicon.ico, apple-touch-icon, PWA icons
fonts/                  Fraunces + Geist (OFL)
print/                  Business card spec + printable template
tools/                  Build script that regenerates every asset
```

## 9. Regenerating the assets

Every asset is generated from source geometry — nothing was hand-traced.

```bash
python3 -m venv .venv && ./.venv/bin/pip install -r tools/requirements.txt
./.venv/bin/python tools/build_brand.py
```

The script derives the mark, flattens it to a compound path, outlines the wordmark from Fraunces, and exports every SVG/PNG/ICO. It self-checks that the K knockout survives rasterisation. It only rewrites `logo/` — your docs and fonts are safe.

---

*Questions, or need an asset that isn't here? Ask Bharathi.*
