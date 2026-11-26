#!/usr/bin/env python3
"""Build the static site from src/*.md. Usage:  CONTACT_EMAIL=you@example.com python3 build.py  (email optional)."""
import os, pathlib, html, markdown
ROOT = pathlib.Path(__file__).parent
BASE = "https://ravigupta112.github.io/brakely-site"
ISSUES = "https://github.com/ravigupta112/brakely-site/issues"
email = os.environ.get("CONTACT_EMAIL", "").strip()
contact = (f'<a href="mailto:{html.escape(email)}">{html.escape(email)}</a>' if email
           else f'open an issue at <a href="{ISSUES}">{ISSUES}</a> (public; do not post personal details)')
SHELL = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><link rel="stylesheet" href="{root}style.css"></head>
<body><header><div class="in"><a href="{root}">Brakely</a><nav><a href="{root}privacy/">Privacy</a><a href="{root}account-deletion/">Delete data</a></nav></div></header>
<main>{body}</main><footer>Brakely &middot; published by Ravi Gupta, India &middot; Last updated 27 November 2026</footer></body></html>"""
def page(path, title, desc, body, depth):
    out = ROOT / path; out.parent.mkdir(parents=True, exist_ok=True)
    url = BASE + "/" + path.replace("index.html", "")
    out.write_text(SHELL.format(title=title, desc=desc, body=body, url=url, root="../" * depth), encoding="utf-8")
def md(name):
    t = (ROOT / "src" / name).read_text(encoding="utf-8").replace("{{CONTACT}}", contact)
    lines = t.split("\n")
    # drop the "hosted at / keep in sync" maintainer note (an italic line mentioning Play or the repo)
    lines = [l for l in lines if not (l.startswith("_") and ("hosted at" in l.lower() or "Hosted at" in l or "Keep it in sync" in l))]
    lines = [l for l in lines if not l.startswith("<!--")]
    return markdown.markdown("\n".join(lines), extensions=["extra", "sane_lists"])
page("privacy/index.html", "Brakely Privacy Policy", "Brakely keeps your data on your phone. No login, no ads, no data collection.", md("PRIVACY_POLICY.md"), 1)
page("account-deletion/index.html", "Delete your Brakely data", "Brakely has no accounts. Delete all your data in the app with one tap.", md("ACCOUNT_DELETION.md"), 1)
index = f"""<h1>Brakely</h1><p>Take back your attention from endless short-form video, gently. Brakely counts the reels you scroll, shows kind alerts at your own limits, and nudges small wellness breaks. Everything stays on your phone.</p>
<div class="card"><p><strong>No login. No ads. No data collection.</strong> Your stats never leave your device.</p></div>
<p><a class="btn" href="privacy/">Privacy policy</a><a class="btn" href="account-deletion/">Delete your data</a></p>
<p>Contact: {contact}</p>"""
page("index.html", "Brakely", "Brakely: reel and screen-time limits that stay on your phone.", index, 0)
(ROOT / ".nojekyll").write_text("")
print("built")
