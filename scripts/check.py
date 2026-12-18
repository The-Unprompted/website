#!/usr/bin/env python3
"""Checks the built site: the footer's promises hold and internal links work.

    hugo && python3 scripts/check.py
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag

ROOT = Path(__file__).resolve().parent.parent / "public"
BANNED = {"script", "iframe", "form", "object", "embed", "base", "video", "audio"}
# attributes that make a browser fetch something by itself
LOADS = {"src", "srcset", "poster", "data", "background"}
errors, ids, links = [], {}, []


class Page(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.in_style = False
        ids[name] = set()

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        self.in_style = tag == "style"
        if tag in BANNED:
            errors.append(f"{self.name}: <{tag}> is not allowed")
        if "http-equiv" in a:
            errors.append(f"{self.name}: meta http-equiv is not allowed")
        if "id" in a:
            ids[self.name].add(a["id"])
        self.css(a.get("style", ""))
        for k, v in a.items():
            low = v.strip().lower()
            if k.startswith("on") or low.startswith(("javascript:", "data:")):
                errors.append(f"{self.name}: script or inline data in {k}")
            external = low.startswith(("http:", "https:", "//"))
            # <link rel="alternate"> (hreflang, feed) names a page, browsers don't fetch it
            fetched_link = tag == "link" and k == "href" and a.get("rel") != "alternate"
            if external and (k in LOADS or fetched_link
                             or (tag in {"image", "use"} and "href" in k)):
                errors.append(f"{self.name}: loads something external: {v}")
            if (k == "href" or k == "src") and not external and not low.startswith("mailto:"):
                links.append((self.name, v))

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.css(data)

    def css(self, text):
        if "url(" in text.lower() or "@import" in text.lower():
            errors.append(f"{self.name}: CSS must not load anything")


pages = sorted(ROOT.glob("**/*.html"))
if not pages:
    sys.exit("No pages in public/. Run hugo first.")
for p in pages:
    Page(str(p.relative_to(ROOT))).feed(p.read_text(encoding="utf-8"))
for page, link in links:
    path, anchor = urldefrag(link)
    target = path or page
    if not (ROOT / target).is_file():
        errors.append(f"{page}: broken link {link}")
    elif anchor and anchor not in ids.get(target, ()):
        errors.append(f"{page}: no such anchor {link}")
for e in errors:
    print("ERROR", e)
if errors:
    sys.exit(1)
print(f"{len(pages)} pages, {len(links)} internal links: all good.")
