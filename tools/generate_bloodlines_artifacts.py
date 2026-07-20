#!/usr/bin/env python3
from __future__ import annotations

import html
import os
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MOD = Path(os.environ.get(
    "OMNILUXIA_MOD",
    Path.home() / "Documents" / "Paradox Interactive" / "Imperator" / "mod" / "Omniluxia",
))
ICON_OUT = ROOT / "site" / "assets" / "icons" / "bloodlines"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="ignore")


def blocks(text: str):
    for m in re.finditer(r"(?m)^\s*([A-Za-z0-9_]+)\s*=\s*\{", text):
        start = m.end()
        depth = 1
        i = start
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        yield m.group(1), text[start:i - 1]


def named_block(text: str, name: str) -> str:
    m = re.search(rf"{re.escape(name)}\s*=\s*\{{", text)
    if not m:
        return ""
    start = m.end()
    depth = 1
    i = start
    while i < len(text) and depth:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    return text[start:i - 1]


def loc_map(paths: list[Path]) -> dict[str, str]:
    out = {}
    for path in paths:
        if not path.exists():
            continue
        text = read(path)
        for m in re.finditer(r'^\s*([A-Za-z0-9_.\-]+):(?:0)?\s+"((?:[^"\\]|\\.)*)"', text, re.M):
            out[m.group(1)] = m.group(2).replace("\\n", "\n")
    return out


def clean_loc(text: str) -> str:
    text = re.sub(r"#(?:[A-Za-z]+|[!EGRY])\s*", "", text)
    text = text.replace("#!", "")
    text = re.sub(r"@[A-Za-z0-9_]+!", "", text)
    return re.sub(r"\s+", " ", text).strip()


def pretty_key(key: str) -> str:
    return key.replace("_", " ").replace("happyness", "happiness").title()


def value(v: str) -> str:
    try:
        n = float(v)
    except ValueError:
        return v
    if abs(n) < 1 and n != 0:
        return f"{n * 100:.0f}%"
    if n.is_integer():
        return str(int(n))
    return str(n)


def parse_effects(block: str) -> dict[str, list[str]]:
    effects = {"Character": [], "Country": [], "Province": [], "Unit": []}
    for key, val in re.findall(r"(?m)^\s*(prominence|martial|finesse|charisma|zeal)\s*=\s*([A-Za-z0-9_.\-]+)", block):
        effects["Character"].append(f"{pretty_key(key)} {value(val)}")
    for label, section in [("Country", "country"), ("Province", "province"), ("Unit", "unit")]:
        section_body = named_block(block, section)
        if not section_body:
            continue
        for key, val in re.findall(r"(?m)^\s*([A-Za-z0-9_]+)\s*=\s*([A-Za-z0-9_.\-]+)", section_body):
            effects[label].append(f"{pretty_key(key)} {value(val)}")
    return effects


def effect_text(effects: dict[str, list[str]]) -> str:
    pieces = []
    for label in ["Character", "Country", "Province", "Unit"]:
        if effects[label]:
            pieces.append(f"<strong>{label}:</strong> " + ", ".join(effects[label]))
    return "<br>".join(pieces) if pieces else "No mechanical effects found."


def icon_for(trait: str) -> str:
    src = MOD / "gfx" / "interface" / "icons" / "traits" / f"{trait}.dds"
    if not src.exists():
        return ""
    ICON_OUT.mkdir(parents=True, exist_ok=True)
    dst = ICON_OUT / f"{trait}.png"
    img = Image.open(src).convert("RGBA")
    img.thumbnail((72, 72))
    img.save(dst)
    return f'<img class="bloodline-icon" src="assets/icons/bloodlines/{trait}.png" alt="">'


