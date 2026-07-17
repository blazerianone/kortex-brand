#!/usr/bin/env python3
"""Generate the Kortex brand asset set from source geometry + fonts.

Mark = "K-Badge" (concept 09): a solid squircle with the K knocked out.
Everything is derived here so the assets are reproducible.
"""
import os, json, shutil
from shapely.geometry import box, LineString
from shapely.ops import unary_union
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
import cairosvg
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(HERE, "_ttf")
OUT = "/home/solsafepayment/kortex-brand"

CLAY = "#C15F3C"
CLAY_DEEP = "#A8492A"
TAN = "#DB8A5F"
CREAM = "#F4F1E8"
INK = "#1C1916"

# ---------------------------------------------------------------- mark geometry
# Source (viewBox 0 0 48 48): squircle x6 y6 w36 h36 r10.5, K stroked at 5.6
BADGE = dict(x=6, y=6, w=36, h=36, r=10.5)
K_STROKE = 5.6
K_LINES = [
    [(19, 15), (19, 33)],                 # stem
    [(32, 15), (21.5, 24), (32, 33)],     # arms
]

def to_ttf(woff2_path):
    """HarfBuzz + some tools can't read woff2 — decompress to a real TTF first."""
    os.makedirs(TMP, exist_ok=True)
    out = os.path.join(TMP, os.path.basename(woff2_path).replace(".woff2", ".ttf"))
    if not os.path.exists(out):
        f = TTFont(woff2_path)
        f.flavor = None
        f.save(out)
    return out


def mark_svg(color, size=48):
    """Mask-based mark: true curves, tiny file. Primary web/AI asset."""
    b = BADGE
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="{size}" height="{size}" role="img" aria-label="Kortex">
  <title>Kortex</title>
  <defs>
    <mask id="kortex-k">
      <rect x="{b['x']}" y="{b['y']}" width="{b['w']}" height="{b['h']}" rx="{b['r']}" fill="#fff"/>
      <g fill="none" stroke="#000" stroke-width="{K_STROKE}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M19 15 V33"/>
        <path d="M32 15 L21.5 24 L32 33"/>
      </g>
    </mask>
  </defs>
  <rect x="{b['x']}" y="{b['y']}" width="{b['w']}" height="{b['h']}" rx="{b['r']}" fill="{color}" mask="url(#kortex-k)"/>
</svg>
'''

def _ring_to_path(coords):
    d = "M " + " L ".join(f"{x:.3f} {y:.3f}" for x, y in coords[:-1]) + " Z"
    return d

def mark_outlined_path():
    """Flatten squircle-minus-K into one compound path (no mask). Print safe."""
    b = BADGE
    r = b["r"]
    rect = box(b["x"] + r, b["y"] + r, b["x"] + b["w"] - r, b["y"] + b["h"] - r).buffer(
        r, quad_segs=24, join_style=1
    )
    k = unary_union([LineString(l).buffer(K_STROKE / 2, quad_segs=24, cap_style=1, join_style=1)
                     for l in K_LINES])
    shape = rect.difference(k)
    parts = [_ring_to_path(list(shape.exterior.coords))]
    for interior in shape.interiors:
        parts.append(_ring_to_path(list(interior.coords)))
    return " ".join(parts)

def mark_outlined_svg(color, size=48):
    d = mark_outlined_path()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="{size}" height="{size}" role="img" aria-label="Kortex">
  <title>Kortex</title>
  <path fill="{color}" fill-rule="evenodd" d="{d}"/>
</svg>
'''

