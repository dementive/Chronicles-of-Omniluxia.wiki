#!/usr/bin/env python3
from __future__ import annotations

import html
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD = Path(os.environ.get(
    "OMNILUXIA_MOD",
    Path.home() / "Documents" / "Paradox Interactive" / "Imperator" / "mod" / "Omniluxia",
))
EXCLUDED_WONDER_KEYS = {
    # Temporarily withheld while the New World rework is in progress.
    "emberforge_bastion",
    "tideward_sanctum",
    "heartspore_colossus",
    "skyloom_spire",
    "deepstone_vault",
    "shadowmoon_ziggurat",
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="ignore")


def active_text(path: Path) -> str:
    return re.sub(r"(?m)^\s*#DLC2#\s*", "", read_text(path))


def clean_loc(text: str) -> str:
    text = re.sub(r"#(?:[A-Z!a-z0-9_]+)?", "", text)
    text = re.sub(r"@[A-Za-z0-9_]+!", "", text)
    text = re.sub(r"\$([A-Za-z0-9_]+)(?:\|[^$]+)?\$", r"\1", text)
    return text.replace("\\n", " ").strip()


def parse_localization() -> dict[str, str]:
    loc: dict[str, str] = {}
    for path in (MOD / "localization").rglob("*.yml"):
        for m in re.finditer(r'^\s*([A-Za-z0-9_.\-]+):(?:\d+)?\s+"((?:[^"\\]|\\.)*)"', read_text(path), re.M):
            loc[m.group(1)] = clean_loc(m.group(2))
    return loc


def pretty_key(key: str) -> str:
    return key.replace("_", " ").replace("-", " ").title()


def localized(loc: dict[str, str], key: str) -> str:
    if key in loc:
        return loc[key]
    allowed = loc.get(f"allow_{key}")
    if allowed:
        m = re.search(r"selection of\s+(.+?)\s+Great Wonder effect", allowed)
        if m:
            return m.group(1)
    return pretty_key(key.removeprefix("gw_effect_"))


def find_block(text: str, name: str, start: int = 0) -> tuple[str, int] | tuple[None, int]:
    m = re.search(rf"(?m)(?:^|\s){re.escape(name)}\s*=\s*\{{", text[start:])
    if not m:
        return None, -1
    pos = start + m.end()
    depth = 1
    i = pos
    while i < len(text) and depth:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    return text[pos:i - 1], i


def iter_blocks(text: str, key_pattern: str):
    for m in re.finditer(rf"(?m)^\s*({key_pattern})\s*=\s*\{{", text):
        key = m.group(1)
        pos = m.end()
        depth = 1
        i = pos
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        yield key, text[pos:i - 1]


def parse_province_names(loc: dict[str, str]) -> dict[int, str]:
    names: dict[int, str] = {}
    for path in (MOD / "setup" / "provinces").glob("*.txt"):
        for m in re.finditer(r"(?m)^\s*(\d+)\s*=\s*\{\s*#\s*([^\r\n]+)", active_text(path)):
            names[int(m.group(1))] = m.group(2).strip()
    for key, value in loc.items():
        if re.fullmatch(r"PROV\d+", key):
            names.setdefault(int(key[4:]), value)
    return names


def parse_country_names(loc: dict[str, str]) -> dict[int, str]:
    owners: dict[int, str] = {}
    text = active_text(MOD / "setup" / "main" / "02_countries.txt")
    for tag, block in iter_blocks(text, r"[A-Z][A-Z0-9]{2}"):
        name = loc.get(tag, tag)
        own_block, _ = find_block(block, "own_control_core")
        if not own_block:
            continue
        for pid in re.findall(r"\b\d+\b", own_block):
            owners[int(pid)] = name
    return owners


def parse_wonder_locations(text: str) -> dict[int, int]:
    provinces, _ = find_block(text, "provinces")
    locations: dict[int, int] = {}
    if not provinces:
        return locations
    for province, block in iter_blocks(provinces, r"\d+"):
        gw = re.search(r"\bgreat_work\s*=\s*(\d+)", block)
        if gw:
            locations[int(gw.group(1))] = int(province)
    return locations


def parse_great_works(text: str) -> list[dict]:
    manager, _ = find_block(text, "great_work_manager")
    database, _ = find_block(manager or "", "great_works_database")
    works = []
    for gw_id, block in iter_blocks(database or "", r"\d+"):
        key_match = re.search(r'key\s*=\s*"([^"]+)"', block)
        if not key_match or key_match.group(1) in EXCLUDED_WONDER_KEYS:
            continue
        name_block, _ = find_block(block, "great_work_name")
        name_key = ""
        if name_block:
            name_match = re.search(r'name\s*=\s*"([^"]+)"', name_block)
            name_key = name_match.group(1) if name_match else ""
        effects_block, _ = find_block(block, "great_work_effect_selections")
        effects = re.findall(r'great_work_effect\s*=\s*"([^"]+)"', effects_block or "")
        tiers = re.findall(r'great_work_effect_tier\s*=\s*"?(gw_effect_tier_\d+)"?', effects_block or "")
        works.append({
            "id": int(gw_id),
            "key": key_match.group(1),
            "name_key": name_key,
            "category": re.search(r'great_work_category\s*=\s*"([^"]+)"', block).group(1),
            "modules": re.findall(r'great_work_module\s*=\s*"([^"]+)"', block),
            "effects": list(zip(effects, tiers)),
        })
    return sorted(works, key=lambda w: w["id"])


