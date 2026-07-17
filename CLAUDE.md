# Instructions for Claude / AI tools

You are working with the **Kortex** brand. Follow these rules exactly. They override your default design instincts.

Read `brand.json` for the machine-readable values. This file explains the intent.

---

## The one-paragraph brief

Kortex is an AI consulting firm. The brand is **warm, editorial, and quiet** — earthy clay on cream, a serif voice, lots of space. It is deliberately *not* a typical tech look: no purple/blue gradients, no neon, no dark-mode glow, no rounded-everything SaaS template. When in doubt, remove something.

## Non-negotiables

1. **Use the supplied logo files.** Never redraw the mark, never recreate it with CSS/emoji/text, never trace it. Reference the SVGs in `logo/svg/`.
2. **Clay `#C15F3C` on light. Tan `#DB8A5F` on dark.** Clay on a dark ground goes muddy — this is the single most common mistake.
3. **Cream `#F4F1E8` is the background, not white.** Ink `#1C1916` is the text, not black.
4. **Clay is the only accent.** Do not introduce a second accent colour. Semantic red/green are allowed only for status.
5. **Fraunces 600 (`opsz 144`) for headlines and the wordmark. Geist for everything else.** Both are in `fonts/`.
6. **Clear space = half the badge height on all four sides.** Do not crowd it.
7. **Never** add gradients, shadows, glows, outlines, or rotation to the mark.
8. The old **purple/indigo K** from the internal dashboard is **retired**. If you see it, replace it.

## Choosing the right file

- Light background → `logo/svg/kortex-lockup-horizontal.svg`
- Dark background → `logo/svg/kortex-lockup-horizontal-dark.svg`
- Icon only / square / avatar → `logo/svg/kortex-mark-clay.svg`
- Icon on dark → `logo/svg/kortex-mark-tan.svg` (`-cream` if restricted to one colour)
- Single-colour process → `logo/svg/kortex-lockup-horizontal-mono-ink.svg`
- Tall/narrow space → `logo/svg/kortex-lockup-stacked.svg`

The wordmark in these files is **already outlined**, so the logo renders correctly even where Fraunces is not installed.

## Making printables (business cards, letterheads, signage)

- Start from `print/business-card.html`. It is a working, print-correct reference: real mm units, 3mm bleed, 5mm safe margin, `@page` set up for PDF export.
- Use **mm** units and set `@page { size: <w>mm <h>mm; margin: 0 }`. Do not lay out print work in `px`.
- Include **3mm bleed** on every edge and keep all text inside a **5mm safe margin**.
- Embed fonts from `fonts/` with `@font-face` and a relative path.
- Set `print-color-adjust: exact` so the cream/ink grounds actually print.
- Deliver as **PDF via print-to-PDF**, or SVG. Do not deliver a screenshot.
- Do not invent a Pantone number. If asked, say it must be matched physically to `#C15F3C`.

## Writing copy

Kortex writes plainly and concretely. Say what the thing does. No "revolutionary", no "unlock the power of", no exclamation marks. The website voice is: *"Kortex builds operational AI systems that replace fragmented coordination with connected infrastructure."*

## If you are asked for something not covered here

Follow the spirit: warm, editorial, restrained, clay-on-cream. If a request would break a rule above (e.g. "make the logo blue", "add a glow"), say so and offer the on-brand alternative instead of silently complying.
