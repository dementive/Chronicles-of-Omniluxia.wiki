#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

import generate_country_atlas as atlas

ROOT = Path(__file__).resolve().parents[1]
MOD = atlas.MOD
OUT_MAPS = ROOT / "site" / "assets" / "maps" / "continents"

CONTINENTS = {
    "Luxterra": {
        "slug": "luxterra",
        "color": (196, 167, 95),
        "summary": "Eastern Old World continent: Zani, Zainudian, Jarenamid, dwarven, human, and elven heartlands.",
    },
    "Morrigon": {
        "slug": "morrigon",
        "color": (123, 157, 116),
        "summary": "Western Old World continent: Silver Dwarves, Dragkhans, Rohenoans, Borderlanders, Orcish colonies, and Nazani heirs.",
    },
    "Arteon": {
        "slug": "arteon",
        "color": (178, 99, 93),
        "summary": "Island of Eternal War, shaped by High Elven invasion, native resistance, half-Elven powers, and hidden mountain pacts.",
    },
    "Eptelon": {
        "slug": "eptelon",
        "color": (156, 131, 92),
        "summary": "Beleaguered island-continent between Arteon, Austropetolia, High Elven pressure, and Ular-Pria slaving routes.",
    },
    "Horteon": {
        "slug": "horteon",
        "color": (177, 124, 75),
        "summary": "Southern Melodian continent of fire, ice, native peoples, Gnomes, Eptelonians, and Atheusian High Elven colonies.",
    },
    "Polaria": {
        "slug": "polaria",
        "color": (139, 184, 190),
        "summary": "Arctic Gnomish homeland of Kemi, Wuskouu, Waal, Jaam, Kuulvaal, hearth-cities, and Projection Magic.",
    },
    "Austropetolia": {
        "slug": "austropetolia",
        "color": (91, 166, 145),
        "summary": "Archipelagic continent of the Snake Isles, Bloody Isles, Ular-Pria successors, Naga, and Orcish homelands.",
    },
}

SEA_WORDS = ("sea", "ocean", "waters")
NEW_WORLD_MARKERS = (
    "new_world", "jade_island", "mushroom", "ant_island", "arame_island",
    "dragons_point", "dragon_steppes", "dissolved_island",
)
MORRIGON_MARKERS = (
    "rohenoa", "rohevia", "gelica", "gaelica", "old_fronlines",
    "celtica", "vetalia", "dragon_pass", "green_valey", "wegalia",
    "marshland", "border_lands_morrigon", "the_farlands", "dragon_lands",
)


def read_active(path: Path) -> str:
    return re.sub(r"(?m)^\s*#DLC2#\s*", "", path.read_text(encoding="utf-8-sig", errors="ignore"))


def parse_top_blocks(path: Path) -> dict[str, str]:
    text = read_active(path)
    blocks = {}
    for m in re.finditer(r"(?m)^\s*([A-Za-z0-9_]+)\s*=\s*\{", text):
        name = m.group(1)
        start = m.end()
        depth = 1
        i = start
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        blocks[name] = text[start:i - 1]
    return blocks


def parse_region_areas() -> dict[str, list[str]]:
    regions = {}
    for region, block in parse_top_blocks(MOD / "map_data" / "regions.txt").items():
        areas = re.search(r"areas\s*=\s*\{([^}]*)\}", block, re.S)
        if areas:
            regions[region] = re.findall(r"[A-Za-z0-9_]+", areas.group(1))
    return regions


def parse_area_provinces() -> dict[str, list[int]]:
    areas = {}
    for area, block in parse_top_blocks(MOD / "map_data" / "areas.txt").items():
        provinces = re.search(r"provinces\s*=\s*\{([^}]*)\}", block, re.S)
        if provinces:
            areas[area] = [int(x) for x in re.findall(r"\d+", provinces.group(1))]
    return areas


def continent_for_region(region: str) -> str | None:
    if any(word in region for word in SEA_WORDS):
        return None
    if any(marker in region for marker in NEW_WORLD_MARKERS):
        return None
    if region.startswith("horteon_"):
        return "Horteon"
    if region.startswith("polaris_"):
        return "Polaria"
    if region.startswith("arteon_"):
        return "Arteon"
    if region.startswith("eptelon_"):
        return "Eptelon"
    if "austropetolian" in region or region.startswith("bloody_islands"):
        return "Austropetolia"
    if any(marker in region for marker in MORRIGON_MARKERS):
        return "Morrigon"
    return "Luxterra"


def province_sets_by_continent() -> dict[str, set[int]]:
    regions = parse_region_areas()
    areas = parse_area_provinces()
    province_sets = {name: set() for name in CONTINENTS}
    for region, area_names in regions.items():
        continent = continent_for_region(region)
        if not continent:
            continue
        for area in area_names:
            province_sets[continent].update(areas.get(area, []))
    return province_sets


