#!/usr/bin/env python3
"""Builds the portfolio website as one self-contained index.html.

    python3 website/build.py              writes dist/website/index.html
    python3 website/build.py --out DIR    writes DIR/index.html

Needs Python 3.9 or newer and nothing else. The words come from profile.json, the colours from
theme.json and the pictures from assets/. Styles are in website/style.css, behaviour in
website/script.js. Read website/GUIDE.md before changing the layout.
"""
import argparse
import datetime
import html
import json
import math
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "shared"))
from common import ROOT, data_uri, icons, profile, read, theme, write  # noqa: E402

E = html.escape
P, THEME, ICONS = profile(), theme(), icons()
ME, EMAIL, SITE, USER = P["person"], P["email"], P["site_url"], P["github_user"]
GITHUB = f"https://github.com/{USER}"

# ───────────────────────────── pieces ─────────────────────────────

COOKIE = ('<circle r="40"/><circle r="40" fill="none" stroke-width="16" stroke-dasharray="0 20.944" stroke-linecap="round"/>')


def sprite():
    """Every icon once, as a symbol. The page then refers to them with <use>."""
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    syms += f'<symbol id="ck" viewBox="-50 -50 100 100"><g fill="currentColor" stroke="currentColor">{COOKIE}</g></symbol>'
    syms += '<symbol id="spark" viewBox="-12 -12 24 24"><path fill="currentColor" stroke="none" d="M0-12C2-3 3-2 12 0 3 2 2 3 0 12-2 3-3 2-12 0-3-2-2-3 0-12Z"/></symbol>'
    return f'<svg aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">{syms}</svg>'


def ic(name, cls="i"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def cookie(cls=""):
    return f'<svg class="cookie {cls}" aria-hidden="true"><use href="#ck"/></svg>'


def spark(cls):
    return f'<svg class="spark {cls}" aria-hidden="true"><use href="#spark"/></svg>'


def _frame(t, n=96):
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


FRAME_STEPS = 36


def avatar():
    """The portrait sits in a frame that keeps changing shape. A gold layer and a plum layer share that shape and
    rock gently behind the photo, which stays upright. The outline is written once and reused for all three."""
    frames = [_frame(k / FRAME_STEPS) for k in range(FRAME_STEPS)]
    morph = f'<animate attributeName="d" dur="20s" repeatCount="indefinite" values="{";".join(frames + frames[:1])}"/>'
    return (f'<div class="avatar"><svg class="ph" viewBox="-53 -53 106 106" role="img" aria-label="Portrait of {E(ME["name"])}">'
            f'<defs><path id="frp" d="{frames[0]}">{morph}</path><clipPath id="ckm"><use href="#frp"/></clipPath></defs>'
            '<g class="fr-plum"><use href="#frp" transform="scale(1.1)"/></g><g class="fr-gold"><use href="#frp" transform="scale(1.1)"/></g>'
            f'<g clip-path="url(#ckm)"><image href="{data_uri("assets", P["images"]["portrait"])}" x="-46" y="-46" width="92" height="92" '
            'preserveAspectRatio="xMidYMid slice"/></g></svg></div>')


def badge(icon):
    return f'<span class="badge">{cookie("spin")}<span class="pop">{ic(icon)}</span></span>'


def head(title, hid):
    return f'<div class="label" id="{hid}"><h2 class="h2 rv">{cookie("spin")}<span>{title}</span></h2></div>'


def role_of(n):
    """Small cards alternate rose and amber so that neighbours in the grid differ."""
    return "rose" if n % 4 in (0, 3) else "amber"


def split():
    """The featured projects (two big cards) and the rest (the grid), in profile order."""
    return [p for p in P["projects"] if p.get("featured")], [p for p in P["projects"] if not p.get("featured")]


def fcards():
    o = []
    for p, role in zip(split()[0], ("crim", "plum")):
        link = p["links"][0]
        st = "".join(f"<li><b>{E(x['value'])}</b><span>{E(x['label'])}</span></li>" for x in p.get("stats", []))
        mark = (f'<span class="fbadge"><img src="{data_uri("assets", p["app_icon"])}" alt="" width="192" height="192"></span>'
                if p.get("app_icon") else f'<span class="fbadge">{badge(p["icon"])}</span>')
        o.append(
            f'<article class="fcard r-{role} rv">{cookie("deco slow")}{mark}'
            f'<div class="fbody"><span class="eyebrow">{E(p["eyebrow"])}</span><h3>{E(p["title"])}</h3><p>{E(p["short"])}</p>'
            + (f'<ul class="fstats">{st}</ul>' if st else "")
            + f'<div class="frow"><a class="btn onfill" href="{E(link["url"])}" target="_blank" rel="noopener">{ic(link["icon"])}{E(link["label"])}</a>'
            f'<button class="btn ghost" type="button" data-case="{E(p["id"])}">Case study{ic("arrow")}</button></div>'
            '<div class="frow chipsrow">' + "".join(f'<span class="chip">{E(c)}</span>' for c in p["tags"]) + "</div></div></article>")
    return '<div class="fcards">' + "".join(o) + "</div>"


def pcards():
    o = []
    for n, p in enumerate(split()[1]):
        o.append(f'<button type="button" class="pcard r-{role_of(n)} rv" data-cat="{E(p["category"])}" data-case="{E(p["id"])}" aria-haspopup="dialog">'
                 f'{badge(p["icon"])}<h3>{E(p["title"])}</h3><p>{E(p["short"])}</p><span class="tags">{E(" · ".join(p["tags"]))}</span>'
                 f'<span class="go">{ic("arrow")}</span>{cookie("deco slow")}</button>')
    return '<div class="pgrid">' + "".join(o) + "</div>"


def filters():
    return ('<div class="label sub"><div class="filters rv" role="group" aria-label="Filter projects">'
            + "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in
                      [("all", "All")] + [(c["key"], E(c["label"])) for c in P["categories"] if any(p["category"] == c["key"] for p in split()[1])])
            + "</div></div>")


