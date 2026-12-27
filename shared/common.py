"""Shared by both generators: loads the profile, the theme and the icons."""
import base64
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIME = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".svg": "image/svg+xml", ".woff2": "font/woff2"}


def load(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return json.load(fh)


def profile():
    return load("profile.json")


def theme():
    return load("theme.json")


def icons():
    """24 x 24 stroke icons, keyed by name."""
    return load("shared", "icons.json")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


def data_uri(*parts):
    path = os.path.join(ROOT, *parts)
    with open(path, "rb") as fh:
        return f"data:{MIME[os.path.splitext(path)[1].lower()]};base64," + base64.b64encode(fh.read()).decode()


def write(path, text):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


PER_ROW = (2, 3, 4)


def per_row(p, part):
    """How many small project cards sit side by side. part is "website" or "readme"."""
    n = p.get(part, {}).get("cards_per_row", 3)
    if n not in PER_ROW:
        raise SystemExit(f"{part}.cards_per_row: use 2, 3 or 4, not {n!r}")
    return n


def frame(t, n=96):
    """The frame outline at time t (0 to 1). Two waves around a circle, a 4-lobed and an 8-lobed one, swell and
    fade smoothly, so the outline flows from clover to flower to circle to rounded square and back without stopping."""
    a4 = .085 * math.cos(2 * math.pi * t)
    a8 = .045 * math.sin(4 * math.pi * t)
    pts = []
    for k in range(n):
        th = 2 * math.pi * k / n
        r = 40 * (1 + a4 * math.cos(4 * th) + a8 * math.cos(8 * th))
        pts.append(f"{r * math.sin(th):.1f} {-r * math.cos(th):.1f}")
    return "M" + "L".join(pts) + "Z"