def make_province_mask(
    provinces: set[int],
    color_to_province: dict[tuple[int, int, int], int],
    province_img: Image.Image,
) -> tuple[Image.Image, list[int]]:
    width, height = province_img.size
    mask = Image.new("L", (width, height), 0)
    pixels = province_img.load()
    out = mask.load()
    box = [width, height, 0, 0]
    for y in range(height):
        for x in range(width):
            province = color_to_province.get(pixels[x, y])
            if province not in provinces:
                continue
            out[x, y] = 255
            if x < box[0]: box[0] = x
            if y < box[1]: box[1] = y
            if x > box[2]: box[2] = x
            if y > box[3]: box[3] = y
    return mask, box


def draw_title(out: Image.Image, name: str, province_count: int, region_count: int) -> None:
    draw = ImageDraw.Draw(out)
    title_font = atlas.load_caption_font(26)
    meta_font = atlas.load_caption_font(13)
    draw.text((32, 26), name, fill=(255, 225, 174, 255), font=title_font)
    draw.text(
        (34, 60),
        f"{province_count} land provinces · {region_count} map regions",
        fill=(181, 160, 130, 255),
        font=meta_font,
    )
    draw.line((32, 84, out.width - 32, 84), fill=(160, 113, 55, 150), width=2)


def draw_compass(out: Image.Image) -> None:
    draw = ImageDraw.Draw(out)
    x, y = out.width - 76, out.height - 60
    draw.line((x, y - 22, x, y + 22), fill=(230, 205, 159, 210), width=2)
    draw.line((x - 22, y, x + 22, y), fill=(230, 205, 159, 150), width=1)
    draw.polygon([(x, y - 30), (x + 7, y - 7), (x, y - 12), (x - 7, y - 7)], fill=(255, 230, 170, 235))
    draw.text((x - 5, y - 47), "N", fill=(230, 205, 159, 235), font=atlas.load_caption_font(13))


def draw_continent_scale_bar(out: Image.Image) -> None:
    draw = ImageDraw.Draw(out)
    font = atlas.load_caption_font(12)
    bar_w = 112
    x0, y0 = 34, out.height - 54
    draw.line((x0, y0, x0 + bar_w, y0), fill=(230, 205, 159, 255), width=3)
    draw.line((x0, y0 - 6, x0, y0 + 6), fill=(230, 205, 159, 255), width=2)
    draw.line((x0 + bar_w, y0 - 6, x0 + bar_w, y0 + 6), fill=(230, 205, 159, 255), width=2)
    draw.text((x0, y0 + 9), "1000 miles", fill=(203, 184, 151, 255), font=font)


