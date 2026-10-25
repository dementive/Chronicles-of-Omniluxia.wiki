"""Build the world atlas from the mod's actual province grid and height field.

Requires Pillow and numpy. Reads mod sources; never modifies them.
Run with the bundled Python, or any Python with those two packages installed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from html import escape
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import generate_country_atlas as country
import generate_continent_atlas as continent

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site/assets/maps/reader"
SIZE = (2400, 1200)

# Group membership comes from regions.txt -> areas.txt -> definition.csv.
# Descriptions and article destinations are editorial metadata, not geometry.
REGIONS = [
    ("horteon", "Horteon", "Horteon", "The lands of fire and ice", "Native Horteonians, Gnomes, and High Elven colonies share a contested homeland.",
     [("Atheus Dominion", "Atheus-Dominion"), ("Gnomes", "Gnome"), ("High Elven Civil War", "High-Elven-Civil-War")]),
    ("polaria", "Polaria", "Polaria", "The northern homeland", "Gnomish hearth-cities and northern powers contest the arctic inheritance.",
     [("S-asamenn", "S-asamenn"), ("Kuulvaal", "Kuulvaal"), ("Projection and spellcraft", "Magic")]),
    ("arteon", "Arteon", "Arteon", "The Island of Eternal War", "Native kingdoms, High Elven colonies, and Aralan powers compete across the island.",
     [("Aralans", "Aralans"), ("High Elves", "High-Elf"), ("Artheous", "Artheous")]),
    ("eptelon", "Eptelon", "Eptelon", "A contested island world", "Interior communities endure between colonial footholds and the sea routes of rival powers.",
     [("Cymeva Atheus", "Cymeva-Atheus"), ("Ular-Pria", "Ular-Pria"), ("Historical maps", "Historical-Maps")]),
    ("morrigon", "Morrigon", "Morrigon", "The western imperial inheritance", "Nazani claims, Soventeir ambition, dwarven homelands, and native frontiers meet here.",
     [("Nazani Empire", "Nazani-Empire"), ("Soventeir Empire", "Soventeir-Empire"), ("Green Valley", "Green-Valley"), ("Borderlands", "Borderlands")]),
    ("luxterra", "Luxterra", "Luxterra", "The eastern imperial inheritance", "The Razani core, Baetep, northern kingdoms, and the Zainudian world occupy the great eastern Old World landmass.",
     [("Razani Empire", "Razani-Empire"), ("Baetep", "Kingdom-of-Baetep"), ("Zainudian world", "Zainudian-World"), ("Jarenam's invasion", "Jarenam-Invasion")]),
    ("austropetolia", "Austropetolia", "Austropetolia", "The Snake Isles and Bloody Isles", "Island successors and Orcish homelands inherit the geography broken by the Great Collapse.",
     [("Ular-Pria", "Ular-Pria"), ("Snakefolk", "Austropetolian"), ("Orcs", "Orc"), ("World-Serpent beliefs", "Shamanist")]),
    ("central-isles", "Central Isles", "Sea-Elf", "Across the Intermare", "The named Central Omniluxian Isles sit in their actual positions between the Old and New World.",
     [("Sea Elves", "Sea-Elf"), ("Naathran", "Naathran"), ("The Great Collapse", "Great-Collapse")]),
    ("ashkarun", "Ashkarun Isles", "Sea-Elf", "An island harbor in the Intermare", "The named island group appears in the current map; a Sea Elven settlement here remains a possible campaign development.",
     [("Sea Elves", "Sea-Elf"), ("Campaign possibilities", "Reading-the-Chronicles")]),
    ("dissolved", "Dissolved Lands", "Regions", "The remnant island", "This small island retains its localized source-map name and its actual position between the western lands.",
     [("Regions", "Regions"), ("The Great Collapse", "Great-Collapse")]),
    ("new-world", "New World", "New-World", "The eastern mainland", "Independent peoples, old dynasties, and competing sacred traditions have histories of their own.",
     [("Saurthi", "Saurthi"), ("Ayrith", "Ayrith"), ("New World faiths", "New-World-Faiths"), ("Vothkin", "Vothkin")]),
    ("dawostir", "Dawostir", "New-World", "The Jade Island", "The northern and southern Dawostir regions preserve Jade Dwarven and island traditions.",
     [("New World", "New-World"), ("Destwa Hebred", "New-World-Faiths")]),
    ("gurin", "Gurin", "New-World", "The island of the hives", "The three Gurin regions connect hive societies with coastal and island communities.",
     [("Chivix", "Chivix"), ("Hive Concord", "New-World-Faiths")]),
    ("arame", "Arame Islands", "New-World", "Ousri Nomas · Yugjigun · Wuruwijab", "The Arame island complex sustains distinctive communities and the dream-faith of Ijminga.",
     [("Arame", "Arame"), ("Ijminga", "New-World-Faiths")]),
    ("wiishmshoo", "Wiishmshoo", "New-World", "The Mushroom Isles", "The Great Mushroom Island and Hebreaden Archipelago connect Mycelar worlds and rival canons.",
     [("Mycelar", "Mycelar"), ("The Mycelar canons", "New-World-Faiths")]),
    ("marenica", "Marenica Sea", "Marenica-Sea", "The harbors of the faithful", "Illorian ports, pilgrims, and the Shannah share this maritime crossroads.",
     [("Illorians", "Illorians"), ("Helluvianism", "Helluvianism"), ("Omostthanats", "Omostthanat")]),
]


def group_for(region: str) -> str | None:
    if region == "middle_intermare_isles_region":
        return "ashkarun"
    if region == "dissolved_island_region":
        return "dissolved"
    if region == "central_omniluxian_isle":
        return "central-isles"
    if region.startswith("jade_island"):
        return "dawostir"
    if region.startswith("ant_island"):
        return "gurin"
    if region.startswith("arame_island"):
        return "arame"
    if "mushroom" in region:
        return "wiishmshoo"
    if region.startswith(("new_world_region", "dragons_point", "dragon_steppes")):
        return "new-world"
    value = continent.continent_for_region(region)
    return value.lower() if value else None


def water_ids(text: str) -> set[int]:
    # Only active engine declarations; do not infer water from a color or name.
    text = re.sub(r"#.*", "", text)
    ids = set()
    for kind, body in re.findall(r"(?:sea_zones|lakes)\s*=\s*(LIST|RANGE)\s*\{([^}]+)\}", text):
        values = [int(v) for v in re.findall(r"\d+", body)]
        ids.update(range(values[0], values[1] + 1) if kind == "RANGE" else values)
    return ids


def province_grid(mod: Path):
    image = Image.open(mod / "map_data/provinces.png").convert("RGB")
    original = image.size
    rgb = np.asarray(image.resize(SIZE, Image.Resampling.NEAREST), dtype=np.uint32)
    codes = (rgb[:, :, 0] << 16) + (rgb[:, :, 1] << 8) + rgb[:, :, 2]
    definitions = country.parse_definitions()
    rows = sorted(((r << 16) + (g << 8) + b, pid) for (r, g, b), pid in definitions.items())
    keys = np.array([v[0] for v in rows], dtype=np.uint32)
    vals = np.array([v[1] for v in rows], dtype=np.uint16)
    ix = np.searchsorted(keys, codes).clip(0, len(keys) - 1)
    return np.where(keys[ix] == codes, vals[ix], 0), original


def simplify(points, tolerance=.8):
    """Ramer-Douglas-Peucker without a geometry dependency."""
    if len(points) < 3:
        return points
    p = np.asarray(points, dtype=float)
    a, b = p[0], p[-1]
    direction = b - a
    if np.linalg.norm(direction) == 0:
        distance = np.linalg.norm(p - a, axis=1)
    else:
        distance = np.abs(direction[0] * (a[1] - p[:, 1]) - (a[0] - p[:, 0]) * direction[1]) / np.linalg.norm(direction)
    at = int(distance.argmax())
    if distance[at] <= tolerance:
        return [points[0], points[-1]]
    return simplify(points[:at + 1], tolerance)[:-1] + simplify(points[at:], tolerance)


def contours(mask):
    """Trace the actual raster boundary, including holes, in image coordinates."""
    padded = np.pad(mask, 1)
    edges = {}
    for direction, neighbor in enumerate((padded[:-2, 1:-1], padded[1:-1, 2:], padded[2:, 1:-1], padded[1:-1, :-2])):
        ys, xs = np.where(mask & ~neighbor)
        for y, x in zip(ys.tolist(), xs.tolist()):
            start, end = [((x, y), (x + 1, y)), ((x + 1, y), (x + 1, y + 1)),
                          ((x + 1, y + 1), (x, y + 1)), ((x, y + 1), (x, y))][direction]
            edges.setdefault(start, []).append(end)
    paths = []
    while edges:
        start = next(iter(edges))
        point, ring = start, [start]
        while point in edges:
            options = edges[point]
            nxt = options.pop()
            if not options:
                del edges[point]
            point = nxt
            ring.append(point)
            if point == start:
                break
        if len(ring) > 7:
            # Retain the closed ring while simplifying each half independently.
            half = len(ring) // 2
            ring = simplify(ring[:half + 1])[:-1] + simplify(ring[half:])
            paths.append(ring)
    return paths


def path_data(mask):
    return ''.join('M' + 'L'.join(f'{x},{y}' for x, y in ring) + 'Z' for ring in contours(mask))


def render_relief(ids, land, height):
    h = np.asarray(height.resize(SIZE, Image.Resampling.BILINEAR), dtype=np.float32) / 255
    dy, dx = np.gradient(h * 45)
    light = (1.2 - .7 * dx - .9 * dy) / np.sqrt(dx * dx + dy * dy + 1)
    light = np.clip(light, .42, 1.4)
    mask_img = Image.fromarray(land.astype(np.uint8) * 255)
    coast = np.asarray(mask_img.filter(ImageFilter.GaussianBlur(13)), dtype=np.float32) / 255
    shelf = np.asarray(mask_img.filter(ImageFilter.GaussianBlur(50)), dtype=np.float32) / 255
    yy, xx = np.mgrid[0:SIZE[1], 0:SIZE[0]]
    ocean = np.empty((*land.shape, 3), dtype=np.float32)
    for i, base in enumerate((11, 27, 37)):
        ocean[:, :, i] = base + coast * (18, 32, 31)[i] + shelf * (5, 12, 14)[i]
    # Elevation ramp and simulated illumination both use the real height field.
    ramp = np.array([[84, 110, 86], [139, 149, 106], [182, 169, 126], [223, 212, 178]], dtype=np.float32)
    elev = np.clip((h - .35) / .55, 0, 1)
    terrain = np.stack([np.interp(elev, [0, .24, .58, 1], ramp[:, i]) for i in range(3)], axis=-1)
    terrain *= light[:, :, None]
    rng = np.random.default_rng(670)
    grain = rng.normal(0, 1.1, land.shape).astype(np.float32)
    terrain += grain[:, :, None]
    result = np.where(land[:, :, None], terrain, ocean)
    # A quiet source-grid graticule; no invented longitude labels.
    grid = ((xx % 300 == 0) | (yy % 200 == 0)) & ~land
    result[grid] = result[grid] * .7 + np.array([92, 114, 119]) * .3
    coast_edge = np.asarray(mask_img.filter(ImageFilter.MinFilter(3))) < np.asarray(mask_img)
    result[coast_edge] = np.array([189, 185, 140])
    return Image.fromarray(np.clip(result, 0, 255).astype(np.uint8))


def font(size, bold=False):
    names = ["georgiab.ttf" if bold else "georgia.ttf", "timesbd.ttf" if bold else "times.ttf"]
    for name in names:
        path = Path("C:/Windows/Fonts") / name
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size=size)


def label_position(key, xs, ys):
    # Positions are either source-pixel centroids or deliberate label offsets
    # into adjacent water, with leaders back to the source centroid.
    cx, cy = float(xs.mean()), float(ys.mean())
    offsets = {"eptelon": (65, -2), "austropetolia": (-5, 8), "central-isles": (80, -10),
               "dawostir": (-55, -8), "gurin": (5, 8), "wiishmshoo": (-70, 4),
               "arame": (0, 15), "marenica": (-8, 0), "ashkarun": (90, -10), "dissolved": (0, -38)}
    ox, oy = offsets.get(key, (0, 0))
    return round(cx + ox), round(cy + oy)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mod", type=Path, default=country.MOD)
    args = ap.parse_args()
    country.MOD = continent.MOD = args.mod
    OUT.mkdir(parents=True, exist_ok=True)
    ids, original = province_grid(args.mod)
    water = water_ids((args.mod / "map_data/default.map").read_text(encoding="utf-8-sig"))
    land = (ids > 0) & ~np.isin(ids, list(water))
    areas, regions = continent.parse_area_provinces(), continent.parse_region_areas()
    groups = {r[0]: set() for r in REGIONS}
    for region, area_keys in regions.items():
        group = group_for(region)
        if group:
            groups[group].update(pid for area in area_keys for pid in areas.get(area, []))
    groups["marenica"] = set(areas.get("intermarenica_sea", []))
    # These two obsolete Eptelon references now paint isolated impassable cells
    # in the New World. Keep their land visible, but do not let stale area data
    # label that eastern terrain as Eptelon or stretch its focus box worldwide.
    groups["eptelon"].difference_update({598, 897})
    masks, metadata = {}, []
    for key, name, page, subtitle, description, links in REGIONS:
        mask = np.isin(ids, list(groups[key]))
        if key != "marenica":
            mask &= land
        if not mask.any():
            raise RuntimeError(f"No source geometry for {name}")
        masks[key] = mask
        ys, xs = np.where(mask)
        x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
        metadata.append(dict(key=key, name=name, page=page, subtitle=subtitle,
                             description=description, links=links,
                             bounds=[x0, y0, x1-x0, y1-y0],
                             label=list(label_position(key, xs, ys)),
                             provinces=len(groups[key]), pixels=int(mask.sum())))
    relief = render_relief(ids, land, Image.open(args.mod / "map_data/heightmap.png"))
    rivers = np.asarray(Image.open(args.mod / "map_data/rivers.png").convert("RGB"))
    river_pixels = (rivers[:, :, 0] < 30) & (rivers[:, :, 2] > 80) & (rivers[:, :, 1] < 250)
    river_mask = Image.fromarray(river_pixels.astype(np.uint8)*150).filter(ImageFilter.MaxFilter(3)).resize(SIZE, Image.Resampling.LANCZOS)
    river_mask = Image.fromarray(np.where(land, np.asarray(river_mask), 0).astype(np.uint8))
    relief.paste(Image.new("RGB",SIZE,(56,111,125)),mask=river_mask)
    relief.save(OUT / "world-relief.webp", quality=94, method=6)
    # Real starting ownership boundaries are an optional overlay, not region edges.
    ownership = np.zeros(int(ids.max()) + 1, dtype=np.uint16)
    for number, (_tag, block) in enumerate(country.parse_blocks(args.mod / "setup/main/02_countries.txt"), 1):
        own = re.search(r"own_control_core\s*=\s*\{([^}]*)\}", block, re.S)
        if own:
            for pid in map(int, re.findall(r"\d+", own.group(1))):
                if pid < len(ownership):
                    ownership[pid] = number
    owners = ownership[ids]
    borders = np.zeros(land.shape, dtype=bool)
    borders[:, 1:] |= (owners[:, 1:] != owners[:, :-1]) & (owners[:, 1:] > 0) & (owners[:, :-1] > 0) & land[:, 1:] & land[:, :-1]
    borders[1:, :] |= (owners[1:, :] != owners[:-1, :]) & (owners[1:, :] > 0) & (owners[:-1, :] > 0) & land[1:, :] & land[:-1, :]
    overlay = np.zeros((*land.shape, 4), dtype=np.uint8)
    overlay[:, :, :3] = (242, 215, 166)
    overlay[:, :, 3] = borders.astype(np.uint8) * 160
    Image.fromarray(overlay).save(OUT / "world-realms.png", optimize=True)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE[0]} {SIZE[1]}" role="group" aria-labelledby="atlas-world-title atlas-world-desc" class="geographic-map" data-geographic-map="true">
<title id="atlas-world-title">Omniluxia — geographic world atlas</title>
<desc id="atlas-world-desc">Actual coastlines, islands, and height relief from the mod's {original[0]} by {original[1]} province grid. Select a region to explore; zoom and pan controls are supplied by the atlas viewer.</desc>
<style>.atlas-shape{{fill:#e5c586;fill-opacity:0;stroke:#d9c58d;stroke-opacity:.15;stroke-width:1;vector-effect:non-scaling-stroke;transition:fill-opacity .2s,stroke-opacity .2s}}.geo-region:hover .atlas-shape,.geo-region:focus .atlas-shape,.geo-region.is-selected .atlas-shape{{fill-opacity:.2;stroke-opacity:1;stroke-width:1.5}}.atlas-map-label{{font:600 23px Georgia,serif;letter-spacing:4px;fill:#f3e4bc;paint-order:stroke;stroke:#15262a;stroke-width:5;stroke-linejoin:round;pointer-events:none}}.atlas-local-label{{display:none}}.atlas-map-sub{{font:italic 17px Georgia,serif;letter-spacing:1px;fill:#d1dbd0;paint-order:stroke;stroke:#13232a;stroke-width:4;pointer-events:none}}</style>
<image href="assets/maps/reader/world-relief.webp" width="{SIZE[0]}" height="{SIZE[1]}"/>
<image href="assets/maps/reader/world-realms.png" width="{SIZE[0]}" height="{SIZE[1]}" class="atlas-realm-layer" style="display:none"/>
<g class="atlas-regions">''']
    for item in metadata:
        key = item["key"]
        parts.append(f'<a href="{item["page"]}" class="map-link geo-region" data-atlas-region="{key}" aria-label="Explore {escape(item["name"], quote=True)}"><title>{escape(item["name"])}</title><path class="atlas-shape" fill-rule="evenodd" d="{path_data(masks[key])}"/></a>')
    parts.append('</g><g class="atlas-label-layer">')
    poster = relief.copy()
    draw = ImageDraw.Draw(poster)
    for item in metadata:
        x, y = item["label"]
        size = 29 if item["key"] in {"luxterra", "morrigon", "new-world"} else 21
        # Smaller island labels deliberately have reduced tracking.
        label = item["name"].upper()
        local = item['key'] in {'dissolved', 'ashkarun'}
        parts.append(f'<a href="{item["page"]}" class="map-link geo-region" data-atlas-region="{item["key"]}" aria-label="Explore {escape(item["name"], quote=True)}"><title>{escape(item["name"])}</title><text x="{x}" y="{y}" text-anchor="middle" data-base-size="{size}" data-label-major="{str(size == 29).lower()}" class="atlas-map-label{ " atlas-local-label" if local else ""}" style="font-size:{size}px;pointer-events:auto">{escape(label)}</text></a>')
        if not local:
            draw.text((x,y), label, font=font(size,True), anchor="mm", fill="#f3e4bc", stroke_width=2, stroke_fill="#15262a")
    parts.append('</g></svg>')
    (OUT / "world-atlas.svg").write_text('\n'.join(parts), encoding="utf-8")
    # Standalone wiki fallback remains a real map even without SVG interactivity.
    draw.text((70,60), "OMNILUXIA", font=font(38,True), fill="#efd8a2")
    draw.text((72,108), "GEOGRAPHIC ATLAS  /  1000 LC", font=font(17), fill="#bdc8ba")
    draw.text((70,1138), "Coastlines and relief from the original game map · regional groupings from region and area definitions", font=font(17), fill="#bdc8ba")
    poster.save(OUT / "world-atlas.jpg", quality=95, optimize=True)
    sources = ["map_data/provinces.png", "map_data/heightmap.png", "map_data/definition.csv",
               "map_data/default.map", "map_data/areas.txt", "map_data/regions.txt", "map_data/rivers.png", "setup/main/02_countries.txt"]
    manifest = dict(originalSize=list(original), renderedSize=list(SIZE), regions=metadata,
                    sourceFiles={p:hashlib.sha256((args.mod/p).read_bytes()).hexdigest() for p in sources},
                    geographicNotes=["Top-left raster origin; no rotation, mirroring, or rearrangement.",
                                     "Obsolete Eptelon area references 598 and 897 are excluded from Eptelon hit geometry; their visible New World land is retained."])
    (OUT / "world-atlas-data.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding="utf-8")
    print(f"Built geographic atlas from {original[0]}×{original[1]} source: {len(metadata)} regions; {int(land.sum()):,} land pixels.")
    for item in metadata:
        print(item['name'], 'label', item['label'], 'bounds', item['bounds'])


if __name__ == "__main__":
    main()
