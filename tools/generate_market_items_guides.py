from __future__ import annotations

import argparse
import html
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD = Path(os.environ.get(
    "OMNILUXIA_MOD",
    Path.home() / "Documents" / "Paradox Interactive" / "Imperator" / "mod" / "Omniluxia",
))

ITEM_SLOTS = [
    ("Weapon", "Weapons", "Melee and battlefield weapons that primarily improve army offense."),
    ("Ranged Weapon", "Ranged Weapons", "Bows and other ranged designs that primarily improve ranged offense."),
    ("Armor", "Armor", "Protective equipment that primarily improves unit defense and character health."),
    ("Shield", "Shields", "Defensive designs for the shield slot."),
    ("Emblem", "Emblems", "Realm emblems that improve command or army-wide qualities."),
    ("Trinket", "Trinkets", "Personal accessories that improve character attributes or development."),
]
RARITIES = ["Common", "Uncommon", "Rare"]


def catalogue_name(category: str, rarity: str) -> str:
    plural = next(plural for label, plural, _ in ITEM_SLOTS if label == category)
    return f"{rarity} {plural}"


def catalogue_stem(category: str, rarity: str) -> str:
    plural = next(plural for label, plural, _ in ITEM_SLOTS if label == category)
    return f"Items-{plural.replace(' ', '-')}-{rarity}"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="ignore")


def loc_map(paths: list[Path]) -> dict[str, str]:
    out = {}
    for path in paths:
        if not path.exists():
            continue
        for m in re.finditer(r'^\s*([A-Za-z0-9_.\-]+):(?:0)?\s+"((?:[^"\\]|\\.)*)"', read(path), re.M):
            out[m.group(1)] = m.group(2).replace("\\n", "\n")
    return out


def clean_loc(text: str) -> str:
    text = re.sub(r"#(?:[A-Za-z]+|[EGRY])\s*", "", text)
    text = text.replace("#!", " ")
    text = re.sub(r"@[A-Za-z0-9_]+!", "", text)
    text = re.sub(r"\[ROOT\.[^\]]+\]", "the selected character", text)
    text = re.sub(r"\[SCOPE\.[^\]]+\]", "the selected character", text)
    text = re.sub(r"\s+", " ", text).strip()
    return re.sub(r"\s+([,.;:])", r"\1", text)


def pretty_key(key: str) -> str:
    return key.replace("_", " ").replace("happyness", "happiness").title()


def category_label(key: str) -> str:
    labels = {
        "item_weapon": "Weapon",
        "item_weapon_ranged": "Ranged Weapon",
        "item_armour": "Armor",
        "item_shield": "Shield",
        "item_emblem": "Emblem",
        "item_trinket": "Trinket",
    }
    return labels.get(key, pretty_key(key.removeprefix("item_")))


def rarity_label(key: str) -> str:
    key = key.removeprefix("item_")
    labels = {
        "common_rarity": "Common",
        "uncommon_rarity": "Uncommon",
        "rare_rarity": "Rare",
    }
    return labels.get(key, pretty_key(key.removesuffix("_rarity")))


def generated_metadata() -> tuple[dict[str, str], dict[str, str]]:
    text = read(MOD / "common" / "scripted_effects" / "omniluxia_random_items_effects.txt")
    categories = {}
    rarities = {}
    for cat, item in re.findall(r"name\s*=\s*(item_[A-Za-z0-9_]+)\s+target\s*=\s*flag:(item_gen_[A-Za-z0-9_]+)", text):
        if cat.endswith("_rarity"):
            rarities[item] = cat
        else:
            categories[item] = cat
    return categories, rarities


def split_description(desc: str) -> tuple[str, str]:
    desc = desc.replace("\\n", "\n")
    if "\n" not in desc:
        return clean_loc(desc), ""
    body, bonus = desc.rsplit("\n", 1)
    return clean_loc(body), clean_loc(bonus)


