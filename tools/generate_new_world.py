#!/usr/bin/env python3
"""Chart the World Map with the New World mainland on it, and draw the mainland realms' maps.

    python tools/generate_new_world.py          world-map.js, world.jpg, and the realm maps
    python tools/generate_new_world.py --map    world-map.js and world.jpg only

Use this in place of tools/generate_living_map.py, then run tools/generate_world_history.py. It runs that
script and tools/generate_realm_maps.py unchanged, and supplies what the mainland needs: markers for
territories the game's position file leaves out, the colors of the newer faiths, and the articles its
realms, peoples, and faiths belong to. Set OMNILUXIA_MOD if the mod is elsewhere.
"""
from __future__ import annotations

import colorsys
import re
import sys

import numpy as np
from PIL import Image

import generate_country_atlas as atlas
import generate_living_map as living
import generate_realm_maps as realm_maps

# Realms with a page of their own.
PAGES = {
    "Garruk": "Q16", "Kaelvarn": "Q39", "Skolvar": "K06", "Morvenna": "Q09", "Thalvor": "Q10", "Verenis": "Q24", "Velmora": "X01", "Glaenis": "X03",
    "Skrael": "Q07", "Condar": "Q08", "Ayrneth": "Q26", "Correnael": "X02", "Braldurn": "Q14", "Kordurn": "Q32", "Khazvor": "Q33", "Dolbral": "Q35",
    "Pyrran": "K02", "Oznar": "K03", "Sulravan": "K04", "Qadiir": "Q12", "Qasaf": "Q37", "Tzzkrix": "Q03", "Talasara": "X19", "Mantheen": "Q04", "Hkkru": "Q05",
    "Chivarra": "Q25", "Zztnin": "Q31", "Zsskarath": "Q00", "Volssk": "Q01", "Kazthan": "Q02", "Sarkhussh": "Q38", "Tzanar": "X00", "Temraja": "Q29",
    "Cozcoz": "X10", "Mehlnai": "X17", "Pelanai": "K05",
}
# Realms that share their people's name, and so their page: page -> tag. The heading is "The Realm of <name>".
SHARED = {"Ulvenar": "Q15", "Ayrith": "Q06", "Vothkin": "Q13", "Khedrim": "K01", "Tsaalan": "Q11", "Tenmari": "Q17"}

PEOPLE = {
    "saurthi": "Saurthi", "chivix": "Chivix", "angel_elves": "Ayrith", "ayrith": "Ayrith", "mycelar": "Mycelar", "islander_mycelar": "Mycelar",
    "sporling": "Mycelar", "tsaalan": "Tsaalan", "vothkin": "Vothkin", "eastern_golems": "Golem", "ulvenar": "Ulvenar", "sea_giants": "Selkanu",
    "khedrim": "Khedrim", "tenmari": "Tenmari", "southern_arame": "Arame", "castaway_dwarves": "New-World",
}
FAITHS = {
    "the_hive_concord": "hive-concord", "first_scale_creed": "zsskethu", "sky_covenant": "vaelisyr", "stoneblood_rite": "drommokh",
    "moonhowl_pact": "hrovengar", "drakhya_flame": "drakhuzan", "dust_oracles": "sahlaqiir", "twilight_throne_cult": "xilmaluun",
    "tide_mothers": "the-mothers-cults", "moon_mothers": "the-mothers-cults", "mountain_mothers": "the-mothers-cults", "jungle_mothers": "the-mothers-cults",
    "the_great_mycelium": "the-mycelar-canons", "the_great_mycelium_imperial": "the-mycelar-canons", "naathran_pact": "wardenite-pact",
    "arame_dreaming": "ijminga", "godlost": "maenuskartli-and-destwa-hebred", "the_old_father_jade": "maenuskartli-and-destwa-hebred",
}