# ---------------------------------------------------------------- wordmark
def wordmark_path(font_path, text="Kortex", axes=None):
    """Outline text to a single SVG path (y-down, cap height normalised later)."""
    font_path = to_ttf(font_path)
    f = TTFont(font_path)
    if axes and "fvar" in f:
        avail = {a.axisTag for a in f["fvar"].axes}
        loc = {k: v for k, v in axes.items() if k in avail}
        f = instancer.instantiateVariableFont(f, loc)
    upm = f["head"].unitsPerEm
    cap = getattr(f["OS/2"], "sCapHeight", None) or int(upm * 0.7)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    try:
        import uharfbuzz as hb
        with open(font_path, "rb") as fh:
            blob = hb.Blob(fh.read())
        face = hb.Face(blob)
        hbfont = hb.Font(face)
        if axes:
            hbfont.set_variations({k: v for k, v in axes.items()})
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(hbfont, buf)
        order = [(g.codepoint, p.x_offset, p.y_offset, p.x_advance)
                 for g, p in zip(buf.glyph_infos, buf.glyph_positions)]
        names = f.getGlyphOrder()
        seq = [(names[gid], xo, yo, xa) for gid, xo, yo, xa in order]
    except Exception:
        seq, x = [], 0
        hmtx = f["hmtx"]
        for ch in text:
            gn = cmap[ord(ch)]
            seq.append((gn, 0, 0, hmtx[gn][0]))
    d, pen_x = [], 0
    for gn, xo, yo, xa in seq:
        pen = SVGPathPen(gs)
        # flip y (font y-up -> svg y-down) and place
        t = Transform(1, 0, 0, -1, pen_x + xo, 0)
        tp = TransformPen(pen, t)
        gs[gn].draw(tp)
        seg = pen.getCommands()
        if seg:
            d.append(seg)
        pen_x += xa
    return " ".join(d), pen_x, cap, upm

# ---------------------------------------------------------------- lockups
def lockup_svg(mark_color, word_color, word_d, word_w, cap, upm, stacked=False, gap_ratio=0.42):
    """Compose mark + outlined wordmark into one self-contained SVG (no fonts, no masks)."""
    badge = BADGE["h"]                    # 36 visual units
    cap_target = badge * 0.70             # wordmark cap height relative to badge
    s = cap_target / cap
    ww = word_w * s
    d_mark = mark_outlined_path()

    if not stacked:
        gap = badge * gap_ratio
        total_w, total_h = badge + gap + ww, badge
        mark_t = f"translate({-BADGE['x']},{-BADGE['y']})"
        word_t = f"translate({badge + gap},{(badge + cap_target) / 2}) scale({s:.6f})"
    else:
        # stacked: let the mark carry the lockup, so scale it up against the wordmark
        ms = 1.75
        mark_w = badge * ms
        gap_v = badge * 0.42
        total_w = max(mark_w, ww)
        total_h = mark_w + gap_v + cap_target
        mx = (total_w - mark_w) / 2
        mark_t = f"translate({mx},0) scale({ms}) translate({-BADGE['x']},{-BADGE['y']})"
        word_t = f"translate({(total_w - ww) / 2},{mark_w + gap_v + cap_target}) scale({s:.6f})"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.2f} {total_h:.2f}" width="{total_w:.0f}" height="{total_h:.0f}" role="img" aria-label="Kortex">
  <title>Kortex</title>
  <path transform="{mark_t}" fill="{mark_color}" fill-rule="evenodd" d="{d_mark}"/>
  <path transform="{word_t}" fill="{word_color}" d="{word_d}"/>
</svg>
'''

def wordmark_only_svg(color, word_d, word_w, cap, upm):
    s = 100.0 / cap
    w = word_w * s
    h = 100.0 * 1.35
    baseline = 100.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="Kortex">
  <title>Kortex</title>
  <path transform="translate(0,{baseline}) scale({s})" fill="{color}" d="{word_d}"/>
</svg>
'''

# ---------------------------------------------------------------- build
def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        fh.write(content)
    return path

def png(svg_path, out_path, width):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    cairosvg.svg2png(url=svg_path, write_to=out_path, output_width=width,
                     output_height=None, background_color=None)

