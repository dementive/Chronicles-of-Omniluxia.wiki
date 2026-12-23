#!/usr/bin/env python3
from __future__ import annotations

import csv
import colorsys
import math
import os
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
MOD = Path(os.environ.get(
    "OMNILUXIA_MOD",
    Path.home() / "Documents" / "Paradox Interactive" / "Imperator" / "mod" / "Omniluxia",
))
OUT_FLAGS = ROOT / "site" / "assets" / "flags"
OUT_MAPS = ROOT / "site" / "assets" / "maps" / "countries"
PREVIEW = ROOT / "site" / "preview"
MAX_COUNTRIES = 80
MUST_INCLUDE = {
    "SR4",  # Qoes / Kingdom of Edis, the live Copper Dwarven state tied to Anempanso.
}
NEW_WORLD_TAG_RE = re.compile(r"^[QX]\d{2}$")

SLUG_OVERRIDES = {
    "EGA": "Razani-Empire",
    "WGA": "Nazani-Empire",
    "JRE": "Jarenam-Empire",
    "EGY": "Kingdom-of-Baetep",
    "DUN": "Kingdom-of-Dune",
    "YGA": "Kingdom-of-Ytalia",
    "SOV": "Soventeir-Empire",
    "ZAK": "Zarakens",
    "KAF": "Kaffira",
    "BRE": "Rohenoa-and-Rohevia",
    "ARL": "Rohenoa-and-Rohevia",
    "SR4": "Kingdom-of-Edis",
}

DISPLAY_NAME_FIXES = {
    "AKS": "Aksãklakr",
    "DNY": "Gokruç",
}


def slugify(text: str) -> str:
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")
    return text or "Country"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="ignore")


def active_text(path: Path) -> str:
    return re.sub(r"(?m)^\s*#DLC2#\s*", "", read_text(path))


def parse_blocks(path: Path):
    text = active_text(path)
    for m in re.finditer(r"(?m)^\s*([A-Z][A-Z0-9]{2})\s*=\s*\{", text):
        tag = m.group(1)
        start = m.end()
        depth = 1
        i = start
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        yield tag, text[start : i - 1]


def parse_localization() -> dict[str, str]:
    loc = {}
    for path in (MOD / "localization").rglob("*.yml"):
        text = read_text(path)
        for m in re.finditer(r'^\s*([A-Z][A-Z0-9]{2}):\d+\s+"([^"]+)"', text, re.M):
            loc[m.group(1)] = m.group(2).replace("#!", "").strip()
    return loc


def parse_province_names() -> dict[int, str]:
    names = {}
    for path in (MOD / "setup" / "provinces").glob("*.txt"):
        text = active_text(path)
        for m in re.finditer(r"(?m)^\s*(\d+)\s*=\s*\{\s*#\s*([^\r\n]+)", text):
            names[int(m.group(1))] = m.group(2).strip()
    return names


def parse_cultures() -> dict[str, str]:
    mapping = {}
    for path in (MOD / "common" / "cultures").glob("*.txt"):
        text = read_text(path)
        group = re.search(r"(?m)^([A-Za-z0-9_]+)\s*=\s*\{", text)
        levy = re.search(r"levy_template\s*=\s*([A-Za-z0-9_]+)", text)
        cultures = re.search(r"culture\s*=\s*\{(?P<body>.*?)^\s*\}", text, re.S | re.M)
        if not levy or not cultures:
            continue
        for c in re.finditer(r"^\s*([A-Za-z0-9_]+)\s*=", cultures.group("body"), re.M):
            # These localization buckets live beside the culture definitions
            # in some mod files; they are not cultures and must not leak into
            # country prose as peers of the primary culture.
            if c.group(1).casefold() in {
                "male_names", "female_names", "family_and_relationships",
            }:
                continue
            mapping[c.group(1)] = levy.group(1)
    return mapping


def parse_levies() -> dict[str, list[tuple[str, float]]]:
    levies = {}
    for path in (MOD / "common" / "levy_templates").glob("*.txt"):
        text = read_text(path)
        for name, block in re.findall(r"(?m)^([A-Za-z0-9_]+)\s*=\s*\{(.*?)^\}", text, re.S):
            units = [(u, float(v)) for u, v in re.findall(r"([A-Za-z_]+)\s*=\s*([0-9.]+)", block)]
            if units:
                levies[name] = units
    return levies


def pretty_key(key: str) -> str:
    return key.replace("_", " ").title()


def pretty_place(key: str | None) -> str:
    if not key:
        return ""
    key = re.sub(r"_area_\d+$", "", key)
    key = re.sub(r"_\d+$", "", key)
    text = pretty_key(key)
    fixes = {
        "Skyreach Steppe": "Skyreach Steppes",
        "Great Steppe": "Great Steppes",
        "Vast Great Stepes": "Vast Great Steppes",
        "Shouth": "South",
        "Shouthern": "Southern",
    }
    for wrong, right in fixes.items():
        text = text.replace(wrong, right)
    return text


def levy_summary(units: list[tuple[str, float]]) -> str:
    total = sum(v for _, v in units) or 1
    parts = [f"{pretty_key(u)} {round(v / total * 100):.0f}%" for u, v in units]
    return ", ".join(parts)


