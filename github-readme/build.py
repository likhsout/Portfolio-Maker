#!/usr/bin/env python3
"""Builds a GitHub profile README: animated SVG cards in light and dark, plus the markdown.

    pip install -r github-readme/requirements.txt
    python3 github-readme/build.py              writes dist/github-readme/
    python3 github-readme/build.py --out DIR    writes DIR/

GitHub shows README pictures through <img>, where web fonts cannot load, so every piece of text
is converted to outlines. That needs the Google Sans Flex variable font (OFL, about 4 MB): it is
downloaded once into github-readme/fonts/, or pass your own copy with --font FILE.

The words come from profile.json and the colours from theme.json. Read github-readme/GUIDE.md
before changing the layout.
"""
import argparse
import html
import io
import os
import re
import sys
import urllib.request

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "shared"))
from common import ROOT, frame, icons, load, per_row, profile, theme, write  # noqa: E402

E = html.escape
P, THEME, ICONS = profile(), theme(), icons()
ME, USER = P["person"], P["github_user"]
PER_ROW = per_row(P, "readme")
FLOWING = P["readme"].get("banner", "flowing") == "flowing"
BRAND = load("shared", "brand-icons.json")  # toolkit chip logos: 24 x 24 paths from Simple Icons (CC0), keyed by chip label
ALT = f"{ME['name']}, {ME['place']}. {ME['tagline']}"
TOOLKIT_ALT = "Toolkit. " + "; ".join(f"{k['group']}: {', '.join(k['items'])}" for k in P["toolkit"])

FONT_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/googlesansflex/GoogleSansFlex%5BROND,opsz,slnt,wdth,wght%5D.ttf"
FONT_FILE = os.path.join(ROOT, "github-readme", "fonts", "GoogleSansFlex.ttf")


def get_font():
    if not os.path.exists(FONT_FILE):
        print("Downloading Google Sans Flex (once, about 4 MB)...")
        with urllib.request.urlopen(FONT_URL, timeout=60) as r:
            data = r.read()
        TTFont(io.BytesIO(data))  # stops here if the download is not a font
        os.makedirs(os.path.dirname(FONT_FILE), exist_ok=True)
        with open(FONT_FILE, "wb") as fh:
            fh.write(data)
    return FONT_FILE


def palette(name):
    """Turns the shared theme tokens into the roles the pictures use."""
    c = THEME[name]
    big = lambda r, shape: dict(bg=c[f"{r}-bg"], deco=c[f"{r}-deco"], fg="#FFFFFF", sub=c[f"{r}-sub"], shape=c[shape], icon=c["mark"],
                                btn_bg=c[f"{r}-btn"], btn_fg=c[f"{r}-btn-fg"], chip_bg=c[f"{r}-chip"], chip_fg="#FFFFFF")
    small = lambda r: {k: c[f"{r}-{k}"] for k in ("bg", "fg", "sub", "ibg", "ifg", "deco")}
    return dict(hero_bg=c["hero"], hero_fg=c["hero-fg"], hero_sub=c["hero-sub"], hero_shape=c["hero-shape"], hero_mark=c["on-primary"],
                hero_pill=c["hero-pill"], hero_blob=c["hero-blob"], tag_bg=c["primary"], tag_fg=c["on-primary"], label=c["muted"],
                chip_bg=c["surface"], chip_fg=c["on"], chip_line=c["outline"], chip_logo=c["primary"], head_fg=c["on"], head_mark=c["primary"],
                crim=big("crim", "gold"), plum=big("plum", "plum-shape"), rose=small("rose"), amber=small("amber"),
                filled=(c["primary"], c["on-primary"], None), tonal=(c["pc"], c["on-pc"], None))


# ───────────────────────────── text as outlines ─────────────────────────────


