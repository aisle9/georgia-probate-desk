#!/usr/bin/env python3
"""Build the Georgia Probate Forms logo and icon SVGs.

Run from the repo root:  python3 scripts/build_brand.py
Needs: pip install uharfbuzz fonttools brotli
Writes brand/logo/*.svg, brand/icons/*.svg and favicon.svg.
The wordmark is converted to outlines, so the SVGs need no web fonts.
PNG and ICO files are made afterwards by scripts/render_brand_png.js.
"""
import os
import uharfbuzz as hb
from fontTools.pens.recordingPen import RecordingPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets/fonts/fraunces-latin.woff2")

PINE = "#1F4D3F"
PINE_SOFT = "#E4EFEA"
CLAY = "#D9774B"
CLAY_TEXT = "#9C4A22"
INK = "#1C2421"
WHITE = "#FFFFFF"
DARK_BG = "#101614"
PINE_LIGHT = "#8FD0B6"
CLAY_LIGHT = "#F0A47F"


def load_font():
    from fontTools.ttLib import TTFont
    import io
    buf = io.BytesIO()
    t = TTFont(FONT)
    t.flavor = None
    t.save(buf)
    face = hb.Face(hb.Blob(buf.getvalue()))
    font = hb.Font(face)
    font.set_variations({"wght": 600, "opsz": 72})
    return font, face.upem


FONT_OBJ, UPEM = load_font()


def text_path(text, size, x, y, tracking=0.0):
    """Return (svg path d, advance width) for text set at baseline y."""
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(FONT_OBJ, buf, {"kern": True, "liga": True})
    s = size / UPEM
    pen_x = 0.0
    parts = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        rec = RecordingPen()
        FONT_OBJ.draw_glyph_with_pen(info.codepoint, rec)
        ox = x + (pen_x + pos.x_offset) * s
        oy = y
        def P(pt):
            return f"{ox + pt[0] * s:.2f} {oy - pt[1] * s:.2f}"
        for op, args in rec.value:
            if op == "moveTo":
                parts.append("M" + P(args[0]))
            elif op == "lineTo":
                parts.append("L" + P(args[0]))
            elif op == "qCurveTo":
                pts = list(args)
                # expand implied on-curve points
                if len(pts) > 2:
                    for i in range(len(pts) - 2):
                        c = pts[i]
                        n = pts[i + 1]
                        mid = ((c[0] + n[0]) / 2, (c[1] + n[1]) / 2)
                        parts.append("Q" + P(c) + " " + P(mid))
                    parts.append("Q" + P(pts[-2]) + " " + P(pts[-1]))
                else:
                    parts.append("Q" + P(pts[0]) + " " + P(pts[1]))
            elif op == "curveTo":
                parts.append("C" + " ".join(P(p) for p in args))
            elif op in ("closePath", "endPath"):
                parts.append("Z")
        pen_x += pos.x_advance + tracking * UPEM
    return "".join(parts), pen_x * s


def mark(x=0, y=0, size=64, bg=PINE, sheet=WHITE, fold=PINE_SOFT, lines=PINE, check=CLAY, rounded=True):
    """The brand mark: a completed form on a rounded tile."""
    k = size / 64
    def t(v):
        return f"{v * k:.2f}"
    tile = (f'<rect x="{t(0)}" y="{t(0)}" width="{t(64)}" height="{t(64)}" rx="{t(14 if rounded else 0)}" fill="{bg}"/>'
            if bg else "")
    return (
        f'<g transform="translate({x} {y})">{tile}'
        f'<path d="M{t(21)} {t(11)}H{t(37.5)}L{t(46)} {t(19.5)}V{t(51)}a{t(2.5)} {t(2.5)} 0 0 1-{t(2.5)} {t(2.5)}H{t(21)}'
        f'a{t(2.5)} {t(2.5)} 0 0 1-{t(2.5)}-{t(2.5)}V{t(13.5)}a{t(2.5)} {t(2.5)} 0 0 1 {t(2.5)}-{t(2.5)}z" fill="{sheet}"/>'
        f'<path d="M{t(37.5)} {t(11)}V{t(17)}a{t(2.5)} {t(2.5)} 0 0 0 {t(2.5)} {t(2.5)}H{t(46)}z" fill="{fold}"/>'
        f'<path d="M{t(24.5)} {t(25)}H{t(39.5)}M{t(24.5)} {t(31.5)}H{t(35)}" stroke="{lines}" stroke-width="{t(3)}" stroke-linecap="round" fill="none"/>'
        f'<path d="M{t(24.5)} {t(42)}l{t(4.2)} {t(4.2)}l{t(9.3)}-{t(9.3)}" stroke="{check}" stroke-width="{t(3.6)}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        f'</g>'
    )