def stats():
    return '<div class="stats">' + "".join(
        f'<div class="stat s{i} rv"><b>{E(s["value"])}<small>{E(s["unit"])}</small></b><span>{E(s["label"])}</span></div>'
        for i, s in enumerate(P["stats"])) + "</div>"


def services():
    o, items = [], P["services"]
    left = len(items) % 3  # the last row fills the width: 1 left over is full, 2 are half each
    for n, s in enumerate(items):
        wide = " full" if left == 1 and n == len(items) - 1 else " wide" if left == 2 and n >= len(items) - 2 else ""
        o.append(f'<article class="svc{wide} rv">{badge(s["icon"])}<h3>{E(s["title"])}</h3><p>{E(s["text"])}</p><ul class="ticks">'
                 + "".join(f"<li>{ic('check')}<span>{E(x)}</span></li>" for x in s["points"]) + '</ul><div class="chips">'
                 + "".join(f'<span class="chip">{E(c)}</span>' for c in s["tags"])
                 + f'<a class="quote" href="#contact" data-quote="{E(s["form_value"])}">Get a quote{ic("arrow")}</a></div></article>')
    return '<div class="svcs">' + "".join(o) + "</div>"


def steps():
    return '<div class="steps">' + "".join(
        f'<div class="step rv"><span class="snum">{cookie("spin")}<b>{n + 1}</b></span><h3>{E(s["title"])}</h3><p>{E(s["text"])}</p></div>'
        for n, s in enumerate(P["steps"])) + "</div>"


def toolkit():
    return '<div class="t t-kit rv">' + "".join(
        f'<div class="kit"><h3>{E(k["group"])}</h3><div class="chips">' + "".join(f'<span class="chip">{E(x)}</span>' for x in k["items"]) + "</div></div>"
        for k in P["toolkit"]) + "</div>"


def contact():
    picks = "".join(f'<label class="pick"><input type="radio" name="project" value="{E(v)}"><span>{E(v)}</span></label>'
                    for v in [s["form_value"] for s in P["services"]] + ["Something else"])
    socials = "".join(f'<a class="btn tonal" href="{E(s["url"])}" target="_blank" rel="noopener">{ic(s["icon"])}{E(s["label"])}</a>' for s in P["socials"])
    return f"""<div class="t t-contact rv">{cookie("deco slow")}<h2>{E(P["contact"]["heading"])}</h2>
<p>{E(P["contact"]["text"])}</p>
<div class="mailrow"><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><button class="copy" type="button" id="copy-mail" aria-label="Copy email address">{ic("copy")}</button></div>
<div class="cbtns"><a class="btn filled" href="{GITHUB}" target="_blank" rel="noopener">{ic("github")}GitHub</a>
{socials}</div>
<ul class="meta"><li>{ic("clock")}<span>It is <b id="local-time">daytime</b> in {E(ME["city"])}</span></li>
<li>{ic("briefcase")}<span>{E(ME["open_to"])}</span></li>
<li>{ic("lang")}<span>{E(ME["languages"])}</span></li></ul></div>
<div class="t t-form rv"><form id="contact-form" novalidate>
<h3>Send a message</h3><p class="hint">Fill this in and it lands straight in my inbox.</p>
<div class="two"><div class="field"><input id="f-name" name="name" type="text" placeholder=" " required maxlength="80" autocomplete="name"><label for="f-name">Your name</label></div>
<div class="field"><input id="f-email" name="email" type="email" placeholder=" " required maxlength="120" autocomplete="email"><label for="f-email">Your email</label></div></div>
<fieldset><legend>What do you need?</legend><div class="picks">{picks}</div></fieldset>
<div class="field"><textarea id="f-msg" name="message" placeholder=" " required maxlength="2000" rows="5"></textarea><label for="f-msg">Tell me about your project</label><span class="count" id="f-count">0 / 2000</span></div>
<label class="honey" aria-hidden="true">Leave this empty <input name="_honey" tabindex="-1" autocomplete="off"></label>
<div class="msg" id="form-msg" role="alert" hidden></div>
<div class="send"><span class="hint">Prefer email? Write to <a href="mailto:{EMAIL}">{EMAIL}</a></span>
<button class="btn filled" id="f-submit" type="submit">{ic("send")}<span class="lbl">Send message</span></button></div></form>
<div class="success" id="form-success" hidden><span class="snum big">{cookie("spin")}<b>{ic("check")}</b></span><h3>Message sent!</h3>
<p id="success-text">Thanks for reaching out. I'll get back to you soon.</p><button class="btn tonal" type="button" id="send-another">Send another message</button></div></div>"""