def main():
    # only regenerate the generated dirs — never blow away docs/fonts/tools
    os.makedirs(OUT, exist_ok=True)
    for sub in ("logo/svg", "logo/png", "logo/favicon"):
        d = os.path.join(OUT, sub)
        if os.path.isdir(d):
            shutil.rmtree(d)

    svg = os.path.join(OUT, "logo", "svg")
    pngd = os.path.join(OUT, "logo", "png")
    fav = os.path.join(OUT, "logo", "favicon")

    # --- marks (outlined compound path: no mask, no strokes, print-safe)
    w(f"{svg}/kortex-mark-clay.svg", mark_outlined_svg(CLAY))
    w(f"{svg}/kortex-mark-ink.svg", mark_outlined_svg(INK))
    w(f"{svg}/kortex-mark-cream.svg", mark_outlined_svg(CREAM))
    w(f"{svg}/kortex-mark-tan.svg", mark_outlined_svg(TAN))
    w(f"{svg}/kortex-favicon.svg", mark_outlined_svg(CLAY, size=32))

    # --- wordmarks
    serif = os.path.join(HERE, "fr-roman.woff2")
    sans = os.path.join(HERE, "p700.woff2")
    sd, sw_, scap, supm = wordmark_path(serif, "Kortex", {"wght": 600, "opsz": 144, "SOFT": 0, "WONK": 0})
    nd, nw_, ncap, nupm = wordmark_path(sans, "Kortex", None)

    w(f"{svg}/kortex-wordmark-ink.svg", wordmark_only_svg(INK, sd, sw_, scap, supm))
    w(f"{svg}/kortex-wordmark-cream.svg", wordmark_only_svg(CREAM, sd, sw_, scap, supm))

    # --- lockups (serif = primary)
    w(f"{svg}/kortex-lockup-horizontal.svg", lockup_svg(CLAY, INK, sd, sw_, scap, supm))
    w(f"{svg}/kortex-lockup-horizontal-dark.svg", lockup_svg(TAN, CREAM, sd, sw_, scap, supm))
    w(f"{svg}/kortex-lockup-horizontal-mono-ink.svg", lockup_svg(INK, INK, sd, sw_, scap, supm))
    w(f"{svg}/kortex-lockup-horizontal-mono-cream.svg", lockup_svg(CREAM, CREAM, sd, sw_, scap, supm))
    w(f"{svg}/kortex-lockup-stacked.svg", lockup_svg(CLAY, INK, sd, sw_, scap, supm, stacked=True))
    w(f"{svg}/kortex-lockup-horizontal-sans.svg", lockup_svg(CLAY, INK, nd, nw_, ncap, nupm))

    # --- PNG exports (transparent background)
    for size in (64, 128, 256, 512, 1024):
        png(f"{svg}/kortex-mark-clay.svg", f"{pngd}/kortex-mark-clay-{size}.png", size)
        png(f"{svg}/kortex-mark-cream.svg", f"{pngd}/kortex-mark-cream-{size}.png", size)
        png(f"{svg}/kortex-mark-tan.svg", f"{pngd}/kortex-mark-tan-{size}.png", size)
    for size in (512, 1024, 2048):
        png(f"{svg}/kortex-lockup-horizontal.svg", f"{pngd}/kortex-lockup-horizontal-{size}.png", size)
        png(f"{svg}/kortex-lockup-horizontal-dark.svg", f"{pngd}/kortex-lockup-horizontal-dark-{size}.png", size)

    # --- favicons
    for size in (16, 32, 48, 180, 512):
        png(f"{svg}/kortex-mark-clay.svg", f"{fav}/icon-{size}.png", size)
    shutil.copy(f"{fav}/icon-180.png", f"{fav}/apple-touch-icon.png")
    imgs = [Image.open(f"{fav}/icon-{s}.png").convert("RGBA") for s in (16, 32, 48)]
    imgs[0].save(f"{fav}/favicon.ico", format="ICO",
                 sizes=[(16, 16), (32, 32), (48, 48)], append_images=imgs[1:])

    # --- self-check: PNGs must not be a solid block (the K must be knocked out)
    im = Image.open(f"{fav}/icon-512.png").convert("RGBA")
    cx = [im.getpixel((256, y))[3] for y in range(120, 400)]
    assert min(cx) == 0, "K knockout missing from PNG export!"
    print("PNG knockout self-check: PASS")
    print("SVGs:", len(os.listdir(svg)), "| PNGs:", len(os.listdir(pngd)), "| favicon:", len(os.listdir(fav)))
    print("serif wordmark: width=%.1f cap=%d upm=%d" % (sw_, scap, supm))

if __name__ == "__main__":
    main()