def draw_continent(
    name: str,
    info: dict,
    provinces: set[int],
    color_to_province: dict[tuple[int, int, int], int],
    province_img: Image.Image,
    world_mask: Image.Image,
    region_count: int,
) -> None:
    mask, box = make_province_mask(provinces, color_to_province, province_img)
    if box[2] <= box[0] or box[3] <= box[1]:
        raise RuntimeError(f"No map pixels found for {name}")

    # Exclude stray cross-ocean outlier pixels (e.g. misassigned New World provinces)
    # so the continent stays tightly centered with no wasted ocean space.
    import numpy as np
    arr = np.asarray(mask)
    ys, xs = np.nonzero(arr)
    if len(xs) > 0:
        mx, my = float(np.median(xs)), float(np.median(ys))
        keep = (np.abs(xs - mx) < 750) & (np.abs(ys - my) < 750)
        if keep.any() and not keep.all():
            clean = np.zeros_like(arr)
            clean[ys[keep], xs[keep]] = 255
            mask = Image.fromarray(clean, mode="L")
            kxs, kys = xs[keep], ys[keep]
            box = (int(kxs.min()), int(kys.min()), int(kxs.max()), int(kys.max()))

    pad = 40
    crop = (
        max(0, box[0] - pad),
        max(0, box[1] - pad),
        min(province_img.width, box[2] + pad),
        min(province_img.height, box[3] + pad),
    )
    mask_crop = mask.crop(crop)
    land_color = atlas.atlas_fill_color(info["color"])
    glow_color = atlas.mix_color(land_color, (255, 230, 180), 0.2)
    border_color = (35, 28, 38) if atlas.color_luma(land_color) > 0.42 else (220, 202, 165)
    coast_color = atlas.mix_color(border_color, (255, 244, 210), 0.18)

    continent_map = Image.new("RGBA", mask_crop.size, (0, 0, 0, 0))
    coast_ring = ImageChops.subtract(mask_crop.filter(ImageFilter.MaxFilter(35)), mask_crop)
    water_layer = Image.new("RGBA", mask_crop.size, (35, 70, 89, 72))
    water_layer.putalpha(coast_ring.filter(ImageFilter.GaussianBlur(7)).point(lambda p: min(68, p)))
    continent_map.alpha_composite(water_layer)

    shadow = mask_crop.filter(ImageFilter.GaussianBlur(13))
    shadow_layer = Image.new("RGBA", mask_crop.size, (0, 0, 0, 145))
    shadow_layer.putalpha(shadow.point(lambda p: min(155, p)))
    continent_map.alpha_composite(shadow_layer, (10, 12))

    glow_layer = Image.new("RGBA", mask_crop.size, (*glow_color, 90))
    glow_layer.putalpha(mask_crop.filter(ImageFilter.GaussianBlur(5)))
    land_layer = Image.new("RGBA", mask_crop.size, (*land_color, 255))
    land_layer.putalpha(mask_crop)
    continent_map.alpha_composite(glow_layer)
    continent_map.alpha_composite(land_layer)
    atlas.add_land_texture(continent_map, mask_crop, land_color)

    coastline = mask_crop.filter(ImageFilter.FIND_EDGES)
    coast_layer = Image.new("RGBA", mask_crop.size, (*coast_color, 0))
    coast_layer.putalpha(coastline.point(lambda p: 235 if p else 0))
    continent_map.alpha_composite(coast_layer)

    resample = getattr(Image.Resampling, "LANCZOS", Image.LANCZOS)
    map_box = (42, 104, atlas.CANVAS_SIZE[0] - 42, atlas.CANVAS_SIZE[1] - 78)
    fit_w = map_box[2] - map_box[0]
    fit_h = map_box[3] - map_box[1]
    scale = min(fit_w / max(1, continent_map.width), fit_h / max(1, continent_map.height))
    continent_map = continent_map.resize(
        (max(1, round(continent_map.width * scale)), max(1, round(continent_map.height * scale))),
        resample,
    )

    out = Image.new("RGBA", atlas.CANVAS_SIZE, (0, 0, 0, 0))
    atlas.draw_panel_background(out)
    paste_x = map_box[0] + (fit_w - continent_map.width) // 2
    paste_y = map_box[1] + (fit_h - continent_map.height) // 2
    out.alpha_composite(continent_map, (paste_x, paste_y))
    draw_title(out, name, len(provinces), region_count)
    atlas.draw_locator(out, world_mask, mask, tuple(box))
    draw_continent_scale_bar(out)
    draw_compass(out)
    atlas.draw_frame(out)
    OUT_MAPS.mkdir(parents=True, exist_ok=True)
    out.save(OUT_MAPS / f"{info['slug']}.png")


def atlas_block(name: str, info: dict) -> str:
    slug = info["slug"]
    return f"""<figure class="country-map continent-map">
  <img src="https://raw.githubusercontent.com/wiki/dementive/Chronicles-of-Omniluxia/site/assets/maps/continents/{slug}.png" alt="Map silhouette of {name}">
  <figcaption>{info['summary']}</figcaption>
</figure>"""


def upsert_page(name: str, info: dict) -> None:
    path = ROOT / f"{name}.md"
    start = "<!-- continent-atlas:start -->"
    end = "<!-- continent-atlas:end -->"
    wrapped = f"{start}\n{atlas_block(name, info)}\n{end}"
    text = path.read_text(encoding="utf-8")
    if start in text and end in text:
        text = re.sub(f"{re.escape(start)}.*?{re.escape(end)}", wrapped, text, flags=re.S)
    else:
        lines = text.splitlines()
        insert_at = 1
        while insert_at < len(lines) and not lines[insert_at].strip():
            insert_at += 1
        lines.insert(insert_at, "")
        lines.insert(insert_at + 1, wrapped)
        text = "\n".join(lines) + "\n"
    path.write_text(text, encoding="utf-8")


def main() -> None:
    color_to_province = atlas.parse_definitions()
    _, _, sea_provinces = atlas.parse_area_regions()
    world_mask = atlas.make_world_mask(color_to_province, sea_provinces)
    province_img = Image.open(MOD / "map_data" / "provinces.png").convert("RGB")
    province_sets = province_sets_by_continent()
    region_counts = {name: 0 for name in CONTINENTS}
    for region in parse_region_areas():
        continent = continent_for_region(region)
        if continent in region_counts:
            region_counts[continent] += 1

    for name, info in CONTINENTS.items():
        draw_continent(
            name,
            info,
            province_sets[name],
            color_to_province,
            province_img,
            world_mask,
            region_counts[name],
        )
        upsert_page(name, info)
    print(f"generated {len(CONTINENTS)} continent atlas maps")


if __name__ == "__main__":
    main()