class Face:
    """One static weight of the font: shapes text and returns its outline."""

    def __init__(self, font_path, wght, opsz):
        var = TTFont(font_path)
        inst = instancer.instantiateVariableFont(var, {"wght": wght, "opsz": opsz, "wdth": 100, "ROND": 0, "slnt": 0})
        buf = io.BytesIO()
        inst.save(buf)
        data = buf.getvalue()
        self.tt = TTFont(io.BytesIO(data))
        self.glyphs = self.tt.getGlyphSet()
        self.upm = self.tt["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(data))

    def _shape(self, s):
        b = hb.Buffer()
        b.add_str(s)
        b.guess_segment_properties()
        hb.shape(self.hb, b)
        if any(i.codepoint == 0 for i in b.glyph_infos):
            sys.exit(f"The font has no glyph for part of {s!r}. Use Latin text here, or pass another font with --font.")
        return [(self.tt.getGlyphName(i.codepoint), p.x_advance, p.x_offset, p.y_offset)
                for i, p in zip(b.glyph_infos, b.glyph_positions)]

    def width(self, s, size, track=0.0):
        g = self._shape(s)
        return (sum(a for _, a, _, _ in g) / self.upm + track * len(g)) * size

    def outline(self, s, track=0.0):
        pen = SVGPathPen(self.glyphs, ntos=lambda v: str(int(round(v))))
        x = 0
        for name, adv, xo, yo in self._shape(s):
            self.glyphs[name].draw(TransformPen(pen, (1, 0, 0, 1, x + xo, yo)))
            x += adv + track * self.upm
        return pen.getCommands()


FACES = {}


def text(s, x, y, size, face, fill, anchor="start", track=0.0):
    """Outlined text with its baseline at y. anchor: start, middle or end."""
    f = FACES[face]
    w = f.width(s, size, track)
    if anchor == "middle":
        x -= w / 2
    elif anchor == "end":
        x -= w
    k = size / f.upm
    return f'<path fill="{fill}" transform="translate({x:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" d="{f.outline(s, track)}"/>'


def fit(s, size, face, max_w):
    """The size at which s fits on one line, at most a quarter smaller than asked."""
    small = size * min(1, max_w / FACES[face].width(s, size))
    if small < size * .75:
        sys.exit(f"\"{s}\" is too long for a card with {PER_ROW} in a row. Shorten it, or put fewer cards in a row.")
    return small


def _greedy(s, size, face, max_w):
    f, lines, cur = FACES[face], [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if cur and f.width(trial, size) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def wrap(s, size, face, max_w):
    """Wraps to max_w, then narrows the box while the line count holds, so no line ends on a lone word."""
    best = _greedy(s, size, face, max_w)
    w = max_w
    while len(best) > 1 and w > max_w * 0.55:
        w -= 6
        trial = _greedy(s, size, face, w)
        if len(trial) != len(best):
            break
        best = trial
    return best


# ───────────────────────────── shapes ─────────────────────────────

MOTION = """<style>
@media (prefers-reduced-motion:no-preference){
.spin{animation:spin 24s linear infinite}
.float{animation:float 5s ease-in-out infinite}
.pop{animation:pop 3.2s cubic-bezier(.34,1.56,.64,1) infinite}
.morph{animation:morph 7s ease-in-out infinite}
.twinkle{animation:twinkle 2.8s ease-in-out infinite}
.slow{animation:spin 60s linear infinite}
}
@keyframes twinkle{0%,100%{transform:scale(1) rotate(0)}50%{transform:scale(.55) rotate(45deg)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes float{50%{transform:translateY(-14px)}}
@keyframes pop{50%{transform:scale(1.12)}}
@keyframes morph{0%,100%{rx:42px;transform:rotate(0)}33%{rx:22px;transform:rotate(60deg)}66%{rx:32px;transform:rotate(120deg)}}
</style>"""


def cookie(cx, cy, size, color, n=12, cls="spin"):
    """The Material 3 scalloped circle, spinning around its own centre."""
    r, sw = 40, 16
    dash = 2 * 3.14159265 * r / n
    k = size / 124
    return (f'<g transform="translate({cx} {cy})"><g class="{cls}"><g transform="scale({k:.4f})">'
            f'<circle r="{r}" fill="{color}"/><circle r="{r}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-dasharray="0 {dash:.3f}" stroke-linecap="round"/></g></g></g>')


def icon(name, x, y, size, color, width=2.0):
    """A stroke icon with its top-left corner at x, y."""
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({size / 24:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')



def chip(label, x, y, bg, fg, line=None, size=15, h=36, pad=18, logo=None):
    """A chip. logo is a colour: when given and the label has a logo, it is drawn before the text."""
    mark = 16 if logo and label in BRAND else 0  # no logo for this label: the chip is text only
    lead = pad - 4 if mark else pad
    w = lead + (mark + 8 if mark else 0) + FACES["semi"].width(label, size) + pad
    stroke = f' stroke="{line}" stroke-width="1.5"' if line else ""
    inset = 0.75 if line else 0
    o = f'<rect x="{x + inset:.2f}" y="{y + inset}" width="{w - 2 * inset:.2f}" height="{h - 2 * inset}" rx="12" fill="{bg}"{stroke}/>'
    if mark:
        o += (f'<path fill="{logo}" transform="translate({x + lead:.2f} {y + (h - mark) / 2}) scale({mark / 24:.4f})" '
              f'd="{BRAND[label]}"/>')
    return o + text(label, x + lead + (mark + 8 if mark else 0), y + h / 2 + size * 0.36, size, "semi", fg), w


def svg(w, h, title, body, motion=True):
    title = E(title)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img" '
            f'aria-label="{title}"><title>{title}</title>{MOTION if motion else ""}{body}</svg>\n')


# ───────────────────────────── the images ─────────────────────────────


# One 16 second loop: look around, tilt, wiggle the antennae, hop, with a blink between each.
ANDROID_MOTION = """<style>
.eye{transform-box:fill-box;transform-origin:center}.al{transform-origin:-33px -19px}.ar{transform-origin:33px -19px}.hd{transform-origin:0 34px}
@media (prefers-reduced-motion:no-preference){
.eye{animation:blink 16s linear infinite}.eyes{animation:look 16s ease-in-out infinite}.hd{animation:head 16s ease-in-out infinite}
.al{animation:al 16s ease-in-out infinite}.ar{animation:ar 16s ease-in-out infinite}
}
@keyframes blink{0%,1.5%,3.5%,12%,14%,24%,26%,49%,51%,53%,73%,75%,95%,97%,100%{transform:scaleY(1)}2.5%,13%,25%,50%,52%,74%,96%{transform:scaleY(.1)}}
@keyframes look{0%,4%{transform:translateX(0)}7%,12%{transform:translateX(-7px)}15%,20%{transform:translateX(7px)}23%,100%{transform:translateX(0)}}
@keyframes head{0%,27%{transform:none}31%,36%{transform:rotate(-11deg)}41%,46%{transform:rotate(11deg)}50%,77%{transform:none}
79%{transform:scale(1.08,.88)}82%{transform:translateY(-22px) scale(.96,1.05)}85%{transform:scale(1.07,.9)}87%{transform:translateY(-4px)}89%,100%{transform:none}}
@keyframes al{0%,54%{transform:none}56%,60%{transform:rotate(-16deg)}58%,62%{transform:rotate(10deg)}64%{transform:rotate(-5deg)}66%,79%{transform:none}82%{transform:rotate(-9deg)}85%{transform:rotate(12deg)}89%,100%{transform:none}}
@keyframes ar{0%,54%{transform:none}56%,60%{transform:rotate(16deg)}58%,62%{transform:rotate(-10deg)}64%{transform:rotate(5deg)}66%,79%{transform:none}82%{transform:rotate(9deg)}85%{transform:rotate(-12deg)}89%,100%{transform:none}}
</style>"""


def android(color, eye):
    """The Android robot's head, centred on 0, 0: a dome, two antennae and two eyes, each able to move."""
    ant = f'fill="none" stroke="{color}" stroke-width="8" stroke-linecap="round"'
    return (f'{ANDROID_MOTION}<g class="hd"><path class="al" d="M-33-19L-47-43" {ant}/><path class="ar" d="M33-19L47-43" {ant}/>'
            f'<path d="M-62 34A62 62 0 0 1 62 34Z" fill="{color}"/>'
            f'<g class="eyes"><circle class="eye" cx="-27" cy="7" r="6.5" fill="{eye}"/><circle class="eye" cx="27" cy="7" r="6.5" fill="{eye}"/></g></g>')


def flow(cx, cy, scale, main, gold, plum, steps=36):
    """The flowing frame: gold and plum layers rock behind the main shape. The <animate> element ignores the reduced
    motion setting, so a still copy of the shape takes its place for people who ask for less movement."""
    frames = [frame(k / steps) for k in range(steps)]
    morph = f'<animate attributeName="d" dur="20s" repeatCount="indefinite" values="{";".join(frames + frames[:1])}"/>'

    def layers(ref):
        return (f'<g class="rock-b"><use href="#{ref}" transform="scale(1.1)" fill="{plum}"/></g>'
                f'<g class="rock-a"><use href="#{ref}" transform="scale(1.1)" fill="{gold}"/></g><use href="#{ref}" fill="{main}"/>')
    return (f'<style>.still{{display:none}}.rock-a{{transform:rotate(-7deg)}}.rock-b{{opacity:.6;transform:rotate(12deg)}}'
            f'@media (prefers-reduced-motion:reduce){{.moving{{display:none}}.still{{display:inline}}}}'
            f'@media (prefers-reduced-motion:no-preference){{.rock-a{{animation:rock 11s cubic-bezier(.45,0,.55,1) infinite alternate}}'
            f'.rock-b{{animation:rock2 13s cubic-bezier(.45,0,.55,1) infinite alternate}}}}'
            f'@keyframes rock{{from{{transform:rotate(-8deg)}}to{{transform:rotate(8deg)}}}}'
            f'@keyframes rock2{{from{{transform:rotate(14deg)}}to{{transform:rotate(-6deg)}}}}</style>'
            f'<defs><path id="fm" d="{frames[0]}">{morph}</path><path id="fs" d="{frames[0]}"/></defs>'
            f'<g transform="translate({cx} {cy}) scale({scale})"><g class="moving">{layers("fm")}</g><g class="still">{layers("fs")}</g></g>')


def hero_mark(t):
    """The picture inside the big banner shape: readme.hero_icon in the profile."""
    name = P["readme"]["hero_icon"]
    if name == "android":
        return android(t["hero_mark"], t["hero_shape"])
    return f'<g class="pop">{icon(name, -58, -58, 116, t["hero_mark"], 1.8)}</g>'


def hero(t):
    W, H = 880, 330
    if FLOWING:
        banner = [flow(724, 165, 2.95, t["hero_shape"], t["hero_pill"], t["hero_blob"]), f'<g transform="translate(724 164)">{hero_mark(t)}</g>']
        blob, star = "540 262", (462, 284)
    else:
        banner = [cookie(750, 120, 400, t["hero_shape"]), f'<g transform="translate(750 126)">{hero_mark(t)}</g>']
        blob, star = "588 254", (512, 292)
    o = ['<defs><clipPath id="c"><rect width="880" height="330" rx="44"/></clipPath></defs><g clip-path="url(#c)">',
         f'<rect width="{W}" height="{H}" fill="{t["hero_bg"]}"/>',
         *banner,
         f'<g transform="translate(514 63)"><g class="float"><rect x="-66" y="-29" width="132" height="58" rx="29" fill="{t["hero_pill"]}"/></g></g>',
         f'<g transform="translate({blob})"><rect class="morph" x="-42" y="-42" width="84" height="84" rx="42" fill="{t["hero_blob"]}"/></g>']
    o.append(sparkle(478, 168, 1.25, t["hero_shape"]))
    o.append(sparkle(*star, 0.8, t["hero_pill"], delay=1.2))
    pw = FACES["bold"].width(ME["place"], 15) + 36
    o.append(f'<rect x="40" y="52" width="{pw:.1f}" height="35" rx="17.5" fill="{t["tag_bg"]}"/>')
    o.append(text(ME["place"], 58, 75, 15, "bold", t["tag_fg"]))
    # a long name shrinks to stay clear of the big shape
    size = min(62, 62 * 440 / max(FACES["display"].width(x, 62, -0.02) for x in ME["name_lines"]))
    for i, line in enumerate(ME["name_lines"]):
        o.append(text(line, 38, 152 + i * 61, size, "display", t["hero_fg"], track=-0.02))
    for i, line in enumerate(wrap(ME["tagline"], 19, "regular", 460)):
        o.append(text(line, 40, 257 + i * 27, 19, "regular", t["hero_sub"]))
    o.append("</g>")
    return svg(W, H, ALT, "".join(o))


def toolkit(t):
    W, x0, gap, row_gap, h = 880, 150, 10, 14, 36
    o, y = [], 0
    for group, items in [(k["group"], k["items"]) for k in P["toolkit"]]:
        o.append(text(group.upper(), 0, y + 23, 13, "bold", t["label"], track=0.08))
        x = x0
        for item in items:
            logo = t["chip_logo"]
            piece, w = chip(item, x, y, t["chip_bg"], t["chip_fg"], t["chip_line"], logo=logo)
            if x + w > W:
                x, y = x0, y + h + gap
                piece, w = chip(item, x, y, t["chip_bg"], t["chip_fg"], t["chip_line"], logo=logo)
            o.append(piece)
            x += w + gap
        y += h + row_gap
    return svg(W, y - row_gap, TOOLKIT_ALT, "".join(o), motion=False)


def featured(t, eyebrow, title, desc, tags, ic, role, label):
    W, c = 880, t[role]
    lines = wrap(desc, 17, "regular", 640)
    H = 222 + (len(lines) - 1) * 25  # a second line of description makes the card taller
    o = [f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="40"/></clipPath></defs>'
         f'<rect width="{W}" height="{H}" rx="40" fill="{c["bg"]}"/>',
         f'<g clip-path="url(#c)">{cookie(W - 30, 6, 300, c["deco"], cls="slow")}</g>',
         cookie(107, H / 2, 150, c["shape"]),
         f'<g transform="translate(107 {H / 2})"><g class="pop">{icon(ic, -28, -28, 56, c["icon"])}</g></g>',
         text(eyebrow.upper(), 206, 50, 14, "bold", c["sub"], track=0.08),
         text(title, 204, 94, 38, "display", c["fg"], track=-0.01)]
    for i, line in enumerate(lines):
        o.append(text(line, 206, 126 + i * 25, 17, "regular", c["sub"]))
    y = 126 + (len(lines) - 1) * 25 + 20
    bw = FACES["bold"].width(label, 16) + 24 + 20 + 10 + 24
    o.append(f'<rect x="206" y="{y}" width="{bw:.1f}" height="46" rx="23" fill="{c["btn_bg"]}"/>')
    o.append(icon("arrow", 230, y + 13, 20, c["btn_fg"], 2.4))
    o.append(text(label, 260, y + 28.8, 16, "bold", c["btn_fg"]))
    x = 206 + bw + 10
    for tag in tags:
        piece, w = chip(tag, x, y + 5, c["chip_bg"], c["chip_fg"])
        o.append(piece)
        x += w + 10
    return svg(W, H, f"{title}. {desc} Built with {', '.join(tags)}.", "".join(o))


def too_long(title):
    sys.exit(f"{title}: the description is too long for a card with {PER_ROW} in a row. Shorten it, or add a shorter readme_short.")


def card(t, title, desc, tags, ic, role):
    return (wide_card if PER_ROW == 2 else tall_card)(t[role], title, desc, tags, ic)


def wide_card(c, title, desc, tags, ic):
    """Two in a row: the icon sits beside the title."""
    W, H, tags = 432, 204, " · ".join(tags)
    o = [f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="32"/></clipPath></defs>'
         f'<rect width="{W}" height="{H}" rx="32" fill="{c["bg"]}"/>',
         (f'<g clip-path="url(#c)">{cookie(W - 6, H + 2, 170, c["deco"], cls="slow")}</g>'
          f'<circle cx="{W - 44}" cy="52" r="18" fill="{c["deco"]}"/>' + icon("arrow", W - 53, 43, 18, c["fg"], 2.2)),
         cookie(52, 52, 70, c["ibg"]),
         f'<g transform="translate(52 52)"><g class="pop">{icon(ic, -13, -13, 26, c["ifg"])}</g></g>',
         text(title, 92, 60, fit(title, 23, "bold", W - 92 - 70), "bold", c["fg"])]
    lines = wrap(desc, 15.5, "regular", 350)
    if len(lines) > 3:
        too_long(title)
    for i, line in enumerate(lines):
        o.append(text(line, 26, 110 + i * 23, 15.5, "regular", c["sub"]))
    o.append(text(tags, 26, H - 26, 14, "bold", c["fg"]))
    return svg(W, H, f"{title}. {desc} {tags}.", "".join(o))


# width, height, side padding, title size, text size, line height, most lines, tag size: drawn close to the size shown
TALL = {3: (288, 252, 22, 21, 15, 21, 3, 13.5), 4: (212, 252, 18, 17.5, 13.5, 18.5, 4, 12)}


def tall_card(c, title, desc, tags, ic):
    """Three or four in a row: the icon sits above the title."""
    W, H, pad, ts, ds, lh, most, gs = TALL[PER_ROW]
    k = pad + 32
    o = [f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="30"/></clipPath></defs>'
         f'<rect width="{W}" height="{H}" rx="30" fill="{c["bg"]}"/>'
         f'<g clip-path="url(#c)">{cookie(W - 4, H + 4, 130 if PER_ROW == 3 else 104, c["deco"], cls="slow")}</g>'
         f'<circle cx="{W - pad - 18}" cy="42" r="18" fill="{c["deco"]}"/>' + icon("arrow", W - pad - 27, 33, 18, c["fg"], 2.2),
         cookie(k, 54, 68, c["ibg"]),
         f'<g transform="translate({k} 54)"><g class="pop">{icon(ic, -13, -13, 26, c["ifg"])}</g></g>',
         text(title, pad, 122, fit(title, ts, "bold", W - 2 * pad), "bold", c["fg"])]
    lines = wrap(desc, ds, "regular", W - 2 * pad)
    if len(lines) > most:
        too_long(title)
    for i, line in enumerate(lines):
        o.append(text(line, pad, 122 + ts * .3 + lh + i * lh, ds, "regular", c["sub"]))
    tags = " · ".join(tags)
    o.append(text(tags, pad, H - 22, fit(tags, gs, "bold", W - 2 * pad), "bold", c["fg"]))
    return svg(W, H, f"{title}. {desc} {tags}.", "".join(o))


def sparkle(cx, cy, k, color, delay=0.0):
    """A four-point Material sparkle that twinkles in place."""
    d = "M0-12C2-3 3-2 12 0 3 2 2 3 0 12-2 3-3 2-12 0-3-2-2-3 0-12Z"
    return (f'<g transform="translate({cx} {cy}) scale({k})"><path class="twinkle" style="animation-delay:{delay}s" '
            f'fill="{color}" d="{d}"/></g>')


def heading(t, title):
    """A section heading in the display face, so headings match the cards."""
    w = 46 + FACES["display"].width(title, 30, -0.01)
    o = cookie(16, 22, 32, t["head_mark"]) + text(title, 42, 33, 30, "display", t["head_fg"], track=-0.01)
    return svg(round(w + 2), 44, title, o)


def button(t, label, ic, style):
    bg, fg, line = t[style]
    h = 56
    w = 30 + 20 + 10 + FACES["bold"].width(label, 18) + 30
    stroke = f' stroke="{line}" stroke-width="2"' if line else ""
    o = [f'<rect x="1" y="1" width="{w - 2:.1f}" height="{h - 2}" rx="27" fill="{bg}"{stroke}/>',
         icon(ic, 30, 18, 20, fg, 2.2),
         text(label, 60, 34.6, 18, "bold", fg)]
    return svg(round(w), h, label, "".join(o), motion=False)


# ───────────────────────────── content ─────────────────────────────


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def short(p):
    return p.get("readme_short") or p["short"]


def link(p):
    """Where a card goes: the first link of the project, unless readme_link says otherwise."""
    return p.get("readme_link") or p["links"][0]["url"]


FEATURED = [p for p in P["projects"] if p.get("featured")]
CARDS = [p for p in P["projects"] if not p.get("featured")]


def buttons():
    """Name, label, icon, link. Styles alternate filled and tonal along the row."""
    row = [("btn-email", "Email me", "mail", "mailto:" + P["email"]), ("btn-portfolio", "Portfolio", "site", P["site_url"])]
    row += [("btn-" + slug(s["label"]), s["label"], s["icon"], s["url"]) for s in P["socials"]]
    row.append(("btn-follow", "Follow on GitHub", "follow", f"https://github.com/{USER}?tab=followers"))
    return [(*b, "tonal" if i % 2 else "filled") for i, b in enumerate(row)]


def sections():
    return ["Toolkit", "Projects"] + (["Contributions"] if P["readme"].get("snake") else []) + ["Get in touch"]


def pictures(t):
    files = {"hero": hero(t), "toolkit": toolkit(t)}
    for p, role in zip(FEATURED, ("crim", "plum")):
        files["feature-" + slug(p["id"])] = featured(t, p["eyebrow"], p["title"], short(p), p["tags"], p["icon"], role, p["links"][0]["label"])
    for i, p in enumerate(CARDS):
        files["card-" + slug(p["id"])] = card(t, p["title"], short(p), p["tags"], p["icon"], "amber" if sum(divmod(i, PER_ROW)) % 2 else "rose")
    for name, label, ic, _, style in buttons():
        files[name] = button(t, label, ic, style)
    for title in sections():
        files["head-" + slug(title)] = heading(t, title)
    return files


def pic(name, alt, size):
    """One picture that follows the reader's GitHub theme. size is a width or height attribute."""
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/dark/{name}.svg" />'
            f'<img src="./assets/light/{name}.svg" alt="{E(alt)}" {size} /></picture>')


def markdown():
    h2 = lambda title: "<h2>" + pic("head-" + slug(title), title, 'height="36"') + "</h2>"
    out = ["<!-- Built with Portfolio-Maker (github-readme/build.py). Edit profile.json there, then build again. -->", "",
           pic("hero", ALT, 'width="100%"'), "", P["person"]["readme_intro"], "",
           h2("Toolkit"), "", pic("toolkit", TOOLKIT_ALT, 'width="100%"'), "", h2("Projects"), ""]
    for p in FEATURED:
        out += [f'<a href="{E(link(p))}">' + pic("feature-" + slug(p["id"]), f'{p["title"]}: {short(p)}', 'width="100%"') + "</a>", ""]
    out.append('<p align="center">')
    # Widths in pixels: a full row on a computer, and fewer, still readable, cards per row on a phone.
    size = {2: 'width="49%"', 3: 'width="272"', 4: 'width="203"'}[PER_ROW]
    out += [f'  <a href="{E(link(p))}">' + pic("card-" + slug(p["id"]), f'{p["title"]}: {short(p)}', size) + "</a>" for p in CARDS]
    out += ["</p>", ""]
    if P["readme"].get("snake"):
        raw = f"https://raw.githubusercontent.com/{USER}/{USER}/output/snake-"
        out += [h2("Contributions"), "", f'<picture><source media="(prefers-color-scheme: dark)" srcset="{raw}dark.svg" />'
                f'<img src="{raw}light.svg" alt="Animation of a snake eating my GitHub contribution graph" width="100%" /></picture>', ""]
    out += [h2("Get in touch"), "", "<p>"]
    out += [f'  <a href="{E(href)}">' + pic(name, label, 'height="48"') + "</a>" for name, label, _, href, _ in buttons()]
    return "\n".join(out + ["</p>", ""])


def workflow():
    """The GitHub Action that redraws the contribution snake every day, in the theme's colours."""
    row = lambda k: f"color_snake={THEME['snake'][k]['snake']}&color_dots={','.join(THEME['snake'][k]['dots'])}"
    return load_text("snake.yml").replace("@@LIGHT@@", row("light")).replace("@@DARK@@", row("dark"))


def load_text(name):
    with open(os.path.join(ROOT, "github-readme", name), encoding="utf-8") as fh:
        return fh.read()


def preview(md, mode, folder):
    """A page that looks roughly like GitHub in one theme, for checking before publishing."""
    bg, fg = {"light": ("#ffffff", "#1f2328"), "dark": ("#0d1117", "#f0f6fc")}[mode]
    b = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', md)
    b = re.sub(r"<source[^>]+/>", "", b) if mode == "light" else re.sub(r'<source media="[^"]+" srcset="([^"]+)" /><img src="[^"]+"', r'<img src="\1"', b)
    write(os.path.join(folder, f"preview-{mode}.html"),
          f'<!DOCTYPE html><meta charset="utf-8"><title>README preview, {mode}</title><style>a{{color:{fg}}}h2{{border-bottom:1px solid #8884;padding-bottom:.3em}}</style>'
          f'<body style="margin:0;background:{bg};color:{fg};font:16px/1.5 -apple-system,Segoe UI,sans-serif"><div style="max-width:846px;margin:0 auto;padding:32px">{b}</div>')


def main():
    ap = argparse.ArgumentParser(description="Builds the GitHub profile README and its pictures.")
    ap.add_argument("--out", default=os.path.join(ROOT, "dist", "github-readme"), help="folder to write to (default: dist/github-readme)")
    ap.add_argument("--font", help="path to GoogleSansFlex.ttf, instead of downloading it")
    a = ap.parse_args()
    font = a.font or get_font()
    for key, wght, opsz in [("regular", 400, 18), ("semi", 600, 18), ("bold", 700, 20), ("display", 800, 48)]:
        FACES[key] = Face(font, wght, opsz)
    for mode in ("light", "dark"):
        folder = os.path.join(a.out, "assets", mode)
        files = pictures(palette(mode))
        if os.path.isdir(folder):  # drop pictures of projects that are no longer in the profile
            for f in os.listdir(folder):
                if f.endswith(".svg") and f[:-4] not in files:
                    os.remove(os.path.join(folder, f))
        for name, data in files.items():
            write(os.path.join(folder, name + ".svg"), data)
        print(f"{mode}: {len(files)} pictures, {sum(map(len, files.values())) // 1024} KB")
    md = markdown()
    write(os.path.join(a.out, "README.md"), md)
    if P["readme"].get("snake"):
        write(os.path.join(a.out, ".github", "workflows", "snake.yml"), workflow())
    for mode in ("light", "dark"):
        preview(md, mode, a.out)
    print(os.path.join(a.out, "README.md"))


if __name__ == "__main__":
    main()