def cases_json():
    feat, rest = split()
    roles = [(p, r) for p, r in zip(feat, ("crim", "plum"))] + [(p, role_of(n)) for n, p in enumerate(rest)]
    out = {p["id"]: dict(role=r, icon=p["icon"], app=data_uri("assets", p["app_icon"]) if p.get("app_icon") else "",
                         title=p["title"], kicker=p["kicker"], tagline=p["tagline"], overview=p["overview"], highlights=p["highlights"],
                         stack=p["stack"], links=[[x["label"], x["url"], x["icon"]] for x in p["links"]]) for p, r in roles}
    return json.dumps(out, ensure_ascii=False).replace("</", "<\\/")


def noscript():
    items = "".join(f'<li><a href="{E(p["links"][-1]["url"])}">{E(p["title"])}</a>: {E(p["short"])}</li>' for p in split()[1])
    return f'<noscript><ul class="t nolist">{items}</ul></noscript>'


RAILPEEK = f'<button class="rpeek" type="button" aria-label="Show the navigation">{ic("chev")}</button>'
RAILTOG = (f'<button class="rtog" type="button" aria-expanded="true" aria-label="Hide the navigation">'
           f'{ic("rail-hide", "i hide")}{ic("rail-show", "i show")}</button>')
TOGGLE = f'<button class="tgl" type="button" aria-label="Switch light and dark theme">{ic("sun", "i sun")}{ic("moon", "i moon")}</button>'

