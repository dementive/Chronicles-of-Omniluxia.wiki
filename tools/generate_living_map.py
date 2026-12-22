#!/usr/bin/env python3
"""Build the data behind World-Map.md: territories, realms, peoples, faiths, terrain, and dated events.

    python tools/generate_living_map.py

Reads the mod's map and setup files and the wiki's own chronologies. Writes
    site/assets/data/world-map.js      territories, realms, and dated events
    site/assets/data/world-relief.js   hill shading, rivers, and coast distance
    site/assets/maps/world.jpg         the still map shown on GitHub's wiki
Needs Pillow and numpy. Set OMNILUXIA_MOD if the mod is elsewhere. Rerun it after the game map,
the starting realms, or the chronologies change. To remove the map from the wiki, delete
World-Map.md, these three files, site/assets/map.js, and this script.
"""
from __future__ import annotations

import base64
import collections
import io
import json
import os
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import generate_continent_atlas as continents
import generate_country_atlas as atlas
import generate_realm_maps as realm_maps

ROOT, MOD = atlas.ROOT, atlas.MOD
DATA = ROOT / "site" / "assets" / "data"
SIZE = (4096, 2048)

# Culture group -> article. Groups without an article of their own go to the nearest one.
PEOPLE = {
    "gellaiaus_group": "Geallian", "werhenlander": "Werhenlanders", "intermarenican": "Illorians",
    "western_zerywani": "Zerywani", "eastern_zerywani": "Zerywani", "norrfallian": "Human", "errnorfallian": "Human",
    "northlander": "Human", "nevyriai": "Luxterra-Offshore-Isles", "polarian": "Polaria", "common_dwarves": "Copper-Dwarf",
    "alaguric": "Human", "hazalars": "Hazarlars", "vetalian": "Human", "flusenlander": "Werhenlanders", "sea_giants": "Human",
    "orcish": "Orc", "orcish_humano": "Orc", "horteonian": "Horteon", "northern_arteonian": "Arteon", "arteonian": "Arteon",
    "westeonian": "Arteon", "middleonian": "Arteon", "borderlander": "Borderlands", "gnome": "Gnome", "deep_gnome": "Deep-Gnome",
    "forest_elves": "Forest-Elf", "morrigon_forest_elves": "Forest-Elf", "southern_forest_elves": "Forest-Elf",
    "rohenoan": "Rohenoa-and-Rohevia", "zinduidian": "Zainudian-World", "celtican": "Human", "drow": "Drow",
    "high_elves": "High-Elf", "snakefolk": "Ular-Pria", "beatepian_upper": "Baetepian", "beatepian": "Baetepian", "goblin": "Goblin",
    "eptelon": "Eptelon", "gold_dwarves": "Gold-Dwarf", "zani_vetalian": "Zani-Empire", "colonial_zani": "Zani-Empire",
    "austropetolian": "Austropetolian", "zarakens": "Zarakens", "halfling": "Halfling", "sea_elves": "Sea-Elf",
    "phanician": "Phanicia-Kingdom", "hobgoblin": "Hobgoblin", "esquelian": "Esquelian", "silver_dwarves": "Silver-Dwarf",
    "werhenssian": "Half-Elf", "high_half_elves": "Half-Elf", "western_half_elves": "Half-Elf", "aralans": "Aralans",
    "kinones": "Kinones", "kharaz": "Luxterra-Offshore-Isles", "dissolved": "Wraith", "seeker": "Seekism",
    "dragkhanic": "Dragkhan", "dragkhanic_western": "Dragkhan", "dragkhanic_eastern": "Dragkhan", "dragkhanic_jarenam": "Dragkhan",
    "dragkhanic_islander": "Western-Isles", "red_draconic": "Dragon",
}
FAITH = {
    "helluvian": "Helluvianism", "ancestral_beliefs": "Religions", "zerywan_pantheon": "Zerywanic", "the_first_emperor": "Zanisite",
    "northlander_pantheon": "Religions", "zainuddian": "Zainudianism", "artheous_pantheon": "Artheous", "mother_earth_pantheon": "Aneic",
    "the_old_father_stone": "Stone-Father", "the_old_father_gold": "Old-Father", "the_old_father_silver": "Srrohebrikk",
    "transcendence_enlighten": "High-Elf", "blood_tainted_pantheon": "Blood-Stained", "shamanist_beliefs": "Shamanist",
    "dragkhan_pantheon": "Dragkhan", "the_old_pantheon": "Old-Pantheon", "great_wolf_pantheon": "Lupinite",
    "beatepian_pantheon": "Baetepian", "kuulvaal": "Kuulvaal", "hortenic_pantheon": "Horteon", "victory_pantheon": "Viktreic",
    "orcish_new_faith": "Guer", "orcish_ancestral_faith": "Guer", "orcish_colony_faith": "Guer", "eptelon_pantheon": "Eptelon",
    "polari_pantheon": "Polaric", "yedidyhan": "Yedidyhan", "kinone_pantheon": "Kino", "fallen_star_pantheon": "Stellaric",
    "aentora_religion": "Aentora", "seekers_beliefs": "Seekism",
}
# Province names that are also ordinary words, peoples, or people in the chronologies.
NOT_PLACES = {"Azar", "Duny", "Edis", "Sumun", "Helluvius", "Zanis", "Jarenam", "Atheus", "Dragkhan", "Northern", "Southern", "Empire", "Kingdom"}


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"#[A-Za-z_]+ |#!|\[[^\]]*\]", "", text)).strip()


