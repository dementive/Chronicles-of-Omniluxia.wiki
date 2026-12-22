#!/usr/bin/env python3
"""
Chronicles of Omniluxia - wiki site art pipeline.

Turns the mod's own paintings into web images. It reads site/art.json and nothing
else: a picture that is not on that list cannot reach the wiki. The list's "rule"
says what may be added to it. No Paradox art, and no art borrowed from other mods.

    python3 site/build_art.py --mod "C:/path/to/mod/Omniluxia"
    set OMNI_MOD=C:/path/to/mod/Omniluxia   (instead of --mod)

Writes, all committed with the site, so this only needs rerunning when art changes:
    assets/art/<file>.jpg         the paintings, for articles and their headers
    assets/img/hero-NN-*.jpg      dimmed plates for pages with no painting of their own
    assets/img/tex-NN.jpg         blurred plates for cards
    assets/img/sigils-*.jpg, logo.png   the mod's own menu background and wordmark
"""

import argparse
import json
import os
import sys

from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "assets", "img")
ART = os.path.join(HERE, "assets", "art")


def trim(im):
    """Cut the thin white or black edges some of the originals carry."""
    im = im.convert("RGB")
    grey = im.convert("L")
    w, h = im.size

    def flat(box):
        lo, hi = grey.crop(box).getextrema()
        return hi - lo < 14 and (lo > 235 or hi < 8)

    top = bottom = 0
    while top < h // 12 and flat((w // 10, top, w - w // 10, top + 1)):
        top += 1
    while bottom < h // 12 and flat((w // 10, h - bottom - 1, w - w // 10, h - bottom)):
        bottom += 1
    pad = 3 if top or bottom else 0
    return im.crop((pad, top + pad, w - pad, h - bottom - pad))


def fit(im, width):
    return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


def cover(im, size):
    scale = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x, y = (im.width - size[0]) // 2, (im.height - size[1]) // 2
    return im.crop((x, y, x + size[0], y + size[1]))


def save(im, path, quality):
    im.save(path, "JPEG", quality=quality, optimize=True, progressive=True)
    return os.path.getsize(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mod", default=os.environ.get("OMNI_MOD"), help="Path to the Omniluxia mod repository")
    a = ap.parse_args()
    if not a.mod or not os.path.isdir(os.path.join(a.mod, "gfx")):
        sys.exit("Point --mod (or OMNI_MOD) at the mod repository. The finished images are already committed, "
                 "so this is only needed when the art changes.")
    with open(os.path.join(HERE, "art.json"), encoding="utf-8") as f:
        plan = json.load(f)
    root = os.path.join(a.mod, *plan["source_root"].split("/"))
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(ART, exist_ok=True)
    total, paintings = 0, {}
    for entry in plan["paintings"]:
        if entry.get("proof") not in ("record", "signature"):
            sys.exit(f"{entry['file']}: say how this is known to be Omniluxia's own art (see the rule in art.json)")
        im = trim(Image.open(os.path.normpath(os.path.join(root, entry["source"]))))
        paintings[entry["file"]] = im
        total += save(fit(im, 1600), os.path.join(ART, entry["file"] + ".jpg"), 80)
    for i, name in enumerate(plan["plates"]):
        plate = ImageEnhance.Color(cover(paintings[name], (1280, 720))).enhance(0.82)
        plate = ImageEnhance.Brightness(plate).enhance(0.80)
        total += save(plate, os.path.join(IMG, f"hero-{i:02d}-1280.jpg"), 78)
        total += save(plate.resize((800, 450), Image.LANCZOS), os.path.join(IMG, f"hero-{i:02d}-800.jpg"), 78)
        blur = plate.resize((480, 270), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
        total += save(blur, os.path.join(IMG, f"tex-{i:02d}.jpg"), 72)
    front = os.path.join(a.mod, "gfx", "interface", "frontend")
    menu, logo = os.path.join(front, "main_menu_background.dds"), os.path.join(front, "game_logo_main_menu.dds")
    if os.path.exists(menu):
        im = ImageEnhance.Brightness(Image.open(menu).convert("RGB")).enhance(0.92)
        total += save(fit(im, 1280), os.path.join(IMG, "sigils-1280.jpg"), 86) + save(fit(im, 800), os.path.join(IMG, "sigils-800.jpg"), 86)
    if os.path.exists(logo):
        im = Image.open(logo).convert("RGBA")
        im.crop(im.getbbox() or (0, 0, im.width, im.height)).save(os.path.join(IMG, "logo.png"), optimize=True)
    print(f"{len(paintings)} paintings and {len(plan['plates'])} plates, {total / 1048576:.1f} MB")


if __name__ == "__main__":
    main()
