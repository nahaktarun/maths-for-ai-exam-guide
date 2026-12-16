#!/usr/bin/env python3
"""Assemble index.html from src/*.html. Each <h3 class="topic"> block becomes a
<section class="tp" id="..."> so the sidebar can list it and track it as done."""
import re, glob, os
here = os.path.dirname(os.path.abspath(__file__))
out = []
for f in sorted(glob.glob(os.path.join(here, "src", "*.html"))):
    s = open(f, encoding="utf-8").read()
    s = re.sub(r'<div class="bar">.*?</div>\n', "", s)
    m = re.search(r'<section class="view" id="([^"]+)">', s)
    if m and m.group(1) != "start":
        vid = m.group(1)
        head, *parts = re.split(r'(?=<h3 class="topic">)', s)
        body = ""
        for p in parts:
            title = re.search(r'<h3 class="topic">(.*?)</h3>', p).group(1)
            slug = vid + "-" + re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            end = p.rfind("</section>") if p is parts[-1] else len(p)
            body += '<section class="tp" id="%s">\n%s</section>\n%s' % (slug, p[:end], p[end:])
        s = head + body
    out.append(s)
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write("".join(out))