def with_markers(ids: np.ndarray) -> dict[int, tuple[int, int]]:
    """The game's own marker positions, with the middle of the land for every territory it leaves out or puts elsewhere."""
    positions, moved = game_positions(), 0
    flat, width = ids.ravel(), ids.shape[1]
    size = np.maximum(np.bincount(flat), 1)
    x = np.bincount(flat, np.arange(flat.size) % width) / size
    y = np.bincount(flat, np.arange(flat.size) // width) / size
    for p in np.unique(flat).tolist():
        marked = positions.get(p)
        if marked:
            mx, my = min(marked[0], width - 1), min(marked[1], ids.shape[0] - 1)
            if ids[my, mx] != p and np.hypot(mx - x[p], my - y[p]) > 40:  # the marker stands in another territory
                marked, moved = None, moved + 1
        if p and not marked:
            cx, cy = round(x[p]), round(y[p])
            if ids[cy, cx] != p:  # a bent territory: step to its nearest land
                ys, xs = np.nonzero(ids == p)
                i = int(np.argmin((xs - cx) ** 2 + (ys - cy) ** 2))
                cx, cy = int(xs[i]), int(ys[i])
            positions[p] = (cx, cy)
    print(moved, "markers were out of place")
    return positions


game_positions, game_text, game_links, game_events, write_script = atlas.parse_positions, atlas.read_text, living.country_links, living.read_events, living.script


def read_text(path):
    if path.name == "00_default.txt" and path.parent.name == "religions":  # faiths are spread over several files
        return "\n".join(game_text(p) for p in sorted(path.parent.glob("*.txt")))
    # The thirty-one kings of inner Eptelon have tags with a small letter in them (El0 to ElU), which the readers of tags pass over.
    return re.sub(r"\bEl([0-9A-U])(?=\s*=|:)", r"ZL\1", game_text(path))


def country_links() -> dict[str, str]:
    return game_links() | {t: p for p, t in PAGES.items()} | {t: f"{p}#the-realm-of-{p.lower()}" for p, t in SHARED.items()}


def read_events(places, realms) -> list:
    """The wiki's dated events, with the New World's own chronicle among them. new_world_history.py says where each happened."""
    ours, year = [], None
    for line in (living.ROOT / "New-World-Chronicle.md").read_text(encoding="utf-8").splitlines():
        head = re.match(r"\*\s+(\d+)\s+LC\s*$", line)
        if head:
            year = int(head[1])
        elif year and line.startswith("> "):
            ours.append([year, [], re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line[2:]).replace("*", "").strip(), "New-World-Chronicle"])
    return sorted(game_events(places, realms) + ours, key=lambda e: e[0])


def rightful_groups(data) -> None:
    """The mainland's peoples share one culture file, which living_map reads as a single group. Part them again."""
    text = re.sub(r"#.*", "", game_text(living.MOD / "common" / "cultures" / "00_new_world_races.txt"))
    names, loc = {c[0]: c for c in data["cultures"]}, living.localization()
    for block in re.split(r"(?m)^(?=\w+\s*=\s*\{)", text)[1:]:
        group = re.match(r"\w+", block)[0]
        color = re.search(r"(?m)^\s*color\s*=\s*(rgb|hsv)\s*\{([^}]*)\}", block)
        body = re.search(r"(?ms)^\s*culture\s*=\s*\{(.*?)^\t\}", block)
        values = [float(v) for v in color[2].split()][:3]
        rgb = values if color[1] == "rgb" else [c * 255 for c in colorsys.hsv_to_rgb(*values)]
        data["groups"][group] = [loc.get(group) or loc.get(group + "_group") or atlas.pretty_key(group), [int(max(0, min(255, v))) for v in rgb], PEOPLE[group]]
        for key in re.findall(r"(\w+)\s*=\s*\{", body[1]):
            entry = names.get(loc.get(key) or atlas.pretty_place(key))
            if entry and entry[1] in ("", "saurthi"):
                entry[1] = group


def script(name, data) -> None:
    if name[0] == "world-map":
        rightful_groups(data)
        for realm in data["realms"].values():  # a scattered island realm's name need not fill the sea it is scattered over
            label = realm[7]
            label[3] = min(label[3], round(3.2 * max(1, label[4]) ** 0.5))
    try:
        write_script(name, data)
    except PermissionError:
        print(f"left alone (read-only): {name[0]}.js")


def main() -> None:
    ids, water = realm_maps.load_ids(), realm_maps.load_water()
    positions = with_markers(ids)
    atlas.parse_positions, atlas.read_text = lambda: dict(positions), read_text
    living.country_links, living.read_events, living.script = country_links, read_events, script
    living.PEOPLE.update(PEOPLE)
    living.FAITH.update({k: f"New-World-Faiths#{v}" for k, v in FAITHS.items()})
    living.main()
    if "--map" in sys.argv:
        return
    land = np.ones(int(ids.max()) + 1, bool)
    land[[p for p in water if p < len(land)]] = False
    land[0] = False
    world = Image.fromarray(land[ids].astype(np.uint8) * 255).resize((174, 87), Image.Resampling.BOX)
    realms = realm_maps.load_realms(set(PAGES.values()) | set(SHARED.values()))
    names = living.localization()  # the first name found for a territory; older files still hold placeholder names
    for page, tag in (PAGES | SHARED).items():
        r = realms[tag]
        r["capital"] = names.get(f"PROV{r['capital_id']}", r["capital"])
        realm_maps.realm_map(r, ids, land, positions, world).save(realm_maps.OUT_REALMS / f"{page.lower()}.png")
    print(len(realms), "realm maps drawn")


if __name__ == "__main__":
    main()