def localization() -> dict[str, str]:
    loc = {}
    for path in sorted((MOD / "localization" / "english").rglob("*.yml")):
        for key, value in re.findall(r'(?m)^\s*([\w.\-]+):\d*\s*"(.*?)"\s*(?:#.*)?$', atlas.read_text(path)):
            loc.setdefault(key, clean(value))
    return loc


def country_links() -> dict[str, str]:
    links = {}
    for path in ROOT.glob("*.md"):
        for tag in re.findall(r'data-country-tag="(\w+)"', path.read_text(encoding="utf-8")):
            links[tag] = path.stem
    for page, headings in realm_maps.REALMS.items():
        for heading, tag in headings.items():
            links[tag] = f"{page}#{heading.lower()}"
    links.update(realm_maps.PAGES)
    for tag in realm_maps.GROUPS[-1][4].split():
        links.setdefault(tag, "Pomeran-Confederacy")
    links["BRE"] = "Rohenoa-and-Rohevia"
    return links


def read_events(places: dict[str, int], realms: dict[str, str]) -> list:
    """Dated chronology entries that name a place on the map, in the wiki's own words."""
    names = sorted(places, key=len, reverse=True)
    pattern = re.compile(r"(?<![\w-])(" + "|".join(re.escape(n) for n in names) + r")(?![\w-])")
    events, seen = [], set()
    for page in ("Zanic-Age", "Post-Zanic-Age", "Middle-Age"):
        year = None
        for line in (ROOT / f"{page}.md").read_text(encoding="utf-8").splitlines():
            head = re.match(r"\*\s+(?:c\.\s*)?(\d+)(?:\s*[-–]\s*\d+)?\s+(B?LC)\s*$", line.strip())
            if head:
                year = int(head[1]) * (-1 if head[2] == "BLC" else 1)
            elif year and year > 0 and line.strip().startswith(">"):
                text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line.strip().lstrip("> ")).replace("**", "").replace("*", "").strip()
                hits = [places[m] for m in dict.fromkeys(pattern.findall(text))]
                if text not in seen:
                    seen.add(text)
                    events.append([year, hits[:4], text, page])
    return sorted(events, key=lambda e: e[0])


def script(name: str, data) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    (DATA / f"{name[0]}.js").write_text(f"window.{name[1]}={body};\n", encoding="utf-8", newline="\n")