def generate_bloodlines() -> None:
    loc = loc_map([MOD / "localization" / "english" / "traits_royalblood_l_english.yml"])
    trait_text = read(MOD / "common" / "traits" / "00_status_bloodlines.txt")
    rows = []
    for key, block in blocks(trait_text):
        if re.search(r"^\s*type\s*=\s*status", block, re.M) is None:
            continue
        name = clean_loc(loc.get(key, pretty_key(key)))
        desc = clean_loc(loc.get(f"{key}_desc", "No description found in localization."))
        rows.append((name, key, desc, parse_effects(block)))
    rows.sort(key=lambda r: r[0].lower())
    parts = [
        "# Bloodlines",
        "",
        "Bloodlines are inherited status traits carried by legendary dynasties, founders, prophets, conquerors, and sacred lineages. This index uses the game data for each trait's description and mechanical effects.",
        "",
        '<div class="data-list bloodline-list">',
    ]
    for name, key, desc, effects in rows:
        parts.append(
            f'<article class="data-entry">{icon_for(key)}<div>'
            f"<h2>{html.escape(name)}</h2>"
            f'<p class="data-key"><code>{html.escape(key)}</code></p>'
            f"<p>{html.escape(desc)}</p>"
            f'<p class="mechanics">{effect_text(effects)}</p>'
            "</div></article>"
        )
    parts += [
        "</div>",
        "",
        "*See also: [Artifacts and Holy Site Items](Artifacts-and-Holy-Site-Items), [Important Characters](Important-Characters), and [Countries](Countries).*",
    ]
    (ROOT / "Bloodlines.md").write_text("\n".join(parts) + "\n", encoding="utf-8")


def parse_treasures():
    text = read(MOD / "setup" / "main" / "02_treasures.txt")
    out = []
    for m in re.finditer(r"(?m)^\s*(\d+)\s*=\s*\{\s*#\s*([^\r\n]+)", text):
        num = m.group(1)
        comment = m.group(2).strip()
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
        key = re.search(r'key\s*=\s*"([^"]+)"', block)
        effects = {"Character": [], "Country": [], "Province": [], "Unit": []}
        state = named_block(block, "state_modifier")
        if state:
            for eff_key, eff_val in re.findall(r"(?m)^\s*([A-Za-z0-9_]+)\s*=\s*([A-Za-z0-9_.\-]+)", state):
                effects["Province"].append(f"{pretty_key(eff_key)} {value(eff_val)}")
        out.append((int(num), comment, key.group(1) if key else "", effects))
    return out


def generate_artifacts() -> None:
    loc = loc_map([
        MOD / "localization" / "english" / "choo_items_l_english.yml",
        MOD / "localization" / "english" / "treasures_l_english.yml",
        MOD / "localization" / "english" / "treasure_l_english.yml",
    ])
    skip_prefixes = (
        "item_category_",
        "item_rarity_",
        "item_events.",
        "item_is_",
    )
    skip_exact = {
        "item_always_can_be_unequiped",
    }
    item_keys = sorted(
        k for k in loc
        if k.startswith("item_")
        and not k.endswith(("_desc", "_modifier", "_tt", "_tooltip", "_triggered_modifier"))
        and f"{k}_desc" in loc
        and not k.startswith(skip_prefixes)
        and k not in skip_exact
    )
    treasure_rows = parse_treasures()
    parts = [
        "# Artifacts and Holy Site Items",
        "",
        "This index covers character artifacts and holy-site treasures. Artifact artwork is intentionally omitted; entries list the in-game description and powers in text form.",
        "",
        "## Character Artifacts",
        "",
        '<div class="data-list artifact-list">',
    ]
    for key in item_keys:
        name = clean_loc(loc[key])
        desc = clean_loc(loc.get(f"{key}_desc", "No description found in localization."))
        if key.endswith("_modifier") or not desc:
            continue
        parts.append(
            f'<article class="data-entry"><div><h2>{html.escape(name)}</h2>'
            f'<p class="data-key"><code>{html.escape(key)}</code></p>'
            f"<p>{html.escape(desc)}</p></div></article>"
        )
    parts += ["</div>", "", "## Holy Site Treasures", "", '<div class="data-list artifact-list">']
    for num, comment, key, effects in treasure_rows:
        name = clean_loc(loc.get(key, comment))
        desc = clean_loc(loc.get(f"{key}_desc", "Holy-site treasure. No long description found in localization."))
        parts.append(
            f'<article class="data-entry"><div><h2>{html.escape(name)}</h2>'
            f'<p class="data-key"><code>{html.escape(key)}</code> · Treasure #{num}</p>'
            f"<p>{html.escape(desc)}</p>"
            f'<p class="mechanics">{effect_text(effects)}</p></div></article>'
        )
    parts += [
        "</div>",
        "",
        "*See also: [Items](Items), [Item Instructions](Item-Instructions), [Bloodlines](Bloodlines), [Religions](Religions), and [Magic](Magic).*",
    ]
    (ROOT / "Artifacts-and-Holy-Site-Items.md").write_text("\n".join(parts) + "\n", encoding="utf-8")


def main() -> None:
    generate_bloodlines()
    generate_artifacts()
    print("generated bloodline and artifact indexes")


if __name__ == "__main__":
    main()