def rows_from_mod() -> list[tuple[str, str, str, str, str, str]]:
    loc = loc_map([
        MOD / "localization" / "english" / "omniluxia_generated_item_modifiers_l_english.yml",
        MOD / "localization" / "english" / "omniluxia_random_items_l_english.yml",
    ])
    categories, rarities = generated_metadata()
    item_ids = sorted(
        re.sub(r"_personal$", "", key)
        for key in loc
        if re.match(r"item_gen_[A-Za-z0-9_]+_\d+_personal$", key)
    )
    rows = []
    for item_id in item_ids:
        name = clean_loc(loc.get(f"{item_id}_personal", item_id))
        desc, bonus = split_description(loc.get(f"desc_{item_id}_personal", ""))
        rows.append((
            category_label(categories.get(item_id, "")),
            rarity_label(rarities.get(item_id, "")),
            name,
            item_id,
            desc,
            bonus,
        ))
    rows.sort(key=lambda row: (row[0], row[1], row[2].lower(), row[3]))
    return rows


def generate_items(rows: list[tuple[str, str, str, str, str, str]] | None = None) -> None:
    rows = rows if rows is not None else rows_from_mod()

    by_catalogue = defaultdict(list)
    for row in rows:
        by_catalogue[(row[0], row[1])].append(row)

    totals = Counter(category for category, *_ in rows)
    parts = [
        "# Items",
        "",
        "These catalogues cover the purchasable market equipment designs used by the Omniluxia item system. The market generates stock from local culture, market quality, wealth, population, civilization, and infrastructure. Each design is filed first by its loadout slot and then by its in-game rarity; its catalogue entry records the name, localization key, description, and exact bonus.",
        "",
        "The small group of **Local** entries is a generated fallback template used when a culture-specific localization is unavailable. Their internal keys are retained for data traceability, but they are not unique named relics or authored lore objects.",
        "",
        "## Browse by loadout slot",
        "",
        "| Slot | Common | Uncommon | Rare | Total |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for category, plural, description in ITEM_SLOTS:
        cells = []
        for rarity in RARITIES:
            count = len(by_catalogue[(category, rarity)])
            cells.append(
                f"[{count:,}]({catalogue_stem(category, rarity)})" if count else "—"
            )
        parts.append(f"| **{plural}** | {' | '.join(cells)} | **{totals[category]:,}** |")
    parts += [
        "",
        "## What the categories mean",
        "",
    ]
    for category, plural, description in ITEM_SLOTS:
        links = []
        for rarity in RARITIES:
            count = len(by_catalogue[(category, rarity)])
            if count:
                links.append(f"[{rarity} ({count:,})]({catalogue_stem(category, rarity)})")
        parts += [f"### {plural}", "", f"{description} {' · '.join(links)}", ""]
    parts += [
        "## Using the catalogues",
        "",
        "Each catalogue can be searched by design name, culture, localization key, unit type, terrain, attribute, or mechanical effect. The effect-focus control narrows a catalogue to designs affecting a particular unit family or to character and general bonuses.",
        "",
        "*See also: [Item Instructions](Item-Instructions), [Artifacts and Holy Site Items](Artifacts-and-Holy-Site-Items), [Bloodlines](Bloodlines), and [City Instructions](City-Instructions).*",
    ]
    (ROOT / "Items.md").write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")

    for category, plural, description in ITEM_SLOTS:
        siblings = [
            (rarity, catalogue_stem(category, rarity), len(by_catalogue[(category, rarity)]))
            for rarity in RARITIES
            if by_catalogue[(category, rarity)]
        ]
        for rarity, stem, count in siblings:
            page_rows = by_catalogue[(category, rarity)]
            page = [
                f"# {catalogue_name(category, rarity)}",
                "",
                "<!-- primary-category: items -->",
                "",
                f"This catalogue contains all **{count:,} {rarity.lower()} {plural.lower()}** currently generated by the market-equipment data. {description} Entries remain ordered by design name and retain their localization keys for traceability.",
                "",
                '<div class="data-list item-list">',
            ]
            for _, _, name, item_id, desc, bonus in page_rows:
                page.append(
            f'<article class="data-entry"><div><h2>{html.escape(name)}</h2>'
                    f'<p class="data-key"><code>{html.escape(item_id)}</code> &middot; {html.escape(category)} &middot; {html.escape(rarity)}</p>'
                    f"<p>{html.escape(desc)}</p>"
                    f'<p class="mechanics">{html.escape(bonus or "No listed bonus.")}</p>'
                    "</div></article>"
                )
            sibling_links = [
                f"[{other} {plural}]({other_stem})"
                for other, other_stem, _ in siblings
                if other != rarity
            ]
            page += [
                "</div>",
                "",
                "*Catalogue path: [Items](Items) → " + plural + " → " + rarity + ".*",
                "",
                "*See also: " + ", ".join(sibling_links + ["[Item Instructions](Item-Instructions)"]) + ".*",
            ]
            (ROOT / f"{stem}.md").write_text("\n".join(page).rstrip() + "\n", encoding="utf-8")


def guide_page(title: str, desc: str, see_also: str) -> str:
    desc = desc.replace("\\n", "\n")
    paragraphs = re.split(r"(?=#T )", desc)
    parts = [f"# {title}", ""]
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        m = re.match(r"#T\s*([^#]+)#!?\s*(.*)", para, re.S)
        if m:
            parts += [f"## {clean_loc(m.group(1))}", "", clean_loc(m.group(2)), ""]
        else:
            parts += [clean_loc(para), ""]
    parts.append(see_also)
    return "\n".join(parts).strip() + "\n"


def generate_guides() -> None:
    loc = loc_map([
        MOD / "localization" / "english" / "omni_item_menu_l_english.yml",
        MOD / "localization" / "english" / "MAGIC_l_english.yml",
    ])
    (ROOT / "City-Instructions.md").write_text(guide_page(
        "City Instructions",
        loc["omni_city_inst.1.desc"],
        "*See also: [Items](Items), [Item Instructions](Item-Instructions), and [Magic Instructions](Magic-Instructions).*",
    ), encoding="utf-8")
    (ROOT / "Item-Instructions.md").write_text(guide_page(
        "Item Instructions",
        loc["omni_item_inst.1.desc"],
        "*See also: [Items](Items), [City Instructions](City-Instructions), and [Artifacts and Holy Site Items](Artifacts-and-Holy-Site-Items).*",
    ), encoding="utf-8")
    magic = "\n".join([
        loc.get("magic_instructions_desc", ""),
        "#T Opening the magic menu#! Use the Magic button on a character to open that character's spell options. The menu can show personal casting, selecting one of your mages to cast on a target, army empowerment, siege magic, and formal study depending on context.",
        "#T Learning magic#! Characters learn through the Study Magic flow, usually from a Magic Academy. A character chooses a school, learns beginner and intermediate spells through academies, and can later seek advanced or master spellbooks from a Mage Tower.",
        "#T Schools and tiers#! Omniluxia uses Omnic, Aldic, Amten, Melodian, and Folk magic. Spell options only appear when the caster knows the spell, has enough mana, and meets the target conditions. Beginner, intermediate, advanced, and master spell purchases use the costs shown in the city spellbook menus.",
        "#T Mana and cooldowns#! Casting spends mana. The spell menu displays mana requirements through tooltips, and spells have cooldowns by tier: beginner spells are quicker, while higher-tier and special magic take longer before they can be used again.",
        "#T Cities and spellbooks#! Magic Academies unlock study and lower-tier spell purchases. Mage Towers require stronger magical infrastructure and offer advanced or master spellbooks for schools the character already knows.",
    ])
    (ROOT / "Magic-Instructions.md").write_text(guide_page(
        "Magic Instructions",
        magic,
        "*See also: [Spell](Spell), [Magic](Magic), [City Instructions](City-Instructions), and [Items](Items).*",
    ), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--items-only",
        action="store_true",
        help="regenerate the item taxonomy without rewriting the instruction guides",
    )
    args = parser.parse_args()
    generate_items()
    if not args.items_only:
        generate_guides()
    print("generated item catalogues" + ("" if args.items_only else " and instruction pages"))


if __name__ == "__main__":
    main()
