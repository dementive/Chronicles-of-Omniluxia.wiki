#!/usr/bin/env python3
"""Draw the small realm maps and island-group maps used on the shared realm pages.

generate_country_atlas.py covers the largest realms, one page each. This script reuses
its art for realms that share a page (island chains, the Phanician and Pomeran coasts).

    python tools/generate_realm_maps.py            draw maps and refresh the page figures
    python tools/generate_realm_maps.py --maps     draw maps only

Every small realm is drawn at the same zoom, so their sizes can be compared by eye. A
realm too spread out for that zoom is drawn smaller to fit. Needs Pillow and numpy. Set
OMNILUXIA_MOD if the mod is elsewhere, and OMNILUXIA_FONT to replace Georgia.
"""
from __future__ import annotations

import functools
import os
import re
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

import generate_country_atlas as atlas

ROOT, MOD = atlas.ROOT, atlas.MOD
OUT_REALMS = atlas.OUT_MAPS
OUT_GROUPS = ROOT / "site" / "assets" / "maps" / "groups"
W, H = atlas.CANVAS_SIZE
MAP_BOX = (24, 112, W - 24, H - 24)
MAX_ZOOM = 2.3

# page -> {heading: tag}. Each heading gets that realm's map beneath it.
REALMS = {
    "Western-Isles": {
        "Auravel": "AUV", "Therys": "LTX", "Searvari": "SVC", "Eshqara": "ESQ", "Veyat": "VYT",
        "Saruvai": "SRU", "Oyeral": "OYE", "Vaonua": "VAO", "Avaroa": "AVR", "Arukava": "ARK",
        "Hirakava": "HRK", "Yaravun": "WRS", "Lushvai": "LSV", "Huaren": "HUR", "Puyarel": "PYL",
        "Mimoya": "MMY",
    },
    "Luxterra-Offshore-Isles": {
        "Lhaegard": "TSR", "Skutalik": "SKU", "Sir-Veylan": "SVI", "Vaerel": "CFW", "Leshava": "LHV",
        "Qaruzhta": "AZQ", "Otrar": "QTB", "Karetxem": "QTR",
    },
    "Passage-Isles": {
        "Veyravel": "VKC", "Ilytheon": "LCK", "Mairavun": "MHS", "Targuzh": "TXD", "Urzhaketh": "RXD",
        "Nethqar": "NQH", "Yardakh": "YDK", "Vaqara": "VQR", "Thalkeir": "THQ", "Tikruvas": "CZD",
    },
    "Phanicia-Kingdom": {"Gellazani": "PH0", "Phanuqiyari": "PH1", "Corcantina": "PH2"},
}
# Realms with a page of their own: the map sits full width at the top.
PAGES = {"Bazhar": "ZBR", "Urzhaketh": "RXD"}
# Drawn for a figure that generate_country_atlas.py already placed on the page.
REDRAW = {"PHK": "phanicia-kingdom"}
# (page, heading, file, title, tags)
GROUPS = [
    ("Western-Isles", "The refugees and the slavers", "western-isles-north", "The Refugees and the Slavers", "AUV LTX SVC ESQ"),
    ("Western-Isles", "The hearths of Veyat Sound", "veyat-sound", "The Hearths of Veyat Sound", "VYT SRU OYE VAO AVR ARK HRK"),
    ("Western-Isles", "The Outer Westreach", "outer-westreach", "The Outer Westreach", "WRS LSV HUR PYL MMY"),
    ("Luxterra-Offshore-Isles", "The northern waters", "luxterra-northern-waters", "The Northern Waters", "TSR SKU SVI"),
    ("Luxterra-Offshore-Isles", "The channel", "luxterra-channel", "The Channel", "CFW LHV"),
    ("Luxterra-Offshore-Isles", "The Kharaz Roads", "kharaz-roads", "The Kharaz Roads", "AZQ QTB QTR"),
    ("Passage-Isles", "The Outer Passage", "outer-passage", "The Outer Passage", "VKC LCK MHS TXD RXD"),
    ("Passage-Isles", "The Inner Passage", "inner-passage", "The Inner Passage", "NQH YDK VQR THQ CZD"),
    ("Phanicia-Kingdom", "The Phanician realms", "phanician-coast", "The Phanician Coast", "PHK PH0 PH1 PH2"),
    ("Pomeran-Confederacy", "The clans of the Elven Sea", "pomeran-clans", "The Clans of the Elven Sea", "PT0 PT1 PT2 PT3 PT4 PT5 PT6 PT7 PT8"),
]


