#!/usr/bin/env python3
"""Put the paintings listed in site/art.json at the top of their articles.

Each painting sits between "painting" comment markers just below the title, so rerunning
this after editing art.json refreshes captions and removes paintings taken off the list.
GitHub shows it as a banner; site/build.py turns it into the article's header.

    python3 tools/place_paintings.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = "https://raw.githubusercontent.com/wiki/dementive/Chronicles-of-Omniluxia/site/assets"
BLOCK = re.compile(r"<!-- painting:start -->.*?<!-- painting:end -->\n\n?", re.S)
HEAD = re.compile(r"\s*#[^\n]*\n+(?:(?:>[^\n]*\n)+\n*)?(?:<!--\s*primary-category:[^\n]*-->\n+)?")


def main():
    wanted = {}
    for art in json.loads((ROOT / "site/art.json").read_text(encoding="utf-8"))["paintings"]:
        for page in art["pages"]:
            if page in wanted:
                raise SystemExit(f"{page} is given two paintings")
            wanted[page] = art
    changed = 0
    for path in sorted(ROOT.glob("*.md")):
        old = path.read_text(encoding="utf-8")
        text = BLOCK.sub("", old)
        art = wanted.pop(path.stem, None)
        if art:
            head = HEAD.match(text)
            if not head:
                raise SystemExit(f"{path.name} does not start with a title")
            caption = html.escape(art["caption"], quote=False)
            figure = (f'<!-- painting:start -->\n<figure class="painting"><img src="{ASSETS}/art/{art["file"]}.jpg" '
                      f'alt="{html.escape(art["caption"])}"><figcaption>{caption}</figcaption></figure>\n<!-- painting:end -->\n\n')
            text = text[:head.end()].rstrip("\n") + "\n\n" + figure + text[head.end():]
        if text != old:
            path.write_text(text, encoding="utf-8", newline="\n")
            changed += 1
    if wanted:
        raise SystemExit("no such page: " + ", ".join(wanted))
    print(f"{changed} pages changed")


if __name__ == "__main__":
    main()