def parse_color_value(raw: str, named_colors: dict[str, tuple[int, int, int]]) -> tuple[int, int, int] | None:
    raw = raw.strip().strip('"')
    rgb = re.search(r"rgb\s*\{\s*([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)\s*\}", raw)
    if rgb:
        return tuple(max(0, min(255, round(float(v)))) for v in rgb.groups())
    hsv = re.search(r"hsv\s*\{\s*([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)\s*\}", raw)
    if hsv:
        h, s, v = (float(x) for x in hsv.groups())
        r, g, b = colorsys.hsv_to_rgb(h % 1.0, max(0, min(1, s)), max(0, min(1, v)))
        return round(r * 255), round(g * 255), round(b * 255)
    return named_colors.get(raw)


def parse_named_colors() -> dict[str, tuple[int, int, int]]:
    colors = {}
    for path in (MOD / "common" / "named_colors").glob("*.txt"):
        for name, value in re.findall(r"(?m)^\s*([A-Za-z0-9_]+)\s*=\s*((?:rgb|hsv)\s*\{[^}]+\})", active_text(path)):
            parsed = parse_color_value(value, colors)
            if parsed:
                colors[name] = parsed
    return colors


def parse_flags() -> dict[str, dict]:
    flags = {}
    named_colors = parse_named_colors()
    coa = MOD / "common" / "coat_of_arms" / "coat_of_arms" / "01_new_flags.txt"
    for tag, block in parse_blocks(coa):
        tex = re.search(r'texture\s*=\s*"([^"]+)"', block)
        color = re.search(r"(?m)^\s*color1\s*=\s*([^\r\n]+)", block)
        if tex:
            flags[tag] = {
                "texture": tex.group(1),
                "color": parse_color_value(color.group(1), named_colors) if color else None,
            }
    return flags


def shade_color(color: tuple[int, int, int], factor: float) -> tuple[int, int, int]:
    return tuple(max(0, min(255, round(c * factor))) for c in color)


def mix_color(a: tuple[int, int, int], b: tuple[int, int, int], amount: float) -> tuple[int, int, int]:
    return tuple(round(a[i] * (1 - amount) + b[i] * amount) for i in range(3))


def color_luma(color: tuple[int, int, int]) -> float:
    return (0.2126 * color[0] + 0.7152 * color[1] + 0.0722 * color[2]) / 255


def atlas_fill_color(color: tuple[int, int, int] | None) -> tuple[int, int, int]:
    color = color or (244, 202, 137)
    luma = color_luma(color)
    if luma < 0.18:
        return mix_color(color, (255, 238, 190), 0.16)
    if luma > 0.9:
        return mix_color(color, (238, 220, 190), 0.12)
    return color


def parse_definitions() -> dict[tuple[int, int, int], int]:
    defs = {}
    with (MOD / "map_data" / "definition.csv").open(newline="", encoding="utf-8-sig", errors="ignore") as f:
        for row in csv.reader(f, delimiter=";"):
            if len(row) >= 4 and row[0].isdigit():
                defs[(int(row[1]), int(row[2]), int(row[3]))] = int(row[0])
    return defs


def make_world_mask(color_to_province: dict[tuple[int, int, int], int], sea_provinces: set[int]) -> Image.Image:
    province_img = Image.open(MOD / "map_data" / "provinces.png").convert("RGB")
    mask = Image.new("L", province_img.size, 0)
    src = province_img.load()
    dst = mask.load()
    width, height = province_img.size
    for y in range(height):
        for x in range(width):
            province = color_to_province.get(src[x, y])
            if province and province not in sea_provinces:
                dst[x, y] = 255
    return mask


def parse_positions() -> dict[int, tuple[int, int]]:
    positions = {}
    text = read_text(MOD / "map_data" / "positions.txt")
    for m in re.finditer(r"(?m)^\s*(\d+)\s*=\s*\{\s*([0-9.]+)\s+([0-9.]+)\s*\}", text):
        positions[int(m.group(1))] = (round(float(m.group(2))), round(float(m.group(3))))
    return positions


def parse_area_regions() -> tuple[dict[int, str], dict[int, str], set[int]]:
    area_to_region = {}
    region_text = active_text(MOD / "map_data" / "regions.txt")
    for region, block in re.findall(r"(?ms)^\s*([A-Za-z0-9_]+)\s*=\s*\{(.*?)^\s*\}", region_text):
        areas = re.search(r"areas\s*=\s*\{([^}]*)\}", block, re.S)
        if areas:
            for area in re.findall(r"[A-Za-z0-9_]+", areas.group(1)):
                area_to_region[area] = region

    province_area = {}
    province_region = {}
    sea_provinces = set()
    area_text = active_text(MOD / "map_data" / "areas.txt")
    for area, block in re.findall(r"(?ms)^\s*([A-Za-z0-9_]+)\s*=\s*\{(.*?)^\s*\}", area_text):
        provinces = re.search(r"provinces\s*=\s*\{([^}]*)\}", block, re.S)
        if not provinces:
            continue
        for pid in re.findall(r"\d+", provinces.group(1)):
            province_id = int(pid)
            province_area[province_id] = area
            if area in area_to_region:
                province_region[province_id] = area_to_region[area]
            region = area_to_region.get(area, "")
            if any(word in area for word in ("sea", "ocean", "waters")) or any(word in region for word in ("sea", "ocean", "waters")):
                sea_provinces.add(province_id)
    return province_area, province_region, sea_provinces


def parse_light_infantry_speed() -> float:
    text = active_text(MOD / "common" / "units" / "army_light_infantry.txt")
    match = re.search(r"movement_speed\s*=\s*([0-9.]+)", text)
    return float(match.group(1)) if match else 2.5