@functools.lru_cache(None)
def font(size: int) -> ImageFont.ImageFont:
    override = os.environ.get("OMNILUXIA_FONT")
    return ImageFont.truetype(override, size) if override else atlas.load_caption_font(size)


def count(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def load_ids() -> np.ndarray:
    a = np.asarray(Image.open(MOD / "map_data" / "provinces.png").convert("RGB")).astype(np.uint32)
    lut = np.zeros(1 << 24, np.int32)
    for (r, g, b), province in atlas.parse_definitions().items():
        lut[(r << 16) | (g << 8) | b] = province
    return lut[(a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]]


def load_water() -> set[int]:
    text = re.sub(r"#.*", "", atlas.read_text(MOD / "map_data" / "default.map"))
    water: set[int] = set()
    for kind, body in re.findall(r"(?:sea_zones|lakes|river_provinces|impassable_seas?)\s*=\s*(RANGE|LIST)\s*\{([^}]*)\}", text):
        nums = [int(n) for n in re.findall(r"\d+", body)]
        water.update(range(nums[0], nums[1] + 1) if kind == "RANGE" else nums)
    return water


def load_realms(tags: set[str]) -> dict[str, dict]:
    files = dict(re.findall(r'(?m)^\s*([A-Z][A-Z0-9]{2})\s*=\s*"([^"]+)"', atlas.read_text(MOD / "setup" / "countries" / "countries.txt")))
    names = atlas.parse_province_names()
    for path in (MOD / "localization" / "english").rglob("*.yml"):
        for pid, name in re.findall(r'(?m)^\s*PROV(\d+):\d*\s*"([^"]*)"', atlas.read_text(path)):
            names[int(pid)] = name
    details = atlas.parse_province_details()
    realms = {}
    for c in atlas.parse_countries(atlas.parse_localization(), names, {}, {}):
        if c["tag"] not in tags:
            continue
        rgb = re.search(r"color\s*=\s*rgb\s*\{\s*(\d+)\s+(\d+)\s+(\d+)", atlas.read_text(MOD / files[c["tag"]]))
        color = tuple(int(v) for v in rgb.groups())
        for _ in range(12):  # lift very dark map colors off the dark panel
            if atlas.color_luma(color) >= 0.27:
                break
            color = atlas.mix_color(color, (255, 226, 196), 0.08)
        c["color"] = atlas.atlas_fill_color(color)
        c["cities"] = [p for p in c["provinces"] if details.get(p, {}).get("rank", "").startswith("city")]
        c["holy"] = [p for p in c["provinces"] if details.get(p, {}).get("holy_site")]
        realms[c["tag"]] = c
    missing = tags - realms.keys()
    if missing:
        raise SystemExit(f"not found in 02_countries.txt: {sorted(missing)}")
    return realms


class View:
    """A window on the province map, scaled into the picture's map area."""

    def __init__(self, ids: np.ndarray, provinces: list[int], margin: int = 34):
        ys, xs = np.nonzero(np.isin(ids, provinces))
        self.box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        self.w, self.h = MAP_BOX[2] - MAP_BOX[0], MAP_BOX[3] - MAP_BOX[1]
        bw, bh = self.box[2] - self.box[0], self.box[3] - self.box[1]
        self.zoom = min(MAX_ZOOM, (self.w - 2 * margin) / bw, (self.h - 2 * margin) / bh)
        rw, rh = round(self.w / self.zoom), round(self.h / self.zoom)
        self.x0 = (self.box[0] + self.box[2] - rw) // 2
        self.y0 = (self.box[1] + self.box[3] - rh) // 2
        self.ids = np.zeros((rh, rw), np.int32)
        sx, sy = max(0, self.x0), max(0, self.y0)
        part = ids[sy:self.y0 + rh, sx:self.x0 + rw]
        self.ids[sy - self.y0:sy - self.y0 + part.shape[0], sx - self.x0:sx - self.x0 + part.shape[1]] = part

    def soft(self, mask: np.ndarray) -> np.ndarray:
        img = Image.fromarray(mask.astype(np.uint8) * 255)
        if self.zoom > 1:
            img = img.filter(ImageFilter.GaussianBlur(0.7))
        return np.asarray(img.resize((self.w, self.h), Image.Resampling.BICUBIC), np.float32) / 255

    def mask(self, mask: np.ndarray) -> Image.Image:
        edge = max(1.0, self.zoom)
        return Image.fromarray((np.clip((self.soft(mask) - 0.5) * 1.6 * edge + 0.5, 0, 1) * 255).astype(np.uint8))

    def borders(self, provinces: list[int]) -> Image.Image:
        owner = np.stack([self.soft(self.ids == p) for p in provinces]).argmax(0)
        line = np.zeros(owner.shape, bool)
        line[:, 1:] |= owner[:, 1:] != owner[:, :-1]
        line[1:, :] |= owner[1:, :] != owner[:-1, :]
        return Image.fromarray(line.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.6))

    def point(self, xy: tuple[int, int]) -> tuple[float, float]:
        return (xy[0] - self.x0) * self.zoom, (xy[1] - self.y0) * self.zoom


