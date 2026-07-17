# Business card — specification

A ready-to-print template lives in [`business-card.html`](business-card.html).

## How to produce a PDF

1. Open `business-card.html` in **Chrome**.
2. Edit the details near the bottom of the file (name, title, email, phone) — they are plain HTML.
3. `Ctrl/Cmd + P` → **Destination: Save as PDF** → **Margins: None** → **Background graphics: ON**.
4. Send the PDF to the printer.

The page is set to the trim size **plus 3mm bleed on every edge**, so the PDF exports at `91 × 61 mm` for an `85 × 55 mm` card. Tell the printer the file **includes bleed**. On screen you'll see a dashed line showing where it trims — that line never prints.

## Specs

| | Value |
|---|---|
| Trim size (India / EU) | **85 × 55 mm** |
| Trim size (US) | 88.9 × 50.8 mm (3.5 × 2 in) |
| Bleed | **3 mm** all round |
| Safe margin | **5 mm** — no text outside this |
| Logo on card | lockup ~22 mm wide (front), mark ~16 mm (back) |
| Minimum logo size | mark 6 mm / lockup 25 mm — do not go below |
| Resolution | Vector. If raster is forced: 350 dpi at final size |

## Colour

| Element | Colour | CMYK (starting point) |
|---|---|---|
| Card background | Cream `#F4F1E8` | 0/1/5/4 |
| Text | Ink `#1C1916` | 0/11/21/89 |
| Mark, rule (front) | Clay `#C15F3C` | 0/51/69/24 |
| Back of card | Ink ground + **Tan** `#DB8A5F` mark | 0/37/57/14 |

**Important:** these CMYK values are a naive conversion. Ask the printer to convert via a proper ICC profile (FOGRA39 / GRACoL) for the specific stock. Do **not** specify a Pantone number from memory — if you want a spot colour, have the printer match a physical swatch to `#C15F3C`.

## Stock recommendation

The brand is warm and tactile — the stock should reflect that.

- **350–400 gsm** uncoated or lightly textured stock.
- **Matte or soft-touch** finish. Avoid gloss — it fights the earthy palette.
- A natural/off-white stock suits the cream ground better than bright white. If the stock is already cream, you can leave the background unprinted and save ink.
- Optional and very on-brand: **letterpress or blind deboss** of the K-Badge on the back.

## Layout notes

- **Front:** lockup top-left, contact details bottom-left, generous space. Do not centre everything.
- **Back:** ink ground, tan mark centred, nothing else. The restraint is the point.
- Keep the clear space (half the badge height) around the mark — do not push it to the edge.
