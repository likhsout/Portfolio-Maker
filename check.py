#!/usr/bin/env python3
"""Checks profile.json and theme.json before you build or publish.

    python3 check.py            shape, lengths, icons, files and colour contrast
    python3 check.py --publish  also fails on leftover sample values
    python3 check.py --links    also opens every link (needs the internet)

Exits with 1 when something must be fixed. Warnings do not fail the check.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from common import MIME, PER_ROW, ROOT, icons, profile, theme  # noqa: E402

errors, warnings = [], []
SAMPLE = re.compile(r"your-username|example\.com|alex rivera", re.I)


def need(ok, message):
    if not ok:
        errors.append(message)
    return ok


def keys(obj, names, where):
    return all([need(k in obj, f"{where}: missing \"{k}\"") for k in names])


def walk(v, path=""):
    """Every string in the profile with its path."""
    if isinstance(v, dict):
        for k, x in v.items():
            yield from walk(x, f"{path}.{k}" if path else k)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from walk(x, f"{path}[{i}]")
    elif isinstance(v, str):
        yield path, v


def check_profile(p):
    known = icons()
    if not keys(p, ["person", "github_user", "email", "site_url", "socials", "images", "readme", "stats", "about", "principles",
                    "toolkit", "services", "steps", "contact", "categories", "projects"], "profile"):
        return
    keys(p["person"], ["name", "name_lines", "short_name", "role", "place", "city", "place_note", "timezone", "tagline", "seo_description",
                       "readme_intro", "availability", "open_to", "languages"], "person")
    need(1 <= len(p["person"].get("name_lines", [])) <= 2, "person.name_lines: use one or two lines")
    need(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", p["email"]), "email: not a valid address")
    need(len(p["stats"]) == 4, "stats: the layout needs exactly 4")
    need(len(p["steps"]) == 4, "steps: the layout needs exactly 4")
    need(p["services"], "services: add at least one")
    if len(p["person"].get("tagline", "")) > 110:
        warnings.append("person.tagline: over 110 characters, it may not fit the README banner")
    try:
        from zoneinfo import ZoneInfo
        ZoneInfo(p["person"].get("timezone", ""))
    except ImportError:
        pass
    except Exception:
        errors.append("person.timezone: use an IANA name such as Europe/Lisbon")

    images = p["images"]
    need(images.get("portrait"), "images.portrait: required")
    need(images.get("logo_letter"), "images.logo_letter: required")
    files = [("images.portrait", images.get("portrait")), ("images.signature", images.get("signature"))]
    files += [(f"projects.{x.get('id')}.app_icon", x.get("app_icon")) for x in p["projects"]]
    for where, name in files:
        if name and need(os.path.splitext(name)[1].lower() in MIME, f"{where}: use webp, png, jpg or svg"):
            path = os.path.join(ROOT, "assets", name)
            if need(os.path.isfile(path), f"{where}: assets/{name} does not exist") and os.path.getsize(path) > 200_000:
                warnings.append(f"{where}: {os.path.getsize(path) // 1024} KB is embedded in the page; aim for under 100 KB")

    cats, seen = {c["key"] for c in p["categories"]}, set()
    for x in p["projects"]:
        where = f"projects.{x.get('id', '?')}"
        if not keys(x, ["id", "icon", "category", "title", "short", "tags", "kicker", "tagline", "overview", "highlights", "stack", "links"], where):
            continue
        need(re.fullmatch(r"[a-z0-9-]+", x["id"]), f"{where}: ids use lower-case letters, digits and hyphens")
        need(x["id"] not in seen, f"{where}: this id is used twice")
        seen.add(x["id"])
        need(x["category"] in cats, f"{where}: category \"{x['category']}\" is not in categories")
        need(x["links"], f"{where}: add at least one link")
        if x.get("featured"):
            need(x.get("eyebrow"), f"{where}: featured projects need an eyebrow, such as Flagship")
    feat = sum(bool(x.get("featured")) for x in p["projects"])
    rest = len(p["projects"]) - feat
    need(feat == 2, f"projects: exactly 2 must be featured, found {feat}")
    for part in ("website", "readme"):
        n = p.get(part, {}).get("cards_per_row", 3)
        if need(n in PER_ROW, f"{part}.cards_per_row: use 2, 3 or 4") and rest % n:
            even = [str(k) for k in PER_ROW if rest % k == 0]
            warnings.append(f"projects: {rest} small cards with {n} in a row leave a gap in the {part}. Add {n - rest % n} more"
                            + (f", or set {part}.cards_per_row to {' or '.join(even)}" if even else ""))
    need(p["readme"].get("banner", "flowing") in ("flowing", "scalloped"), "readme.banner: use flowing or scalloped")

    used = [(f"projects.{x.get('id')}", x.get("icon")) for x in p["projects"]] + [(f"services[{i}]", s.get("icon")) for i, s in enumerate(p["services"])]
    used += [(f"projects.{x.get('id')}.links", l.get("icon")) for x in p["projects"] for l in x.get("links", [])]
    used += [("socials", s.get("icon")) for s in p["socials"]] + [("readme.hero_icon", p["readme"].get("hero_icon"))]
    for where, name in used:
        need(name in known, f"{where}: no icon called \"{name}\" in shared/icons.json")
    for where, v in walk(p):
        if where.endswith(".url") or where in ("site_url", "contact.form_url") and v:
            need(v.startswith("https://"), f"{where}: links must start with https://")


def luminance(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * r + .7152 * g + .0722 * b


def check_theme(t):
    pairs = [("on", "bg"), ("on", "surface"), ("muted", "bg"), ("muted", "surface"), ("hero-fg", "hero"), ("hero-sub", "hero"),
             ("on-primary", "primary"), ("on-pc", "pc"), ("on-gold", "gold"), ("rose-fg", "rose-bg"), ("rose-sub", "rose-bg"),
             ("amber-fg", "amber-bg"), ("amber-sub", "amber-bg"), ("crim-sub", "crim-bg"), ("crim-btn-fg", "crim-btn"),
             ("plum-sub", "plum-bg"), ("plum-btn-fg", "plum-btn"), ("#FFFFFF", "crim-bg"), ("#FFFFFF", "plum-bg"),
             ("#FFFFFF", "crim-chip"), ("#FFFFFF", "plum-chip"), ("error", "bg")]
    need(set(t["light"]) == set(t["dark"]), "theme: light and dark must define the same tokens")
    for mode in ("light", "dark"):
        c = t[mode]
        for fg, bg in pairs:
            a, b = sorted((luminance(c.get(fg, fg)), luminance(c[bg])), reverse=True)
            ratio = (a + .05) / (b + .05)
            need(ratio >= 4.5, f"theme.{mode}: {fg} on {bg} has contrast {ratio:.1f}, text needs 4.5")


def check_links(p):
    urls = sorted({v for w, v in walk(p) if v.startswith("https://") and w != "contact.form_url"}
                  | set(re.findall(r"\((https://[^)]+)\)", p["person"]["readme_intro"])))

    def opens(u):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
                return u, r.status
        except urllib.error.HTTPError as e:
            return u, e.code
        except Exception as e:
            return u, type(e).__name__
    with ThreadPoolExecutor(8) as pool:
        for u, status in pool.map(opens, urls):
            if status in (404, 410) and u == p["site_url"]:
                warnings.append(f"link: {u} answers {status}; that is expected until the website is published")
            elif status in (404, 410):
                errors.append(f"link: {u} answers {status} (deleted, private or misspelled)")
            elif status != 200:
                warnings.append(f"link: {u} answers {status}; open it by hand, some sites refuse scripts")


def main():
    try:
        p, t = profile(), theme()
    except json.JSONDecodeError as e:
        sys.exit(f"ERROR  not valid JSON: {e}")
    check_profile(p)
    check_theme(t)
    if "--publish" in sys.argv:
        need(not p.get("sample"), "sample: still true. Set it to false once every value is yours")
        for where, v in walk(p):
            need(not SAMPLE.search(v), f"{where}: still the sample value \"{v[:60]}\"")
        for name in [p["images"].get("portrait")] + [x.get("app_icon") for x in p["projects"]]:
            need(name not in ("portrait.svg", "app-trailmark.svg", "app-inkwell.svg"), f"assets/{name}: still the sample picture")
    if "--links" in sys.argv and not errors:
        check_links(p)
    for m in warnings:
        print("warning", m)
    for m in errors:
        print("ERROR  ", m)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