def paint(layer: Image.Image, color: tuple[int, int, int], alpha: Image.Image, strength: float = 1.0, at=(0, 0)) -> None:
    fill = Image.new("RGBA", alpha.size, (*color, 0))
    fill.putalpha(alpha.point(lambda p: round(p * strength)))
    layer.alpha_composite(fill, at)


def draw_land(view: View, realms: list[dict], land: np.ndarray) -> tuple[Image.Image, Image.Image]:
    layer = Image.new("RGBA", (view.w, view.h), (0, 0, 0, 0))
    everything = view.mask(land[view.ids])
    ours = view.mask(np.isin(view.ids, [p for r in realms for p in r["provinces"]]))
    shallows = everything.resize((view.w // 4, view.h // 4)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(3)).resize((view.w, view.h))
    paint(layer, (35, 70, 89), shallows, 0.34)
    paint(layer, (72, 66, 78), everything, 0.62)
    paint(layer, (120, 108, 122), ImageChops.subtract(everything, everything.filter(ImageFilter.MinFilter(3))), 0.45)
    shadow = Image.new("L", ours.size, 0)
    shadow.paste(ours, (5, 6))
    paint(layer, (0, 0, 0), shadow.filter(ImageFilter.GaussianBlur(6)), 0.6)
    for r in realms:
        color, mask = r["color"], view.mask(np.isin(view.ids, r["provinces"]))
        dark = atlas.color_luma(color) > 0.42
        paint(layer, atlas.mix_color(color, (255, 230, 180), 0.2), mask.filter(ImageFilter.GaussianBlur(5)), 0.6)
        paint(layer, color, mask)
        atlas.add_land_texture(layer, mask, color)
        line = (36, 28, 38) if dark else (235, 216, 178)
        paint(layer, line, ImageChops.multiply(view.borders(r["provinces"]), mask), 0.62)
        paint(layer, line, ImageChops.subtract(mask, mask.filter(ImageFilter.MinFilter(3))), 0.8)
    return layer, ours


def panel(title: str, meta: str) -> Image.Image:
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    atlas.draw_panel_background(out)
    draw = ImageDraw.Draw(out)
    draw.text((32, 18), title, fill=(255, 225, 174, 255), font=font(38))
    draw.text((34, 66), meta, fill=(196, 175, 144, 255), font=font(22))
    draw.line((32, 102, W - 32, 102), fill=(160, 113, 55, 150), width=2)
    return out


def corner(ours: Image.Image, w: int, h: int, taken: list[tuple], order: list[str]) -> tuple[int, int]:
    """The emptiest corner of the map area for a w x h inset."""
    spots = {"tr": (W - w - 28, 118), "br": (W - w - 28, H - h - 28), "bl": (28, H - h - 28), "tl": (28, 118)}
    best = None
    for rank, key in enumerate(order):
        x, y = spots[key]
        if key in taken:
            continue
        area = ours.crop((x - MAP_BOX[0] - 8, y - MAP_BOX[1] - 8, x - MAP_BOX[0] + w + 8, y - MAP_BOX[1] + h + 8))
        cost = (sum(area.histogram()[128:]), rank)
        if best is None or cost < best[0]:
            best = (cost, key, (x, y))
    taken.append(best[1])
    return best[2]


def draw_world(out: Image.Image, world: Image.Image, box: tuple, size: tuple[int, int], at: tuple[int, int]) -> None:
    inset = Image.new("RGBA", (190, 112), (0, 0, 0, 0))
    draw = ImageDraw.Draw(inset)
    draw.rounded_rectangle((0, 0, 189, 111), radius=7, fill=(16, 13, 20, 236), outline=(105, 86, 121, 230))
    paint(inset, (112, 100, 118), world, 0.85, (8, 16))
    sx, sy = world.width / size[0], world.height / size[1]
    x1, y1, x2, y2 = 8 + box[0] * sx, 16 + box[1] * sy, 8 + box[2] * sx, 16 + box[3] * sy
    grow = max(0, (9 - (x2 - x1)) / 2), max(0, (9 - (y2 - y1)) / 2)
    draw.rectangle((x1 - grow[0], y1 - grow[1], x2 + grow[0], y2 + grow[1]), outline=(255, 218, 141, 255), width=2)
    out.alpha_composite(inset, at)


def legend(kinds: list[tuple[str, str]]) -> Image.Image:
    f = font(20)
    widths = [f.getlength(label) for label, _ in kinds]
    img = Image.new("RGBA", (round(sum(widths) + 44 * len(kinds) + 10), 40), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle((0, 0, img.width - 1, 39), radius=7, fill=(24, 21, 31, 236), outline=(116, 94, 130, 255))
    x = 20
    for (label, kind), w in zip(kinds, widths):
        {"star": atlas.draw_star, "city": atlas.draw_city, "holy": atlas.draw_diamond}[kind](draw, x, 20, 7 if kind == "city" else 9)
        draw.text((x + 15, 20), label, fill=(230, 215, 184, 255), font=f, anchor="lm")
        x += w + 44
    return img


def pill(draw: ImageDraw.ImageDraw, box: tuple, text: str, f) -> None:
    draw.rounded_rectangle(box, radius=6, fill=(13, 10, 17, 222), outline=(154, 129, 101, 220))
    draw.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), text, fill=(246, 226, 186, 255), font=f, anchor="mm")


def overlaps(a: tuple, b: tuple, gap: int = 3) -> bool:
    return a[0] < b[2] + gap and b[0] < a[2] + gap and a[1] < b[3] + gap and b[1] < a[3] + gap


def place(cx: float, cy: float, w: float, h: float, reach: float, used: list[tuple], ours: np.ndarray) -> tuple:
    """Find room for a label near (cx, cy): clear of other labels, over as little realm as possible."""
    best = None
    for step in (0, 16, 34, 56, 82):
        d = reach + step
        for dx, dy in ((1, 0), (-1, 0), (0, -1), (0, 1), (.8, -.8), (-.8, -.8), (.8, .8), (-.8, .8)):
            x = cx + dx * d + (dx - 1) * w / 2 if dx else cx - w / 2
            y = cy + dy * d + (dy - 1) * h / 2 if dy else cy - h / 2
            box = (round(x), round(y), round(x + w), round(y + h))
            if box[0] < 22 or box[2] > W - 22 or box[1] < 110 or box[3] > H - 20:
                continue
            cover = ours[box[1] - MAP_BOX[1] if box[1] > MAP_BOX[1] else 0:max(1, box[3] - MAP_BOX[1]), max(0, box[0] - MAP_BOX[0]):box[2] - MAP_BOX[0]]
            near = min(max(cx, box[0]), box[2]), min(max(cy, box[1]), box[3])
            line = [(cx + (near[0] - cx) * t / 8, cy + (near[1] - cy) * t / 8) for t in range(3, 9)]
            crossed = sum(u[0] < lx < u[2] and u[1] < ly < u[3] for u in used for lx, ly in line)
            cost = 100000 * sum(overlaps(box, u) for u in used) + 20000 * crossed + float((cover > 128).sum()) + 14 * step
            if best is None or cost < best[0]:
                best = (cost, box)
    return best[1]


def realm_map(r: dict, ids, land, positions, world) -> Image.Image:
    view = View(ids, r["provinces"])
    stats = [count(len(r["provinces"]), "territory", "territories")]
    if r["cities"]:
        stats.append(count(len(r["cities"]), "city", "cities"))
    if r["holy"]:
        stats.append(count(len(r["holy"]), "holy site", "holy sites"))
    out = panel(r["name"], " · ".join(stats))
    layer, ours = draw_land(view, [r], land)
    out.alpha_composite(layer, MAP_BOX[:2])
    draw = ImageDraw.Draw(out)
    used, at = [], {}
    for p in r["provinces"]:
        if p in positions:
            x, y = view.point(positions[p])
            at[p] = (x + MAP_BOX[0], y + MAP_BOX[1])
    cap = r["capital_id"]
    for p in r["provinces"]:
        if p in at and p != cap:
            if p in r["cities"]:
                atlas.draw_city(draw, *at[p], 9)
            elif p in r["holy"]:
                atlas.draw_diamond(draw, *at[p], 10)
            else:
                continue
            used.append((at[p][0] - 11, at[p][1] - 11, at[p][0] + 11, at[p][1] + 11))
    kinds = [("Capital", "star")]
    if any(p != cap for p in r["cities"]):
        kinds.append(("City", "city"))
    if any(p != cap and p not in r["cities"] for p in r["holy"]):
        kinds.append(("Holy site", "holy"))
    taken: list = []
    spot = corner(ours, 190, 112, taken, ["tr", "br", "bl", "tl"])
    draw_world(out, world, view.box, ids.shape[::-1], spot)
    used.append((*spot, spot[0] + 190, spot[1] + 112))
    key = legend(kinds)
    spot = corner(ours, *key.size, taken, ["br", "bl", "tr", "tl"])
    out.alpha_composite(key, spot)
    used.append((*spot, spot[0] + key.width, spot[1] + key.height))
    if cap in at:
        atlas.draw_star(draw, *at[cap], 17)
        f = font(24)
        pill(draw, place(*at[cap], f.getlength(r["capital"]) + 20, 36, 22, used, np.asarray(ours)), r["capital"], f)
    atlas.draw_frame(out)
    return out.convert("RGB")


def spread_colors(realms: list[dict]) -> list[dict]:
    """Shift a realm's color when another realm on the same map already looks like it."""
    done: list[dict] = []
    shifts = [None, ((255, 236, 170), 0.42), ((70, 20, 20), 0.45), ((40, 60, 140), 0.5)]
    for r in realms:
        for shift in shifts:
            color = atlas.mix_color(r["color"], *shift) if shift else r["color"]
            if all(sum((a - b) ** 2 for a, b in zip(color, d["color"])) > 60 ** 2 for d in done):
                break
        done.append({**r, "color": color})
    return done


def group_map(title: str, realms: list[dict], ids, land, positions, world) -> Image.Image:
    realms = spread_colors(realms)
    view = View(ids, [p for r in realms for p in r["provinces"]])
    total = sum(len(r["provinces"]) for r in realms)
    out = panel(title, f"{count(len(realms), 'realm', 'realms')} · {count(total, 'territory', 'territories')}")
    layer, ours = draw_land(view, realms, land)
    out.alpha_composite(layer, MAP_BOX[:2])
    draw, taken, used = ImageDraw.Draw(out), [], []
    spot = corner(ours, 190, 112, taken, ["tr", "br", "bl", "tl"])
    draw_world(out, world, view.box, ids.shape[::-1], spot)
    used.append((*spot, spot[0] + 190, spot[1] + 112))
    stars = {}
    for r in realms:
        x, y = view.point(positions[r["capital_id"]])
        stars[r["tag"]] = (x + MAP_BOX[0], y + MAP_BOX[1])
        used.append((stars[r["tag"]][0] - 9, stars[r["tag"]][1] - 9, stars[r["tag"]][0] + 9, stars[r["tag"]][1] + 9))
    f = font(20)
    for r in sorted(realms, key=lambda r: stars[r["tag"]]):
        x, y = stars[r["tag"]]
        box = place(x, y, f.getlength(r["name"]) + 16, 30, 14, used, np.asarray(ours))
        near = (min(max(x, box[0]), box[2]), min(max(y, box[1]), box[3]))
        if abs(near[0] - x) + abs(near[1] - y) > 24:
            draw.line((x, y, *near), fill=(246, 226, 186, 200), width=2)
            for t in range(2, 9):  # keep later labels off this line
                lx, ly = x + (near[0] - x) * t / 8, y + (near[1] - y) * t / 8
                used.append((lx - 2, ly - 2, lx + 2, ly + 2))
        atlas.draw_star(draw, x, y, 10)
        pill(draw, box, r["name"], f)
        used.append(box)
    atlas.draw_frame(out)
    return out.convert("RGB")


def figure(src: str, alt: str, caption: str, small: bool, tag: str = "") -> str:
    cls = "country-map realm-map" if small else "country-map"
    realm = f' data-realm-tag="{tag}"' if tag else ""  # site/build.py links these to the world map
    return (f'<figure class="{cls}"{realm}>\n  <img src="https://raw.githubusercontent.com/wiki/dementive/Chronicles-of-Omniluxia/site/assets/maps/{src}.png" alt="{alt}">\n'
            f"  <figcaption>{caption}</figcaption>\n</figure>")


def put(text: str, key: str, block: str, anchor: str) -> str:
    """Refresh the figure between its markers, or insert it after the anchor line."""
    start, end = f"<!-- realm-map:{key}:start -->", f"<!-- realm-map:{key}:end -->"
    wrapped = f"{start}\n{block}\n{end}"
    if start in text:
        return re.sub(f"{re.escape(start)}.*?{re.escape(end)}", lambda _: wrapped, text, flags=re.S)
    if text.count(anchor + "\n") != 1:
        raise SystemExit(f"cannot place {key}: {anchor!r} is not on the page exactly once")
    return text.replace(anchor + "\n", f"{anchor}\n\n{wrapped}\n", 1)


def refresh_pages(realms: dict[str, dict]) -> None:
    edits: dict[str, list] = {}
    for page, _, file, title, tags in [(p, h, f, t, g.split()) for p, h, f, t, g in GROUPS]:
        heading = next(h for p, h, f, *_ in GROUPS if f == file)
        names = ", ".join(realms[t]["name"] for t in tags)
        edits.setdefault(page, []).append((file, figure(f"groups/{file}", f"Map of {title}: {names}",
            f"{title} in 1000 LC. A star marks each realm's seat.", False), f"## {heading}"))
    for page, headings in REALMS.items():
        for heading, tag in headings.items():
            r, slug = realms[tag], realms[tag]["slug"].lower()
            size = count(len(r["provinces"]), "territory", "territories")
            edits.setdefault(page, []).append((slug, figure(f"countries/{slug}", f"Map of {r['name']}, {size}",
                f"{r['name']} in 1000 LC: {size}", True, tag), f"### {heading}"))
    for page, tag in PAGES.items():
        r, slug = realms[tag], realms[tag]["slug"].lower()
        edits.setdefault(page, []).append((slug, figure(f"countries/{slug}", f"Map of {r['name']}",
            f"{r['name']} in 1000 LC, with its seat, cities, and the nearest shores.", False, tag), "<!-- primary-category: countries -->"))
    for page, items in edits.items():
        path = ROOT / f"{page}.md"
        text = path.read_text(encoding="utf-8")
        for key, block, anchor in items:
            text = put(text, key, block, anchor)
        path.write_text(text, encoding="utf-8", newline="\n")


def main() -> None:
    tags = {t for h in REALMS.values() for t in h.values()} | set(PAGES.values()) | set(REDRAW)
    tags |= {t for g in GROUPS for t in g[4].split()}
    realms, ids, water = load_realms(tags), load_ids(), load_water()
    positions = atlas.parse_positions()
    land = np.ones(int(ids.max()) + 1, bool)
    land[[p for p in water if p < len(land)]] = False
    land[0] = False
    world = Image.fromarray(land[ids].astype(np.uint8) * 255).resize((174, 87), Image.Resampling.BOX)
    OUT_REALMS.mkdir(parents=True, exist_ok=True)
    OUT_GROUPS.mkdir(parents=True, exist_ok=True)
    only_grouped = {t for g in GROUPS for t in g[4].split()} - {t for h in REALMS.values() for t in h.values()} - set(REDRAW)
    drawn = 0
    for tag, r in realms.items():
        if tag in only_grouped:
            continue
        realm_map(r, ids, land, positions, world).save(OUT_REALMS / f"{REDRAW.get(tag, r['slug'].lower())}.png")
        drawn += 1
    for _, _, file, title, group in GROUPS:
        group_map(title, [realms[t] for t in group.split()], ids, land, positions, world).save(OUT_GROUPS / f"{file}.png")
    if "--maps" not in sys.argv:
        refresh_pages(realms)
    print(f"drew {drawn} realm maps and {len(GROUPS)} group maps")


if __name__ == "__main__":
    main()