def data_url(img: Image.Image, kind: str, **options) -> str:
    buf = io.BytesIO()
    img.save(buf, kind, **options)
    return f"data:image/{kind.lower()};base64," + base64.b64encode(buf.getvalue()).decode()


def main() -> None:
    loc, ids, water = localization(), realm_maps.load_ids(), realm_maps.load_water()
    groups, group_of = {}, {}
    for path in (MOD / "common" / "cultures").glob("*.txt"):
        text = re.sub(r"#.*", "", atlas.read_text(path))
        head, body = re.search(r"(?m)^(\w+)\s*=\s*\{", text), re.search(r"(?ms)^\s*culture\s*=\s*\{(.*?)^\t\}", text)
        if head and body:
            rgb = re.search(r"(?m)^\s*color\s*=\s*(rgb|hsv)\s*\{([^}]*)\}", text)
            groups[head[1]] = (rgb[1], [float(v) for v in rgb[2].split()]) if rgb else None
            for culture in re.findall(r"(\w+)\s*=\s*\{", body[1]):
                group_of[culture] = head[1]
    faith_color = {}
    text = re.sub(r"#.*", "", atlas.read_text(MOD / "common" / "religions" / "00_default.txt"))
    for key, kind, value in re.findall(r"(?ms)^(\w+)\s*=\s*\{\s*color\s*=\s*(rgb|hsv)\s*\{([^}]*)\}", text):
        faith_color[key] = (kind, [float(v) for v in value.split()])

    def rgb(spec) -> list[int]:
        if not spec:
            return [120, 110, 100]
        kind, v = spec
        if kind == "hsv":
            import colorsys
            v = [c * 255 for c in colorsys.hsv_to_rgb(*v[:3])]
        return [int(max(0, min(255, c))) for c in v[:3]]

    names = atlas.parse_province_names()
    for key, value in loc.items():
        if re.fullmatch(r"PROV\d+", key):
            names[int(key[4:])] = value
    area_of = atlas.parse_area_regions()[0]
    area_region = {a: r for r, areas in continents.parse_region_areas().items() for a in areas}
    region_of = {p: area_region.get(a) for p, a in area_of.items()}
    setup, reserved = {}, set()
    for path in (MOD / "setup" / "provinces").glob("*.txt"):
        raw = atlas.read_text(path)
        if raw.count("#DLC2#") > 20:
            reserved.update(int(p) for p in re.findall(r"(?m)^\s*#DLC2#\s*(\d+)\s*=", raw))
            continue
        for pid, body in re.findall(r"(?ms)^\s*(\d+)\s*=\s*\{(.*?)^\}", raw):
            get = lambda k: (re.search(rf'(?m)^\s*{k}\s*=\s*"?(\w+)', body) or [None, None])[1]
            setup[int(pid)] = {k: get(k) for k in ("culture", "religion", "trade_goods", "terrain", "province_rank", "holy_site")}

    links, realms, owner = country_links(), {}, {}
    files = dict(re.findall(r'(?m)^\s*([A-Z][A-Z0-9]{2})\s*=\s*"([^"]+)"', atlas.read_text(MOD / "setup" / "countries" / "countries.txt")))
    plain = re.sub(r"#.*", "", atlas.read_text(MOD / "setup" / "main" / "02_countries.txt"))
    live = set(re.findall(r"(?m)^\s*([A-Z][A-Z0-9]{2})\s*=\s*\{", plain))
    for c in atlas.parse_countries(atlas.parse_localization(), names, {}, {}):
        if c["tag"] not in live or not c["provinces"]:
            continue
        shade = re.search(r"color\s*=\s*(rgb|hsv)\s*\{([^}]*)\}", atlas.read_text(MOD / files[c["tag"]]))
        realms[c["tag"]] = [clean(c["name"]), rgb((shade[1], [float(v) for v in shade[2].split()]) if shade else None),
                            c["government"], c["culture"], c["religion"], c["capital_id"], links.get(c["tag"], "")]
        for p in c["provinces"]:
            owner[p] = c["tag"]

    index = {k: [] for k in ("tag", "culture", "religion", "terrain", "trade_goods", "area", "region")}

    def at(kind: str, value) -> int:
        if not value:
            return -1
        if value not in index[kind]:
            index[kind].append(value)
        return index[kind].index(value)

    positions, rows = atlas.parse_positions(), []
    small = np.asarray(Image.fromarray(ids.astype(np.int32)).resize(SIZE, Image.Resampling.NEAREST))
    pixels = np.bincount(small.ravel(), minlength=int(ids.max()) + 1)
    present = set(np.unique(ids).tolist())
    for p in sorted(present - {0}):
        s, sea = setup.get(p, {}), p in water
        kind = 1 if sea else 2 if p in reserved else 3 if (s.get("terrain") == "impassable_terrain" or not s) else 0
        x, y = positions.get(p, (0, 0))
        hide = kind != 0
        rows.append([p, names.get(p, "") if kind != 3 or f"PROV{p}" in loc else "", kind, at("tag", owner.get(p)), at("culture", None if hide else s.get("culture")),
                     at("religion", None if hide else s.get("religion")), at("terrain", None if sea else s.get("terrain")),
                     at("trade_goods", None if hide else s.get("trade_goods")),
                     {"city": 1, "city_metropolis": 2}.get(s.get("province_rank") or "", 0) if not hide else 0,
                     1 if s.get("holy_site") and not hide else 0, at("area", area_of.get(p)), at("region", region_of.get(p)), x // 2, y // 2, int(pixels[p])])

    # Where each realm's name is written: along the long axis of its main body of land.
    lut_owner = np.full(int(ids.max()) + 1, -1)
    for p, tag in owner.items():
        if p < len(lut_owner):
            lut_owner[p] = index["tag"].index(tag)
    owned = lut_owner[small[::2, ::2]]
    ys, xs = np.nonzero(owned >= 0)
    order = np.argsort(owned[ys, xs], kind="stable")
    ys, xs, who = ys[order] * 2, xs[order] * 2, owned[ys, xs][order]
    for i, tag in enumerate(index["tag"]):
        a, b = np.searchsorted(who, i), np.searchsorted(who, i, "right")
        x, y = xs[a:b].astype(float), ys[a:b].astype(float)
        if not len(x):
            realms[tag].append([0, 0, 0, 0, 0])
            continue
        cap = positions.get(realms[tag][5], (x.mean() * 2, y.mean() * 2))
        cx, cy = cap[0] / 2, cap[1] / 2
        for reach in (420, 300, 240):  # settle on the mainland rather than far-flung islands
            close = np.hypot(x - cx, y - cy) < reach
            if close.any():
                cx, cy = x[close].mean(), y[close].mean()
        dx, dy = x[close] - cx, y[close] - cy
        cov = np.cov(np.stack([dx, dy])) if len(dx) > 3 else np.eye(2)
        value, vector = np.linalg.eigh(cov)
        angle = float(np.arctan2(vector[1, 1], vector[0, 1]))
        angle = (angle + np.pi / 2) % np.pi - np.pi / 2
        if abs(angle) > 1.0:
            angle = 0.0
        nearest = np.argmin(np.hypot(x - cx, y - cy))
        if np.hypot(x[nearest] - cx, y[nearest] - cy) > 12:
            cx, cy = x[nearest], y[nearest]
        spread = np.sqrt(max(value[1], 1.0)) if angle else np.sqrt(max(cov[0, 0], 1.0))
        realms[tag].append([round(cx), round(cy), round(angle, 2), round(float(spread) * 3.2), int(b - a) * 4])

    count = collections.Counter(names.values())
    places = {n: p for p, n in names.items() if len(n) >= 5 and count[n] == 1 and n[0].isupper() and n not in NOT_PLACES and p in setup and p not in water}
    capitals = {r[0]: r[5] for r in realms.values()}
    events = read_events(places, capitals)

    label = lambda key: loc.get(key) or atlas.pretty_place(key)
    packed = np.zeros((*small.shape, 3), np.uint8)
    packed[..., 0], packed[..., 1] = small >> 8, small & 255
    script(("world-map", "OMNI_MAP"), {
        "size": SIZE, "ids": data_url(Image.fromarray(packed), "PNG", optimize=True), "rows": rows,
        "tags": index["tag"], "realms": realms,
        "cultures": [[label(c), group_of.get(c, "")] for c in index["culture"]],
        "groups": {g: [loc.get(g) or loc.get(g + "_group") or atlas.pretty_key(g), rgb(groups[g]), PEOPLE.get(g, "Cultures")] for g in {group_of.get(c) for c in index["culture"]} if g},
        "faiths": [[label(r), rgb(faith_color.get(r)), FAITH.get(r, "Religions")] for r in index["religion"]],
        "govs": {g: loc.get(g) or atlas.pretty_key(g) for g in {r[2] for r in realms.values()}},
        "terrain": [atlas.pretty_key(t) for t in index["terrain"]], "goods": [loc.get(t) or atlas.pretty_key(t) for t in index["trade_goods"]],
        "areas": [label(a) for a in index["area"]], "regions": [label(r) for r in index["region"]], "events": events,
    })

    land = np.ones(int(ids.max()) + 1, bool)
    land[[p for p in water if p < len(land)]] = False
    land[0] = False
    half = (2048, 1024)
    height = np.asarray(Image.open(MOD / "map_data" / "heightmap.png").convert("L").resize(half, Image.Resampling.BOX), np.float32)
    height = np.asarray(Image.fromarray(height.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32)
    gy, gx = np.gradient(height)
    shade = np.clip(128 - (gx + gy) * 7, 0, 255)
    rivers = np.asarray(Image.open(MOD / "map_data" / "rivers.png"))
    river = np.asarray(Image.fromarray(((rivers < 20) * 255).astype(np.uint8)).resize(half, Image.Resampling.BOX), np.float32) * 3
    mask = Image.fromarray(land[ids].astype(np.uint8) * 255).resize(half, Image.Resampling.BOX)
    near = sum(np.asarray(mask.filter(ImageFilter.GaussianBlur(r)), np.float32) for r in (3, 9, 24)) / 3
    relief = np.stack([shade, np.clip(river, 0, 255), near], -1).astype(np.uint8)
    script(("world-relief", "OMNI_RELIEF"), data_url(Image.fromarray(relief), "JPEG", quality=84, subsampling=0))

    # The still picture for readers without scripts, and for GitHub's wiki.
    lut = np.zeros((int(ids.max()) + 1, 3), np.float32)
    lut[:] = (74, 68, 66)
    for p, tag in owner.items():
        if p < len(lut):
            lut[p] = atlas.mix_color(tuple(realms[tag][1]), (150, 128, 100), 0.32)
    base = np.asarray(Image.fromarray(ids).resize(half, Image.Resampling.NEAREST))
    own = np.array([-1] * (int(ids.max()) + 1))
    for p, tag in owner.items():
        if p < len(own):
            own[p] = index["tag"].index(tag)
    color = lut[base] * (0.55 + shade[..., None] / 255 * 0.9)
    edge = np.zeros(base.shape, bool)
    edge[:, 1:] |= own[base][:, 1:] != own[base][:, :-1]
    edge[1:] |= own[base][1:] != own[base][:-1]
    color[edge] *= 0.45
    glow = near[..., None] / 255
    sea = np.array((9, 15, 24), np.float32) * (1 - glow) + np.array((34, 62, 74), np.float32) * glow
    picture = np.where(land[base][..., None], color, sea)
    Image.fromarray(np.clip(picture, 0, 255).astype(np.uint8)).save(ROOT / "site" / "assets" / "maps" / "world.jpg", quality=86)
    print(len(rows), "territories;", len(realms), "realms;", sum(1 for r in realms.values() if r[6]), "with articles;", len(events), "dated events")


if __name__ == "__main__":
    main()