def parse_province_details() -> dict[int, dict[str, str]]:
    details = {}
    for path in (MOD / "setup" / "provinces").glob("*.txt"):
        text = active_text(path)
        for m in re.finditer(r"(?m)^\s*(\d+)\s*=\s*\{", text):
            start = m.end()
            depth = 1
            i = start
            while i < len(text) and depth:
                if text[i] == "{":
                    depth += 1
                elif text[i] == "}":
                    depth -= 1
                i += 1
            block = text[start:i - 1]
            rank = re.search(r'province_rank\s*=\s*"?(city_metropolis|city|settlement)"?', block)
            holy = re.search(r"holy_site\s*=\s*([A-Za-z0-9_]+)", block)
            details[int(m.group(1))] = {
                "rank": rank.group(1) if rank else "",
                "holy_site": holy.group(1) if holy else "",
            }
    return details


def draw_star(draw: ImageDraw.ImageDraw, x: float, y: float, r: int) -> None:
    points = []
    for i in range(10):
        angle = -90 + i * 36
        radius = r if i % 2 == 0 else r * 0.44
        px = x + radius * __import__("math").cos(__import__("math").radians(angle))
        py = y + radius * __import__("math").sin(__import__("math").radians(angle))
        points.append((px, py))
    draw.polygon(points, fill=(255, 238, 178, 255), outline=(37, 28, 43, 255))


def draw_diamond(draw: ImageDraw.ImageDraw, x: float, y: float, r: int) -> None:
    draw.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=(122, 218, 210, 255), outline=(8, 22, 28, 255))


