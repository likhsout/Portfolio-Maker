"""Shared by both generators: loads the profile, the theme and the icons."""
import base64
import json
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