def mark_small(size=64, rounded=True):
    """Simplified mark for 16-32px favicons: bigger sheet, one line, bolder check."""
    k = size / 64
    def t(v):
        return f"{v * k:.2f}"
    return (
        f'<rect width="{t(64)}" height="{t(64)}" rx="{t(14 if rounded else 0)}" fill="{PINE}"/>'
        f'<path d="M{t(19)} {t(8)}H{t(38)}L{t(48)} {t(18)}V{t(53)}a{t(3)} {t(3)} 0 0 1-{t(3)} {t(3)}H{t(19)}'
        f'a{t(3)} {t(3)} 0 0 1-{t(3)}-{t(3)}V{t(11)}a{t(3)} {t(3)} 0 0 1 {t(3)}-{t(3)}z" fill="{WHITE}"/>'
        f'<path d="M{t(23)} {t(24)}H{t(39)}" stroke="{PINE}" stroke-width="{t(5)}" stroke-linecap="round"/>'
        f'<path d="M{t(23.5)} {t(39)}l{t(5.5)} {t(5.5)}l{t(11)}-{t(11)}" stroke="{CLAY}" stroke-width="{t(5.5)}" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    )


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')


def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(content)
    print("wrote", rel)


def horizontal(variant):
    name_color, accent_color, m = {
        "color": (INK, CLAY_TEXT, mark()),
        "reverse": (WHITE, CLAY_LIGHT, mark(bg=WHITE, sheet=PINE, fold=PINE_LIGHT, lines=WHITE, check=CLAY)),
        "mono": (INK, INK, mark(bg=INK, sheet=WHITE, fold="#C9CFCC", lines=INK, check=INK)),
    }[variant]
    d1, w1 = text_path("Georgia Probate", 30, 80, 43)
    d2, w2 = text_path("Forms", 30, 80 + w1 + 8, 43)
    W = 80 + w1 + 8 + w2 + 4
    body = m + f'<path d="{d1}" fill="{name_color}"/><path d="{d2}" fill="{accent_color}"/>'
    return svg(W, 64, body, "Georgia Probate Forms")


def stacked(variant):
    name_color, accent_color, m = {
        "color": (INK, CLAY_TEXT, None),
        "reverse": (WHITE, CLAY_LIGHT, None),
    }[variant]
    d1, w1 = text_path("Georgia Probate", 30, 0, 0)
    W = w1 + 8
    mk = mark(x=(W - 72) / 2, y=0, size=72) if variant == "color" else \
        mark(x=(W - 72) / 2, y=0, size=72, bg=WHITE, sheet=PINE, fold=PINE_LIGHT, lines=WHITE, check=CLAY)
    d1, _ = text_path("Georgia Probate", 30, 4, 112)
    _, w2 = text_path("Forms", 30, 0, 0)
    d2, _ = text_path("Forms", 30, (W - w2) / 2, 146)
    body = mk + f'<path d="{d1}" fill="{name_color}"/><path d="{d2}" fill="{accent_color}"/>'
    return svg(W, 156, body, "Georgia Probate Forms")


# ---- UI icons: 24px grid, 1.75 stroke, round caps, currentColor ----
ICONS = {
    "guide": '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v15H5.5A1.5 1.5 0 0 0 4 20.5z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v15h5.5a1.5 1.5 0 0 1 1.5 1.5z"/>',
    "form": '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v4h4M9 11h6M9 15h4"/>',
    "prepare": '<path d="M13 3H7a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1v-7"/><path d="M9.5 16.5l.6-2.9 7.6-7.6a1.6 1.6 0 0 1 2.3 2.3l-7.6 7.6z"/>',
    "check": '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M9 14l2 2 4-4"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="1.5"/><path d="M4 10h16M8.5 3v4M15.5 3v4M8 14h2M14 14h2M8 17h2"/>',
    "county": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0C18.5 15.4 12 21 12 21z"/><circle cx="12" cy="10" r="2.4"/>',
    "question": '<circle cx="12" cy="12" r="9"/><path d="M9.6 9.4a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2.2-2.4 3.7"/><path d="M12 17.2v.1"/>',
    "news": '<path d="M5 5h11v14H6a1 1 0 0 1-1-1z"/><path d="M16 9h3v9a1 1 0 0 1-1 1h-2M8 9h5M8 12.5h5M8 16h3"/>',
    "attorney": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/>',
    "people": '<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="16.5" cy="9.5" r="2.4"/><path d="M15.5 14.2A4.6 4.6 0 0 1 21 19"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7.5V12l3 2"/>',
    "download": '<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19.5h14"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "print": '<path d="M7 9V4h10v5M7 17H5a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2"/><rect x="7" y="14" width="10" height="6" rx="1"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.8v.1"/>',
    "alert": '<path d="M10.3 4.3L2.9 17.5A2 2 0 0 0 4.6 20.5h14.8a2 2 0 0 0 1.7-3L13.7 4.3a2 2 0 0 0-3.4 0z"/><path d="M12 9.5v4.5M12 17v.1"/>',
    "arrow-right": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def icon_svg(body, name):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" '
            'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'<!-- gpf-icon: {name} -->{body}</svg>\n')


def main():
    write("brand/logo/gpf-mark.svg", svg(64, 64, mark(), "Georgia Probate Forms"))
    write("brand/logo/gpf-mark-reverse.svg",
          svg(64, 64, mark(bg=WHITE, sheet=PINE, fold=PINE_LIGHT, lines=WHITE, check=CLAY), "Georgia Probate Forms"))
    write("brand/logo/gpf-mark-mono.svg",
          svg(64, 64, mark(bg=INK, sheet=WHITE, fold="#C9CFCC", lines=INK, check=INK), "Georgia Probate Forms"))
    for v in ("color", "reverse", "mono"):
        write(f"brand/logo/gpf-logo-horizontal-{v}.svg", horizontal(v))
    for v in ("color", "reverse"):
        write(f"brand/logo/gpf-logo-stacked-{v}.svg", stacked(v))
    # favicon: simplified mark that stays legible at 16px
    write("favicon.svg", svg(64, 64, mark_small(), "Georgia Probate Forms"))
    write("brand/logo/gpf-mark-small.svg", svg(64, 64, mark_small(), "Georgia Probate Forms"))
    write("brand/logo/gpf-mark-square.svg", svg(64, 64, mark(rounded=False), "Georgia Probate Forms"))
    # icons
    sprite = ['<svg xmlns="http://www.w3.org/2000/svg" style="display:none">']
    for name, body in ICONS.items():
        write(f"brand/icons/{name}.svg", icon_svg(body, name))
        sprite.append(f'<symbol id="i-{name}" viewBox="0 0 24 24">{body}</symbol>')
    sprite.append("</svg>")
    write("brand/icons/sprite.svg", "".join(sprite) + "\n")


if __name__ == "__main__":
    main()