def page():
    nav = [("home", "Home", "#top"), ("grid", "Work", "#work"), ("user", "About", "#about"), ("tool", "Services", "#services"), ("send", "Contact", "#contact")]
    tokens = lambda t: "".join(f"--{k}:{v};" for k, v in THEME[t].items())
    css = read("website", "style.css")
    css = css.replace("@@FONT@@", data_uri("website", "fonts", "GoogleSansFlex-subset.woff2")).replace("@@OUTFIT@@", data_uri("website", "fonts", "Outfit-subset.woff2"))
    css = css.replace("@@SIG@@", data_uri("assets", P["images"]["signature"]) if P["images"].get("signature") else "").replace("@@LIGHT@@", tokens("light")).replace("@@DARK@@", tokens("dark"))
    title = f'{ME["name"]} · {ME["role"]}'
    letter = P["images"]["logo_letter"]
    logo = '<span class="sig"></span>' if P["images"].get("signature") else f"<b>{E(letter)}</b>"
    main, ink = THEME["light"]["primary"], THEME["light"]["on-primary"]
    favicon = "data:image/svg+xml," + quote(
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='-50 -50 100 100'><g fill='{main}' stroke='{main}'>{COOKIE}</g>".replace('"', "'")
        + f"<text y='17' text-anchor='middle' font-family='system-ui,sans-serif' font-weight='800' font-size='48' fill='{ink}'>{E(letter)}</text></svg>", safe="/:='")
    image = f"https://github.com/{USER}.png"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": ME["name"], "url": SITE, "jobTitle": ME["role"],
                     "email": "mailto:" + EMAIL, "image": image, "sameAs": [GITHUB] + [x["url"] for x in P["socials"]],
                     "knowsAbout": [x for k in P["toolkit"] for x in k["items"]]}, ensure_ascii=False).replace("</", "<\\/")
    cfg = json.dumps({"email": EMAIL, "formUrl": P["contact"].get("form_url", ""), "formsubmit": bool(P["contact"].get("formsubmit_fallback")),
                      "timezone": ME["timezone"], "demo": bool(P.get("sample"))}).replace("</", "<\\/")
    foot = "".join(f'<a href="{E(x["url"])}">{E(x["label"])}</a>' for x in P["socials"])
    rules = "".join(f"<li>{ic('check')}<span><b>{E(a)}</b><span>{E(b)}</span></span></li>" for a, b in [(r["title"], r["text"]) for r in P["principles"]])
    return f"""<!DOCTYPE html>
<!-- Generated by website/build.py in Portfolio-Maker. Edit profile.json there, then build again. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(ME["seo_description"])}">
<meta name="author" content="{E(ME["name"])}">
<meta name="theme-color" content="{THEME["light"]["hero"]}" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="{THEME["dark"]["bg"]}" media="(prefers-color-scheme: dark)">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(ME["name"])}">
<meta property="og:url" content="{SITE}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(ME["seo_description"])}">
<meta property="og:image" content="{image}">
<meta property="og:image:alt" content="Portrait of {E(ME["name"])}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{favicon}">
<script type="application/ld+json">{ld}</script>
<script>(function(){{var d=document.documentElement;d.classList.add('js');try{{var t=localStorage.getItem('pf-theme');if(t==='light'||t==='dark')d.dataset.theme=t;if(localStorage.getItem('pf-rail')==='off')d.classList.add('rail-off')}}catch(e){{}}setTimeout(function(){{if(!window.__pfOK)d.classList.remove('js')}},4000)}})();</script>
<style>{css}</style>
</head>
<body>
{sprite()}
<a class="skip" href="#work">Skip to projects</a>
<aside class="rail" aria-label="Sections"><a class="logo" href="#top" aria-label="{E(ME["short_name"])}: back to top"><svg class="cookie" viewBox="-45 -45 90 90" aria-hidden="true"><g class="fr-gold"><use href="#frp" transform="scale(1.1)"/></g><use class="fr-main" href="#frp"/></svg>{logo}</a>
{"".join(f'<a class="n" href="{h}"><span>{ic(icn)}</span>{l}</a>' for icn, l, h in nav)}{RAILTOG}{TOGGLE}{RAILPEEK}</aside>
<main id="top">
<div class="t t-intro">{spark("k1")}{spark("k2")}<span class="place">{ic("pin")}{E(ME["place"])}</span><h1>{"<br>".join(E(x) for x in ME["name_lines"])}</h1>
<p class="sub">{E(ME["tagline"])}</p>
<div class="cta"><a class="btn filled" href="#contact">{ic("send")}Start a project</a><a class="btn outline" href="#work">See my work</a></div></div>
<div class="t t-photo"><span class="pill float"></span><span class="blob morph"></span>{avatar()}</div>
<div class="t t-avail rv"><i class="pop"></i><b>{E(ME["availability"])}</b></div>
<div class="t t-loc rv">{ic("pin")}<div><b>{E(ME["city"])}</b><br><small>{E(ME["place_note"])}</small></div></div>
{stats()}
{head("Projects", "work")}
{fcards()}
{filters()}
{pcards()}
{noscript()}
{head("About", "about")}
<div class="t t-about rv">{"".join(f"<p>{E(p)}</p>" for p in P["about"])}</div>
<div class="t t-rules rv"><h3>How I build</h3><ul>{rules}</ul></div>
{toolkit()}
{head("Services", "services")}
{services()}
{head("Process", "process")}
{steps()}
{head("Contact", "contact")}
{contact()}
<footer class="foot"><span>© {datetime.date.today().year} {E(ME["name"])} · Built as a single HTML file</span>
<nav aria-label="Footer"><a href="#work">Work</a><a href="#about">About</a><a href="#services">Services</a><a href="{GITHUB}">GitHub</a>{foot}<a href="mailto:{EMAIL}">Email</a></nav></footer>
</main>
<dialog id="case" aria-labelledby="m-title"><div class="m-head" id="m-head">{cookie("deco slow")}<span class="m-icon" id="m-icon"></span>
<div><span class="eyebrow" id="m-kicker"></span><h3 id="m-title"></h3><p id="m-tag"></p></div>
<button class="m-close" id="m-close" type="button" aria-label="Close">{ic("close")}</button></div>
<div class="m-body"><p class="ov" id="m-ov"></p><div><h4>Highlights</h4><ul class="ticks" id="m-hi"></ul></div>
<div><h4>Built with</h4><div class="chips" id="m-stack"></div></div><div class="m-links" id="m-links"></div></div></dialog>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script type="application/json" id="cases">{cases_json()}</script>
<script>{read("website", "script.js").replace("@@CFG@@", cfg)}</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Builds the portfolio site as one self-contained index.html.")
    ap.add_argument("--out", default=os.path.join(ROOT, "dist", "website"), help="folder to write index.html to (default: dist/website)")
    doc = page()
    path = os.path.join(ap.parse_args().out, "index.html")
    write(path, doc)
    print(path, len(doc.encode()) // 1024, "KB")


if __name__ == "__main__":
    main()