def parse_modifier_block(block: str) -> list[tuple[str, str]]:
    rows = []
    for key, value in re.findall(r"(?m)^\s*([A-Za-z0-9_]+)\s*=\s*(-?[0-9.]+)", block):
        rows.append((pretty_key(key), format_value(key, float(value))))
    return rows


def format_value(key: str, value: float) -> str:
    pct_words = (
        "modifier", "output", "happiness", "speed", "discipline", "investment",
        "commerce", "tax", "growth", "cost", "morale", "food", "experience",
        "recovery", "monthly", "population", "civilization", "drill",
    )
    if abs(value) < 1 and any(word in key for word in pct_words):
        return f"{value:+.0%}"
    if value.is_integer():
        return f"{value:+.0f}"
    return f"{value:+g}"


def parse_effects(loc: dict[str, str]) -> dict[tuple[str, str], dict]:
    parsed: dict[tuple[str, str], dict] = {}
    for path in (MOD / "common" / "great_work_effects").glob("*.txt"):
        text = read_text(path)
        for effect, block in iter_blocks(text, r"gw_effect_[A-Za-z0-9_]+"):
            tiers_body, _ = find_block(block, "great_work_tier_effect_modifiers")
            for tier_key, tier_block in iter_blocks(tiers_body or "", rf"{effect}_tier_\d+"):
                tier = re.search(r"\bgreat_work_effect_tier\s*=\s*(gw_effect_tier_\d+)", tier_block)
                if not tier:
                    continue
                scopes = []
                for block_name, label in (
                    ("country_modifier", "Country"),
                    ("state_modifier", "State"),
                    ("province_modifier", "Province"),
                    ("character_modifier", "Character"),
                    ("unit_modifier", "Unit"),
                ):
                    mod_block, _ = find_block(tier_block, block_name)
                    rows = parse_modifier_block(mod_block or "")
                    if rows:
                        scopes.append((label, rows))
                tooltip = re.search(r"tier_modifier_tooltip_override\s*=\s*([A-Za-z0-9_]+)", tier_block)
                parsed[(effect, tier.group(1))] = {
                    "name": localized(loc, effect),
                    "tier": tier.group(1),
                    "scopes": scopes,
                    "tooltip": loc.get(tooltip.group(1), "") if tooltip else "",
                    "tier_key": tier_key,
                }
    return parsed


def effect_summary(effect: dict | None) -> str:
    if not effect:
        return "Effect data not found in the current Great Wonder effect files."
    tier_name = effect["tier"].replace("gw_effect_tier_", "Tier ")
    parts = [f"<strong>{html.escape(effect['name'])}</strong> ({tier_name})"]
    if effect["tooltip"]:
        parts.append(html.escape(effect["tooltip"]))
    for scope, rows in effect["scopes"]:
        formatted = ", ".join(f"{html.escape(name)} {html.escape(value)}" for name, value in rows)
        parts.append(f"<strong>{scope}:</strong> {formatted}")
    return "<br>".join(parts)


def write_page() -> None:
    loc = parse_localization()
    setup = active_text(MOD / "setup" / "main" / "00_great_works.txt")
    locations = parse_wonder_locations(setup)
    province_names = parse_province_names(loc)
    country_names = parse_country_names(loc)
    effects = parse_effects(loc)
    works = parse_great_works(setup)

    lines = [
        "# Great Wonders",
        "",
        "Great Wonders are the completed ancient monuments known to stand in 1000 LC. Each entry records the wonder's province, the realm holding it where known, its architectural form, and the qualities attributed to it. Search by monument, location, realm, or quality, or compare buildings with pyramids.",
        "",
        '<div class="data-list wonder-list">',
    ]
    for work in works:
        province_id = locations.get(work["id"])
        province = province_names.get(province_id, f"Province {province_id}") if province_id else "Unknown province"
        owner = country_names.get(province_id, "No realm recorded in 1000 LC") if province_id else "No realm recorded in 1000 LC"
        category = localized(loc, work["category"]).rstrip("s")
        name = localized(loc, work["name_key"])
        module_names = ", ".join(localized(loc, module) for module in work["modules"]) or "No architectural form recorded"
        selected = [
            effect_summary(effects.get((effect_key, tier_key)))
            for effect_key, tier_key in work["effects"]
        ]
        effect_text = "<br><br>".join(selected) if selected else "No attributed quality is recorded."

        lines.extend([
            '<article class="data-entry">',
            f"<h2>{html.escape(name)}</h2>",
            f'<p class="data-key">{html.escape(category)} · {html.escape(province)} · {html.escape(owner)}</p>',
            f"<p>An ancient Great Wonder standing in {html.escape(province)}. Its recorded architectural form is {html.escape(module_names)}.</p>",
            f'<p class="mechanics">{effect_text}</p>',
            "</article>",
        ])
    lines.extend([
        "</div>",
        "",
        "*See also: [Artifacts and Holy Site Items](Artifacts-and-Holy-Site-Items), [Items](Items), [Countries](Countries), and [Magic](Magic).*",
        "",
    ])
    (ROOT / "Great-Wonders.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    write_page()