def draw_city(draw: ImageDraw.ImageDraw, x: float, y: float, r: int, metropolis: bool = False) -> None:
    fill = (236, 183, 91, 255) if metropolis else (214, 159, 78, 255)
    draw.ellipse((x - r, y - r, x + r, y + r), fill=fill, outline=(34, 25, 43, 255), width=max(1, r // 3))
    if metropolis:
        draw.ellipse((x - r // 2, y - r // 2, x + r // 2, y + r // 2), fill=(255, 234, 164, 255))


CANVAS_SIZE = (900, 560)


def draw_panel_background(out: Image.Image) -> None:
    draw = ImageDraw.Draw(out)
    w, h = out.size
    for y in range(h):
        shade = int(9 + (y / max(1, h - 1)) * 8)
        draw.line((0, y, w, y), fill=(shade, 8, 14 + shade // 2, 255))
    cx, cy = w * 0.54, h * 0.42
    max_dist = math.hypot(max(cx, w - cx), max(cy, h - cy))
    vignette = Image.new("L", out.size, 0)
    vignette_draw = ImageDraw.Draw(vignette)
    for r in range(int(max_dist), 0, -10):
        alpha = max(0, min(150, int((1 - r / max_dist) * 150)))
        vignette_draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=alpha)
    warm = Image.new("RGBA", out.size, (45, 31, 47, 120))
    warm.putalpha(vignette)
    out.alpha_composite(warm)
    grid = Image.new("RGBA", out.size, (0, 0, 0, 0))
    grid_draw = ImageDraw.Draw(grid)
    for x in range(32, w, 32):
        grid_draw.line((x, 0, x, h), fill=(102, 82, 113, 16))
    for y in range(32, h, 32):
        grid_draw.line((0, y, w, y), fill=(102, 82, 113, 14))
    out.alpha_composite(grid)


def load_caption_font(size: int) -> ImageFont.ImageFont:
    for font_name in ("C:/Windows/Fonts/georgia.ttf", "C:/Windows/Fonts/times.ttf"):
        try:
            return ImageFont.truetype(font_name, size=size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw_legend(out: Image.Image, country: dict) -> None:
    draw = ImageDraw.Draw(out)
    font = load_caption_font(14)
    labels = [("Capital", "star")]
    if country.get("city_count", 0):
        labels.append(("City", "city"))
    if country.get("holy_count", 0):
        labels.append(("Holy site", "holy"))
    swatches = []
    for label, _kind in labels:
        box = draw.textbbox((0, 0), label, font=font)
        swatches.append((label, _kind, box[2] - box[0]))
    width = min(out.width - 48, 32 + sum(30 + text_w + 20 for _, _, text_w in swatches))
    height = 36
    x0 = out.width - width - 24
    y0 = out.height - height - 24
    draw.rounded_rectangle((x0 + 3, y0 + 4, x0 + width + 3, y0 + height + 4), radius=7, fill=(0, 0, 0, 120))
    draw.rounded_rectangle((x0, y0, x0 + width, y0 + height), radius=7, fill=(24, 21, 31, 232), outline=(116, 94, 130, 255))
    x = x0 + 16
    y = y0 + height // 2
    for label, kind, text_w in swatches:
        if kind == "star":
            draw_star(draw, x + 5, y, 6)
        elif kind == "city":
            draw_city(draw, x + 5, y, 5)
        else:
            draw_diamond(draw, x + 5, y, 6)
        draw.text((x + 18, y - 8), label, fill=(230, 215, 184, 255), font=font)
        x += 30 + text_w + 20


def draw_map_title(out: Image.Image, country: dict) -> None:
    draw = ImageDraw.Draw(out)
    title_font = load_caption_font(24)
    meta_font = load_caption_font(13)
    title = country["name"]
    stats = [f"{len(country['provinces'])} provinces"]
    if country.get("city_count", 0):
        stats.append(f"{country['city_count']} cities")
    if country.get("holy_count", 0):
        stats.append(f"{country['holy_count']} holy sites")
    meta = " · ".join(stats)
    draw.text((32, 26), title, fill=(255, 225, 174, 255), font=title_font)
    draw.text((34, 58), meta, fill=(181, 160, 130, 255), font=meta_font)
    draw.line((32, 82, out.width - 32, 82), fill=(160, 113, 55, 150), width=2)


def draw_frame(out: Image.Image) -> None:
    draw = ImageDraw.Draw(out)
    w, h = out.size
    draw.rectangle((8, 8, w - 9, h - 9), outline=(51, 184, 151, 255), width=2)
    draw.rectangle((14, 14, w - 15, h - 15), outline=(69, 51, 89, 255), width=1)
    for x, y, sx, sy in ((8, 8, 1, 1), (w - 8, 8, -1, 1), (8, h - 8, 1, -1), (w - 8, h - 8, -1, -1)):
        draw.line((x, y, x + sx * 42, y), fill=(236, 191, 111, 210), width=2)
        draw.line((x, y, x, y + sy * 42), fill=(236, 191, 111, 210), width=2)


def add_land_texture(layer: Image.Image, mask: Image.Image, color: tuple[int, int, int]) -> None:
    noise = Image.effect_noise(mask.size, 36).convert("L")
    tint_dark = Image.new("RGBA", mask.size, (*shade_color(color, 0.58), 0))
    tint_dark.putalpha(Image.eval(noise, lambda p: 22 if p < 96 else 0))
    tint_dark.putalpha(Image.composite(tint_dark.getchannel("A"), Image.new("L", mask.size, 0), mask))
    layer.alpha_composite(tint_dark)
    tint_light = Image.new("RGBA", mask.size, (*mix_color(color, (255, 255, 255), 0.45), 0))
    tint_light.putalpha(Image.eval(noise, lambda p: 16 if p > 158 else 0))
    tint_light.putalpha(Image.composite(tint_light.getchannel("A"), Image.new("L", mask.size, 0), mask))
    layer.alpha_composite(tint_light)


def draw_text_pill(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, font: ImageFont.ImageFont) -> None:
    x, y = xy
    box = draw.textbbox((0, 0), text, font=font)
    w, h = box[2] - box[0], box[3] - box[1]
    pad_x, pad_y = 7, 4
    draw.rounded_rectangle((x, y, x + w + pad_x * 2, y + h + pad_y * 2), radius=5, fill=(13, 10, 17, 218), outline=(154, 129, 101, 220))
    draw.text((x + pad_x, y + pad_y - 1), text, fill=(246, 226, 186, 255), font=font)


def draw_locator(out: Image.Image, world_mask: Image.Image, country_mask: Image.Image, country_box: tuple[int, int, int, int]) -> None:
    inset_w, inset_h = 170, 104
    x0, y0 = out.width - inset_w - 28, 112
    inset = Image.new("RGBA", (inset_w, inset_h), (16, 13, 20, 232))
    draw = ImageDraw.Draw(inset)
    draw.rounded_rectangle((0, 0, inset_w - 1, inset_h - 1), radius=7, fill=(16, 13, 20, 232), outline=(105, 86, 121, 230))
    # Preserve small islands when shrinking 4096x2048 -> ~150x75 via block-max downsampling.
    tw, th = inset_w - 20, inset_h - 20
    scale = min(tw / world_mask.width, th / world_mask.height)
    nw, nh = max(1, round(world_mask.width * scale)), max(1, round(world_mask.height * scale))
    arr = np.asarray(world_mask)
    ys = np.linspace(0, arr.shape[0], nh + 1, dtype=int)
    xs = np.linspace(0, arr.shape[1], nw + 1, dtype=int)
    small = np.zeros((nh, nw), dtype=np.uint8)
    for r in range(nh):
        y1, y2 = ys[r], max(ys[r] + 1, ys[r + 1])
        row_slice = arr[y1:y2]
        for c in range(nw):
            x1, x2 = xs[c], max(xs[c] + 1, xs[c + 1])
            if row_slice[:, x1:x2].any():
                small[r, c] = 255
    wm = Image.fromarray(small, mode="L")
    land = Image.new("RGBA", wm.size, (84, 76, 92, 225))
    land.putalpha(wm.point(lambda p: 175 if p else 0))
    ox = (inset_w - wm.width) // 2
    oy = (inset_h - wm.height) // 2 + 3
    inset.alpha_composite(land, (ox, oy))
    sx, sy = wm.width / world_mask.width, wm.height / world_mask.height
    x1, y1, x2, y2 = country_box
    rect = (
        ox + round(x1 * sx),
        oy + round(y1 * sy),
        ox + round(x2 * sx),
        oy + round(y2 * sy),
    )
    draw.rectangle(rect, outline=(255, 218, 141, 255), width=2)
    draw.text((10, 8), "World", fill=(216, 195, 161, 255), font=load_caption_font(12))
    out.alpha_composite(inset, (x0, y0))


def draw_scale_bar(out: Image.Image, raw_pixels_per_screen_pixel: float, light_infantry_speed: float) -> None:
    draw = ImageDraw.Draw(out)
    font = load_caption_font(12)
    bar_w = 112
    x0, y0 = 34, out.height - 54
    draw.line((x0, y0, x0 + bar_w, y0), fill=(230, 205, 159, 255), width=3)
    draw.line((x0, y0 - 6, x0, y0 + 6), fill=(230, 205, 159, 255), width=2)
    draw.line((x0 + bar_w, y0 - 6, x0 + bar_w, y0 + 6), fill=(230, 205, 159, 255), width=2)
    draw.text((x0, y0 + 9), "100 miles", fill=(203, 184, 151, 255), font=font)


def make_maps(
    countries: list[dict],
    color_to_province: dict[tuple[int, int, int], int],
    positions: dict[int, tuple[int, int]],
    province_details: dict[int, dict[str, str]],
    world_mask: Image.Image,
    light_infantry_speed: float,
) -> None:
    province_img = Image.open(MOD / "map_data" / "provinces.png").convert("RGB")
    pixels = province_img.load()
    width, height = province_img.size
    province_to_country = {}
    for country in countries:
        for prov in country["provinces"]:
            province_to_country[prov] = country["tag"]
    boxes = {c["tag"]: [width, height, 0, 0] for c in countries}
    masks = {c["tag"]: Image.new("L", (width, height), 0) for c in countries}
    borders = {c["tag"]: Image.new("L", (width, height), 0) for c in countries}
    mask_pixels = {tag: img.load() for tag, img in masks.items()}
    for y in range(height):
        for x in range(width):
            prov = color_to_province.get(pixels[x, y])
            tag = province_to_country.get(prov)
            if not tag:
                continue
            mask_pixels[tag][x, y] = 255
            b = boxes[tag]
            if x < b[0]: b[0] = x
            if y < b[1]: b[1] = y
            if x > b[2]: b[2] = x
            if y > b[3]: b[3] = y
    border_pixels = {tag: img.load() for tag, img in borders.items()}
    for y in range(1, height - 1):
        for x in range(1, width - 1):
            prov = color_to_province.get(pixels[x, y])
            tag = province_to_country.get(prov)
            if not tag:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                other = color_to_province.get(pixels[x + dx, y + dy])
                if other != prov and province_to_country.get(other) == tag:
                    border_pixels[tag][x, y] = 255
                    break
    OUT_MAPS.mkdir(parents=True, exist_ok=True)
    for country in countries:
        tag = country["tag"]
        b = boxes[tag]
        if b[2] <= b[0] or b[3] <= b[1]:
            continue
        pad = 28
        crop = (
            max(0, b[0] - pad),
            max(0, b[1] - pad),
            min(width, b[2] + pad),
            min(height, b[3] + pad),
        )
        mask = masks[tag].crop(crop)
        border = borders[tag].crop(crop)
        neighbor = Image.new("L", mask.size, 0)
        neighbor_px = neighbor.load()
        for yy in range(crop[1], crop[3]):
            for xx in range(crop[0], crop[2]):
                prov = color_to_province.get(pixels[xx, yy])
                other_tag = province_to_country.get(prov)
                lx, ly = xx - crop[0], yy - crop[1]
                if other_tag and other_tag != tag:
                    neighbor_px[lx, ly] = 120
        land_color = atlas_fill_color(country.get("color"))
        bright = color_luma(land_color)
        glow_color = mix_color(land_color, (255, 230, 180), 0.2)
        highlight_color = mix_color(land_color, (255, 255, 255), 0.35)
        border_color = (36, 28, 38) if bright > 0.42 else (220, 202, 165)
        coast_color = mix_color(border_color, (255, 244, 210), 0.18) if bright > 0.42 else mix_color(border_color, (20, 17, 25), 0.35)
        glow = mask.filter(ImageFilter.GaussianBlur(5))
        country_map = Image.new("RGBA", mask.size, (0, 0, 0, 0))
        neighbor_layer = Image.new("RGBA", mask.size, (63, 58, 67, 95))
        neighbor_layer.putalpha(neighbor.filter(ImageFilter.GaussianBlur(0.5)))
        country_map.alpha_composite(neighbor_layer)
        coast_ring = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(27)), mask)
        water_layer = Image.new("RGBA", mask.size, (35, 70, 89, 62))
        water_layer.putalpha(coast_ring.filter(ImageFilter.GaussianBlur(5)).point(lambda p: min(58, p)))
        country_map.alpha_composite(water_layer)
        shadow = mask.filter(ImageFilter.GaussianBlur(11))
        shadow_layer = Image.new("RGBA", mask.size, (0, 0, 0, 130))
        shadow_layer.putalpha(shadow.point(lambda p: min(150, p)))
        country_map.alpha_composite(shadow_layer, (8, 10))
        glow_layer = Image.new("RGBA", mask.size, (*glow_color, 90))
        glow_layer.putalpha(glow)
        land_layer = Image.new("RGBA", mask.size, (*land_color, 255))
        land_layer.putalpha(mask)
        country_map.alpha_composite(glow_layer)
        country_map.alpha_composite(land_layer)
        add_land_texture(country_map, mask, land_color)
        highlight = Image.new("RGBA", mask.size, (*highlight_color, 70))
        highlight.putalpha(mask.filter(ImageFilter.GaussianBlur(1)).point(lambda p: int(p * 0.22)))
        country_map.alpha_composite(highlight)
        line_layer = Image.new("RGBA", mask.size, (*border_color, 0))
        line_layer.putalpha(border.point(lambda p: 170 if p else 0))
        country_map.alpha_composite(line_layer)
        coastline = mask.filter(ImageFilter.FIND_EDGES)
        coast_layer = Image.new("RGBA", mask.size, (*coast_color, 0))
        coast_layer.putalpha(coastline.point(lambda p: 230 if p else 0))
        country_map.alpha_composite(coast_layer)
        draw = ImageDraw.Draw(country_map)
        scale_base = max(mask.size) / 620
        marker = max(5, round(7 * scale_base))
        city_count = 0
        holy_count = 0
        capital_xy = None
        for prov in country["provinces"]:
            pos = positions.get(prov)
            if not pos:
                continue
            x, y = pos[0] - crop[0], pos[1] - crop[1]
            if prov == country["capital_id"]:
                draw_star(draw, x, y, marker + 5)
                capital_xy = (x, y)
                continue
            detail = province_details.get(prov, {})
            if detail.get("holy_site"):
                draw_diamond(draw, x, y, marker + 2)
                holy_count += 1
            rank = detail.get("rank", "")
            if rank in {"city", "city_metropolis"}:
                draw_city(draw, x, y, marker, rank == "city_metropolis")
                city_count += 1
        resample = getattr(Image.Resampling, "LANCZOS", Image.LANCZOS)
        map_box = (42, 100, CANVAS_SIZE[0] - 42, CANVAS_SIZE[1] - 82)
        fit_w = map_box[2] - map_box[0]
        fit_h = map_box[3] - map_box[1]
        scale = min(fit_w / max(1, country_map.width), fit_h / max(1, country_map.height))
        scaled_size = (
            max(1, round(country_map.width * scale)),
            max(1, round(country_map.height * scale)),
        )
        country_map = country_map.resize(scaled_size, resample)
        out = Image.new("RGBA", CANVAS_SIZE, (0, 0, 0, 0))
        draw_panel_background(out)
        paste_x = map_box[0] + (fit_w - country_map.width) // 2
        paste_y = map_box[1] + (fit_h - country_map.height) // 2
        out.alpha_composite(country_map, (paste_x, paste_y))
        if capital_xy and country.get("capital"):
            sx = country_map.width / max(1, mask.width)
            sy = country_map.height / max(1, mask.height)
            label_x = paste_x + round(capital_xy[0] * sx) + 14
            label_y = paste_y + round(capital_xy[1] * sy) - 23
            label_x = min(max(24, label_x), CANVAS_SIZE[0] - 210)
            label_y = min(max(94, label_y), CANVAS_SIZE[1] - 96)
            draw_text_pill(ImageDraw.Draw(out), (label_x, label_y), country["capital"], load_caption_font(13))
        draw_map_title(out, country)
        draw_locator(out, world_mask, masks[tag], tuple(b))
        raw_per_screen = max(1, mask.width / max(1, country_map.width))
        draw_scale_bar(out, raw_per_screen, light_infantry_speed)
        draw_legend(out, country)
        draw_frame(out)
        out.save(OUT_MAPS / f"{country['slug'].lower()}.png")


# Flags the game composes from parts. Many of those parts belong to the base game or to another mod
# and may not appear on the wiki, so these are redrawn here: the realm's own colors, plain
# geometry, and at most one emblem made for Omniluxia. Values: field, second color, shapes, emblem.
CREAM, GOLD, SILVER = (245, 232, 202), (235, 190, 79), (206, 208, 212)
GREEN, BONE, BROWN, NAVY, OLD_GOLD, RED = (44, 92, 48), (232, 224, 204), (104, 66, 38), (24, 38, 82), (222, 172, 60), (140, 32, 34)
COMPOSED_FLAGS = {
    "SA1": ((29, 72, 63), (39, 44, 49), [("half",), ("diamond", .30, .5, .17, CREAM), ("diamond", .70, .5, .17, GOLD)], None),
    "SAA": ((87, 29, 66), GOLD, [("ring", .5, .5, .40, GOLD), ("ring", .5, .5, .30, GOLD), ("star", .5, .5, .19, 12, GOLD)], None),
    "HOB": ((168, 134, 40), RED, [("teeth", 8, RED)], None),
    "SG5": ((26, 97, 80), GOLD, [("bar", .38, .62, GOLD)], None),
    "LFB": (GREEN, OLD_GOLD, [], ("ce_forest_elves_07.dds", BONE, GREEN, 1.0, False)),
    "LFA": (GREEN, OLD_GOLD, [], ("ce_forest_elves_09.dds", OLD_GOLD, BROWN, .82, False)),
    "JMN": ((86, 40, 191), (238, 236, 228), [("slope",), ("star", .70, .30, .19, 11, SILVER), ("star", .30, .70, .19, 11, (86, 40, 191))], None),
    "AS3": ((26, 55, 95), (137, 35, 44), [("side",), ("star", .5, .5, .27, 8, GOLD)], None),
    "VGK": ((48, 141, 87), (192, 12, 14), [], ("ce_bhaxnmrectem_01.dds", (40, 70, 150), BONE, 1.0, False)),
    "DE3": (NAVY, BONE, [], ("ce_high_elves_09.dds", OLD_GOLD, BONE, 1.0, True)),
    "ZAK": ((107, 27, 39), (246, 174, 0), [("star", .5, .5, .38, 16, (246, 174, 0)), ("disc", .5, .5, .17, (255, 226, 149))], None),
}


def composed_flag(tag: str) -> Image.Image:
    field, second, shapes, emblem = COMPOSED_FLAGS[tag]
    n = 1024
    img = Image.new("RGBA", (n, n), (*field, 255))
    draw = ImageDraw.Draw(img)

    def circle(x, y, r):
        return ((x - r) * n, (y - r) * n, (x + r) * n, (y + r) * n)

    for kind, *a in shapes:
        if kind == "half":
            draw.rectangle((0, n / 2, n, n), fill=second)
        elif kind == "side":
            draw.rectangle((n / 2, 0, n, n), fill=second)
        elif kind == "slope":
            draw.polygon([(0, 0), (0, n), (n, n)], fill=second)
        elif kind == "bar":
            draw.rectangle((0, a[0] * n, n, a[1] * n), fill=a[2])
        elif kind == "ring":
            draw.ellipse(circle(*a[:3]), outline=a[3], width=26)
        elif kind == "disc":
            draw.ellipse(circle(*a[:3]), fill=a[3], outline=field, width=18)
        elif kind == "diamond":
            x, y, r, color = a
            draw.polygon([((x + dx * r) * n, (y + dy * r) * n) for dx, dy in ((0, -1.3), (1, 0), (0, 1.3), (-1, 0))], fill=color)
        elif kind == "star":
            x, y, r, points, color = a
            corners = []
            for i in range(points * 2):
                reach, turn = r if i % 2 == 0 else r * .56, math.pi * i / points - math.pi / 2
                corners.append(((x + math.cos(turn) * reach) * n, (y + math.sin(turn) * reach) * n))
            draw.polygon(corners, fill=color)
        elif kind == "teeth":
            step = n / a[0]
            for i in range(a[0]):
                draw.polygon([(i * step, 0), ((i + 1) * step, 0), ((i + .5) * step, step * .8)], fill=a[1])
                draw.polygon([(i * step, n), ((i + 1) * step, n), ((i + .5) * step, n - step * .8)], fill=a[1])
    if emblem:
        name, main, detail, scale, flip = emblem
        mask = Image.open(MOD / "gfx" / "coat_of_arms" / "colored_emblems" / name).convert("RGBA")
        size = round(n * scale)
        mask = np.asarray(mask.resize((size, size), Image.Resampling.LANCZOS), np.float32) / 255
        mask = mask[:, ::-1] if flip else mask
        mix = mask[..., 1:2]  # green picks the second color, blue is shading around a neutral half
        color = (np.array(main) * (1 - mix) + np.array(detail) * mix) * (0.55 + 0.9 * mask[..., 2:3])
        layer = np.dstack([np.clip(color, 0, 255), mask[..., 3] * 255]).astype(np.uint8)
        img.alpha_composite(Image.fromarray(layer, "RGBA"), ((n - size) // 2, (n - size) // 2))
    return img.resize((256, 256), Image.Resampling.LANCZOS)


def copy_flags(countries: list[dict], flags: dict[str, dict]) -> None:
    OUT_FLAGS.mkdir(parents=True, exist_ok=True)
    source_dirs = [
        MOD / "gfx" / "coat_of_arms" / "textured_emblems",
        MOD / "gfx" / "coat_of_arms" / "colored_emblems",
        MOD / "gfx" / "coat_of_arms" / "patterns",
    ]
    for country in countries:
        if country["tag"] in COMPOSED_FLAGS:
            composed_flag(country["tag"]).save(OUT_FLAGS / f"{country['slug'].lower()}.png")
            continue
        flag = flags.get(country["tag"], {})
        tex = flag.get("texture")
        src = next((d / tex for d in source_dirs if tex and (d / tex).exists()), None)
        if src:
            img = Image.open(src).convert("RGBA")
            img.thumbnail((520, 520))
        else:
            img = Image.new("RGBA", (256, 256), (34, 25, 43, 255))
            draw = ImageDraw.Draw(img)
            draw.rectangle((12, 12, 244, 244), outline=(178, 129, 63, 255), width=4)
            draw.rectangle((28, 28, 228, 228), outline=(245, 207, 149, 180), width=1)
            draw.text((128, 118), country["tag"], fill=(245, 207, 149, 255), anchor="mm")
        img.save(OUT_FLAGS / f"{country['slug'].lower()}.png")


def parse_countries(loc: dict[str, str], province_names: dict[int, str], culture_levies, levies):
    countries = []
    for tag, block in parse_blocks(MOD / "setup" / "main" / "02_countries.txt"):
        name = DISPLAY_NAME_FIXES.get(tag, loc.get(tag, tag))
        cap = re.search(r"capital\s*=\s*(\d+)", block)
        own = re.search(r"own_control_core\s*=\s*\{([^}]*)\}", block, re.S)
        provinces = [int(x) for x in re.findall(r"\d+", own.group(1))] if own else []
        culture = re.search(r"primary_culture\s*=\s*([A-Za-z0-9_]+)", block)
        religion = re.search(r"religion\s*=\s*([A-Za-z0-9_]+)", block)
        government = re.search(r"government\s*=\s*([A-Za-z0-9_]+)", block)
        levy_name = culture_levies.get(culture.group(1) if culture else "")
        countries.append({
            "tag": tag,
            "name": name,
            "slug": SLUG_OVERRIDES.get(tag, slugify(name)),
            "capital_id": int(cap.group(1)) if cap else None,
            "capital": province_names.get(int(cap.group(1)), cap.group(1)) if cap else "Unknown",
            "culture": culture.group(1) if culture else "unknown",
            "religion": religion.group(1) if religion else "unknown",
            "government": government.group(1) if government else "unknown",
            "provinces": provinces,
            "levy": levy_name or "unknown",
            "levy_summary": levy_summary(levies.get(levy_name, [])) if levy_name in levies else "Unknown",
            "color": None,
        })
    return sorted(countries, key=lambda c: len(c["provinces"]), reverse=True)


def panel(country: dict) -> str:
    slug = country["slug"].lower()
    return f"""<section class="nation-panel" data-country-tag="{country['tag']}">
  <figure>
    <img src="https://raw.githubusercontent.com/wiki/dementive/Chronicles-of-Omniluxia/site/assets/flags/{slug}.png" alt="Flag of {country['name']}">
    <figcaption>{country['name']} flag</figcaption>
  </figure>
  <dl>
    <dt>Capital</dt><dd>{country['capital']}</dd>
    <dt>Government</dt><dd>{pretty_key(country['government'])}</dd>
    <dt>Primary Culture</dt><dd>{pretty_key(country['culture'])}</dd>
    <dt>Faith</dt><dd>{pretty_key(country['religion'])}</dd>
    <dt>Realm in 1000 LC</dt><dd>{len(country['provinces'])} recorded territories</dd>
    <dt>Recorded Levy</dt><dd>{country['levy_summary']}</dd>
  </dl>
</section>

<figure class="country-map">
  <img src="https://raw.githubusercontent.com/wiki/dementive/Chronicles-of-Omniluxia/site/assets/maps/countries/{slug}.png" alt="Map silhouette of {country['name']}">
  <figcaption>The realm in 1000 LC, with territorial borders, capital, cities, holy sites, neighboring states, locator inset, and mileage scale.</figcaption>
</figure>"""


def is_new_world_country(country: dict, province_region: dict[int, str], province_area: dict[int, str]) -> bool:
    capital_id = country.get("capital_id")
    region = province_region.get(capital_id, "")
    area = province_area.get(capital_id, "")
    return bool(NEW_WORLD_TAG_RE.match(country["tag"]) or "new_world" in region or "new_world" in area)


def cleanup_excluded_countries(countries: list[dict]) -> None:
    start = "<!-- country-data:start -->"
    end = "<!-- country-data:end -->"
    for country in countries:
        slug = country["slug"].lower()
        for asset_root in (OUT_MAPS, OUT_FLAGS, PREVIEW / "assets" / "maps" / "countries", PREVIEW / "assets" / "flags"):
            path = asset_root / f"{slug}.png"
            if path.exists():
                path.unlink()

        preview_page = PREVIEW / f"{slug}.html"
        if preview_page.exists():
            preview_page.unlink()

        page = ROOT / f"{country['slug']}.md"
        if not page.exists():
            continue
        text = page.read_text(encoding="utf-8")
        if start not in text or end not in text:
            continue
        stripped = re.sub(f"\n?{re.escape(start)}.*?{re.escape(end)}\n?", "\n", text, flags=re.S).strip() + "\n"
        if "is an important starting country in Omniluxia" in stripped and "Its levy composition follows" in stripped:
            page.unlink()
        else:
            page.write_text(stripped, encoding="utf-8")


def upsert_page(country: dict) -> None:
    path = ROOT / f"{country['slug']}.md"
    block = panel(country)
    start = "<!-- country-data:start -->"
    end = "<!-- country-data:end -->"
    wrapped = f"{start}\n{block}\n{end}"
    if path.exists():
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
    else:
        text = f"""# {country['name']}

{wrapped}

## Overview

**{country['name']}** is an important starting country in Omniluxia. It begins with **{len(country['provinces'])}** controlled provinces, the capital at **{country['capital']}**, and a political identity shaped by its {pretty_key(country['culture'])} culture and {pretty_key(country['religion'])} faith.

## Military

Its levy composition follows the **{pretty_key(country['levy'])}** template: {country['levy_summary']}.

*See also: [Countries](Countries).*
"""
    path.write_text(text, encoding="utf-8")


def main() -> None:
    loc = parse_localization()
    province_names = parse_province_names()
    cultures = parse_cultures()
    levies = parse_levies()
    flags = parse_flags()
    color_to_province = parse_definitions()
    positions = parse_positions()
    province_details = parse_province_details()
    province_area, province_region, sea_provinces = parse_area_regions()
    world_mask = make_world_mask(color_to_province, sea_provinces)
    light_infantry_speed = parse_light_infantry_speed()
    all_countries = parse_countries(loc, province_names, cultures, levies)
    new_world_countries = [c for c in all_countries if is_new_world_country(c, province_region, province_area)]
    old_world_countries = [c for c in all_countries if not is_new_world_country(c, province_region, province_area)]
    cleanup_excluded_countries(new_world_countries)
    by_tag = {c["tag"]: c for c in old_world_countries}
    important = [by_tag[tag] for tag in MUST_INCLUDE if tag in by_tag and tag in flags]
    seen = {c["tag"] for c in important}
    important.extend(c for c in old_world_countries if c["tag"] in flags and c["tag"] not in seen)
    important = important[:MAX_COUNTRIES]
    for country in important:
        country["color"] = flags.get(country["tag"], {}).get("color")
        country["city_count"] = sum(
            1 for prov in country["provinces"]
            if province_details.get(prov, {}).get("rank") in {"city", "city_metropolis"}
        )
        country["holy_count"] = sum(
            1 for prov in country["provinces"]
            if province_details.get(prov, {}).get("holy_site")
        )
        country["area"] = pretty_place(province_area.get(country["capital_id"]))
        country["region"] = pretty_place(province_region.get(country["capital_id"]))
    copy_flags(important, flags)
    make_maps(important, color_to_province, positions, province_details, world_mask, light_infantry_speed)
    for country in important:
        upsert_page(country)
    print(f"generated {len(important)} country pages/panels")


if __name__ == "__main__":
    main()
