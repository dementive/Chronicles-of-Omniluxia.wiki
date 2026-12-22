#!/usr/bin/env python3
"""Build the data behind Spellbook.md's planner from the mod's Spellbook.

    python tools/generate_spellbook.py

Reads tools/spellbook/spellbook_registry.txt and the English localization. Writes
site/assets/data/spellbook.js. Rerun it when spells, tiers, or prerequisites change, and keep
PREREQUISITES in step with SPELL_PREREQS in the mod's tools/spellbook/build_spellbook.py.
"""
from __future__ import annotations

import json
import re

import generate_country_atlas as atlas

ROOT, MOD = atlas.ROOT, atlas.MOD
FAMILIES = {"omnic": ["diviner", "hierophant"], "aldic": ["cleric", "illusionist"], "amten": ["elementalist", "druid"], "melodian": ["necromancer", "warlock"]}
PREREQUISITES = {"healing_light_iii": "healing_light_ii", "light_shields_ii": None, "earthen_armor": "detect_minerals", "arboreal_armor": "plant_growth", "soul_armor": "curse"}


def main() -> None:
    loc = {}
    for path in sorted((MOD / "localization" / "english").rglob("*.yml")):
        for key, value in re.findall(r'(?m)^\s*([\w.\-]+):\d*\s*"(.*)"\s*(?:#.*)?$', atlas.read_text(path)):
            loc.setdefault(key, value)

    def resolve(text: str, depth: int = 0) -> str:
        return text if depth > 8 else re.sub(r"\$([\w.\-]+)(?:\|[^$]*)?\$", lambda m: resolve(loc.get(m[1], ""), depth + 1), text)

    def clean(text: str) -> str:
        text = re.sub(r"@\w+!", "", re.sub(r"#(?:omni_sb_color_\w+|[A-Za-z]+) ", "", resolve(text)).replace("#!", ""))
        return re.sub(r" +([.,;])", r"\1", re.sub(r"[ \t]+", " ", text)).strip()

    spells = {}
    for line in atlas.read_text(MOD / "tools" / "spellbook" / "spellbook_registry.txt").splitlines():
        part = line.split("#")[0].split()
        if len(part) == 3 and part[0] in FAMILIES:
            spells.setdefault(part[2], []).append([part[0], int(part[1])])
    out = []
    for key, places in spells.items():
        text = clean(loc.get(f"omni_sb_effect_{key}", "")).split("\\n")
        mana = next((re.search(r"Base (?:mana(?: cost)?|cost):\s*([\d,]+)", t) for t in text if re.search(r"Base (?:mana|cost)", t)), None)
        effect = [t.strip() for t in text if t.strip() and not re.match(r"Base (?:mana|cost)[^.]*\.?$", t.strip())]
        head = loc.get(f"omni_sb_spell_{key}_tt", "")
        classes = [c for c in dict.fromkeys(re.findall(r"\$omni_sb_school_(\w+)\$", head)) if any(c in f for f in FAMILIES.values())]
        if key in PREREQUISITES:
            needs = PREREQUISITES[key]
        else:
            needs = key[:-3] if key.endswith("_ii") else key[:-4] + "_ii" if key.endswith("_iii") else None
        if needs and needs not in spells:
            raise SystemExit(f"{key}: prerequisite {needs} is not in the registry")
        out.append([key, clean(loc.get(f"omni_sb_spell_{key}", key)), places, classes, needs, int(mana[1].replace(",", "")) if mana else 0, effect])
    blank = [s[0] for s in out if not s[3] or not s[6]]
    if blank:
        raise SystemExit(f"no class or effect text for: {blank}")
    data = {"families": {f: [clean(loc[f"omni_sb_family_{f}"]), [[c, clean(loc[f"omni_sb_school_{c}"])] for c in cs]] for f, cs in FAMILIES.items()}, "spells": out}
    target = ROOT / "site" / "assets" / "data" / "spellbook.js"
    target.write_text("window.OMNI_SPELLS=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";\n", encoding="utf-8", newline="\n")
    print(len(out), "spells")


if __name__ == "__main__":
    main()
