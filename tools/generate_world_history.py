#!/usr/bin/env python3
"""Write the border history behind World-Map.md's "Through the ages".

    python tools/generate_world_history.py

Reads site/assets/data/world-map.js (territories and 1000 LC owners) and the chronologies, and writes
site/assets/data/world-history.js. Rerun it after tools/generate_living_map.py or a chronology edit.
Needs only Python's standard library.

How it works
  * Two layers. The PEOPLES layer says who lives in a territory; it shows wherever no crown rules, so
    empty years are never filled in with a country from 1000 LC. The CROWNS layer is laid over it.
  * take(first, last, crown, territories, start) moves a border outward from `start` over those years,
    one territory at a time. Later calls override earlier ones. free() gives land back to its people.
  * The New World is told in new_world_history.py.
  * The realms of 1000 LC form in the last decades (MODERN), growing from their capitals.
Sources are marked beside each block:
  [C] dated in the chronicle   [M] the mod's own text, undated or loosely dated   [R] reconstruction:
  the lore says it happened but not when, or is silent. [R] dates are ours and safe to change.
"""
from __future__ import annotations

import json
import math
import pathlib
import re
import unicodedata

import new_world_history as new_world

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "site" / "assets" / "data"


def load() -> dict:
    text = (DATA / "world-map.js").read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):text.rindex("}") + 1])


MAP = load()
ROWS = {r[0]: r for r in MAP["rows"] if r[2] != 1}
TAGS, REALMS = MAP["tags"], MAP["realms"]


def plain(s: str) -> str:
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", s).lower())


def noise(*key) -> float:  # steady pseudo-random 0..1, the same on every run
    h = 2166136261
    for c in "/".join(map(str, key)):
        h = (h ^ ord(c)) * 16777619 & 0xFFFFFFFF
    h ^= h >> 13
    return (h * 1274126177 & 0xFFFFFFFF) / 4294967296


# ---------------------------------------------------------------- choosing territories
BY = {"region": {}, "area": {}, "group": {}, "culture": {}, "tag": {}}
for p, r in ROWS.items():
    if r[11] >= 0:
        BY["region"].setdefault(plain(MAP["regions"][r[11]]), set()).add(p)
    if r[10] >= 0:
        BY["area"].setdefault(plain(MAP["areas"][r[10]]), set()).add(p)
    if r[4] >= 0:
        BY["group"].setdefault(MAP["cultures"][r[4]][1], set()).add(p)
        BY["culture"].setdefault(plain(MAP["cultures"][r[4]][0]), set()).add(p)
    if r[3] >= 0:
        BY["tag"].setdefault(TAGS[r[3]], set()).add(p)


def pick(kind: str, names: str) -> set[int]:
    out = set()
    for n in names.split("|"):
        key = plain(n) if kind in ("region", "area", "culture") else n.strip()
        if key not in BY[kind]:
            raise SystemExit(f"no {kind} named {n!r}")
        out |= BY[kind][key]
    return out


reg = lambda n: pick("region", n)
area = lambda n: pick("area", n)
group = lambda n: pick("group", n)
culture = lambda n: pick("culture", n)
tag = lambda n: pick("tag", n)
ALL = set().union(*BY["region"].values())


def spot(p) -> tuple[float, float]:
    return p if isinstance(p, tuple) else (ROWS[p][12], ROWS[p][13])


def far(a, b) -> float:
    (x, y), (u, v) = spot(a), spot(b)
    return math.hypot(x - u, y - v)


def near(center, radius: float, among: set[int] | None = None) -> set[int]:
    return {p for p in (among if among is not None else ALL) if far(p, center) <= radius}


def closest(center, count: int, among: set[int]) -> set[int]:
    return set(sorted(among, key=lambda p: (far(p, center), p))[:count])


# ---------------------------------------------------------------- the two layers
crowns: dict[int, list] = {p: [(1, None)] for p in ROWS if ROWS[p][2] != 2}
peoples: dict[int, list] = {p: [(1, "")] for p in ROWS if ROWS[p][2] != 2}


def put(layer, p, year, key):
    line = [e for e in layer[p] if e[0] < year]
    layer[p] = line + ([(year, key)] if not line or line[-1][1] != key else [])


def at(layer, p, year):
    key = None
    for y, k in layer[p]:
        if y > year:
            break
        key = k
    return key


def move(layer, first, last, key, lands, start=None, inward=False):
    lands = [p for p in lands if p in layer]
    if start is None or last <= first:
        order = sorted(lands)
    else:
        starts = start if isinstance(start, list) else [start]
        order = sorted(lands, key=lambda p: min(far(p, s) for s in starts) * (0.84 + 0.32 * noise(key, first, p)), reverse=inward)
    for i, p in enumerate(order):
        put(layer, p, first + round((last - first) * (i / max(1, len(order) - 1))) if last > first else first, key)


def take(first, last, key, lands, start=None, inward=False):
    move(crowns, first, last, key, lands, start, inward)


def free(first, last, lands, start=None, inward=False):
    move(crowns, first, last, None, lands, start, inward)


def settle(first, last, key, lands, start=None, inward=False):
    move(peoples, first, last, key, lands, start, inward)


def held(key, year, among=None):
    keys = key.split()
    return {p for p in (among if among is not None else crowns) if at(crowns, p, year) in keys}


# ---------------------------------------------------------------- who lived where
# key: [name on the map, color, article]. Keys that are tags of 1000 LC keep that realm's name, color, and page.
CROWNS = {
    "EAG": ["Eagelian Kingdom", [214, 164, 70], "Eagelian-Kingdom"],
    "GEL": ["Geallian League", [150, 146, 84], "Geallian"],
    "YTA": ["Ytalians", [170, 112, 70], "Kingdom-of-Ytalia"],
    "ZAN": ["Zani Empire", [152, 42, 50], "Zani-Empire"],
    "Z3B": ["Rival Zani Claimants", [206, 108, 60], "Zani-Empire"],
    "Z3C": ["Western Zani Claimants", [142, 52, 96], "Zani-Empire"],
    "BAE": ["Kingdom of Baetep", [226, 190, 92], "Baetepian"],
    "PHN": ["Phanician City-States", [120, 74, 140], "Phanicia-Kingdom"],
    "AZE": ["Azari Golden Kingdom", [226, 188, 52], "Azar"],
    "GDK": ["Gold Dwarven Kingdoms", [214, 176, 72], "Gold-Dwarf"],
    "SHZ": ["House of Shazum", [48, 140, 128], "Zarakens"],
    "ZRE": ["Zaraken Empire", [28, 138, 122], "Zarakens"],
    "ZRK": ["Zaraken Kingdoms", [74, 150, 134], "Zarakens"],
    "ZKK": ["Zakara Kephal", [20, 122, 96], "Zarakens"],
    "KRK": ["Karksmi Empire", [196, 104, 56], "Zani-Empire"],
    "ZHD": ["Zi'had Kephal", [70, 156, 78], "Zainudian-World"],
    "ZHW": ["Zi'had Warlords", [120, 158, 92], "Zainudian-World"],
    "ZNC": ["Zinduidian Coalition", [150, 172, 70], "Zainudian-World"],
    "ILC": ["Illorian Cities", [66, 140, 190], "Illorians"],
    "KUN": ["Ku-Kunnstis", [52, 118, 176], "Illorians"],
    "OPN": ["Port Councils of the Open Harbors", [98, 166, 206], "Omostthanat"],
    "UNE": ["United Northern Empire", [104, 140, 172], "Northern-Empire"],
    "UL1": ["Great Dunydurceg Ulus", [150, 78, 40], "Dragkhan"],
    "UL2": ["Second Great Dunydurceg Ulus", [164, 88, 38], "Dragkhan"],
    "ULE": ["Eastern Second Ulus", [184, 112, 52], "Dragkhan"],
    "SEZ": ["Sezne's Empire of Adem", [198, 146, 96], "Post-Zanic-Age"],
    "PUN": ["O-Punnzen's Western Shield", [206, 120, 84], "Post-Zanic-Age"],
    "WER": ["Great Werhenlander Revolt", [96, 112, 150], "Werhenlanders"],
    "GOB": ["Goblin Hordes", [104, 134, 46], "Goblin"],
    "KHU": ["Kana'i Hui'ui", [96, 142, 74], "Goblin"],
    "SAP": ["Kingdom of Saptarum", [150, 166, 186], "Silver-Dwarf"],
    "SR2D": ["Second Kingdom of Srrorum", [136, 154, 182], "Kingdom-of-Srrorum"],
    "ROH": ["Free Rohenoan Kingdoms", [72, 100, 168], "Rohenoa-and-Rohevia"],
    "HMI": ["Holy Militias of Kainaxarthos", [228, 214, 170], "O-Peliaz"],
    "NIV": ["Nivan Kingdom", [92, 128, 108], "Horteon"],
    "ATD": ["Atheus Domain", [206, 214, 232], "Atheus-Dominion"],
    "USR": ["Usrevani Colonies", [176, 190, 220], "High-Elf"],
    "MYC": ["Myahudyan City-States", [186, 96, 72], "Myahudya-Kingdom"],
    "YEZ": ["Yeza Kingdom", [200, 84, 60], "Myahudya-Kingdom"],
    "CEP": ["Cymevan Colonies", [150, 170, 214], "Cymeva-Atheus"],
    "ULA": ["Ular-Pria Imperium", [46, 134, 98], "Ular-Pria"],
    "ULB": ["Imperium of the Twin Heir", [92, 156, 90], "Ular-Pria"],
    "SEA": ["Sea Elf Cities", [58, 128, 176], "Sea-Elf"],
    "DRW": ["Saguine Confederacy", [92, 52, 124], "Drow"],
    "IOL": ["Kingdom of Iolsim", [126, 62, 140], "Drow"],
    "HRU": ["Kingdom of Herue", [162, 116, 62], "Kingdom-of-Herue"],
    "HRB": ["Herue of the Brothers", [186, 134, 84], "Kingdom-of-Herue"],
    "POM": ["Pomeran Confederacy", [176, 128, 78], "Pomeran-Confederacy"],
    "STF": ["Stellaric Faithful", [84, 144, 188], "Stellarics"],
    "KHF": ["Fleet of the Kharaz Roads", [118, 132, 60], "Luxterra-Offshore-Isles"],
    "MRW": ["Marshlander Coalition", [92, 128, 88], "Borderlands"],
    "SOT": ["Sovenerian Ulus", [170, 86, 52], "Soventeir-Empire"],
}
PEOPLES = {
    "geallian": ["Geallian Towns", "Geallian"], "ytalian": ["Ytalian Country", "Kingdom-of-Ytalia"], "weagelian": ["Weagelian Tribes", "Borderlands"],
    "borderlander": ["Borderlander Tribes", "Borderlands"], "marshlander": ["Marshlander Tribes", "Borderlands"], "celtican": ["Celtican Tribes", "Human"],
    "vetalian": ["Vetalian Tribes", "Human"], "zanivetalian": ["Zani-Vetalian Settlers", "Zani-Empire"], "halfelf": ["Dinaril Half Elves", "Half-Elf"],
    "westelf": ["Westbough Elves", "Forest-Elf"], "deepelf": ["Waldonian Elves", "Forest-Elf"], "leshelf": ["Leshmian Elves", "Forest-Elf"],
    "rohenoan": ["Rohenoan Clans", "Rohenoa-and-Rohevia"], "aralan": ["Aralan Clans", "Aralans"], "seeker": ["Seekers", "Seekism"],
    "silverdwarf": ["Silver Dwarf Principalities", "Silver-Dwarf"], "copperdwarf": ["Copper Dwarf Holds", "Copper-Dwarf"], "golddwarf": ["Gold Dwarf Holds", "Gold-Dwarf"],
    "hobgoblin": ["Hobgoblin Tribes", "Hobgoblin"], "goblin": ["Goblin Clans", "Goblin"], "orc": ["Orcish Clans", "Orc"], "orcport": ["Orcish Colonies", "Orc"],
    "dragkhan": ["Dragkhan Tribes", "Dragkhan"], "jazari": ["Jazari Slave-Soldiers", "Jarenam"], "eastdragkhan": ["Eastern Dragkhans", "Dragkhan"],
    "kainaxari": ["Kainaxari", "Morrigon"], "bhaxian": ["Bhaxians", "Zani-Empire"], "esquelian": ["Esquelian Tribes", "Esquelian"], "etaredican": ["Etaredican Tribes", "Luxterra"],
    "phanician": ["Phanician Towns", "Phanicia-Kingdom"], "baetepian": ["Lower Baetepians", "Baetepian"], "upperbaetepian": ["Upper Baetepians", "Baetepian"],
    "alaguric": ["Alaguric Hordes", "Human"], "selaskusian": ["Selaskusian Hordes", "Human"], "duny": ["Duny Tribes", "Dzunge-Duny"], "hazalar": ["Hazalar Riders", "Hazarlars"],
    "zinduidian": ["Zinduidian Tribes", "Zainudian-World"], "zarakennomad": ["Zagartian and Uuxian Hordes", "Zarakens"], "zaraken": ["Zaraken Princes", "Zarakens"],
    "illorian": ["Illorian Cities", "Illorians"], "pollian": ["Pollian Illorians", "Illorians"], "halfling": ["Halfling Counties", "Halfling"],
    "werhen": ["Werhenlander Duchies", "Werhenlanders"], "werhenssian": ["Werhenssians", "Half-Elf"], "northlander": ["Northlander Tribes", "Human"],
    "norrfalie": ["Norrfalie Tribes", "Human"], "heruevi": ["Heruevi Tribes", "Kingdom-of-Herue"], "drow": ["Drow", "Drow"], "ernorrfalie": ["Ernorrfalie Tribes", "Human"],
    "flusen": ["Flusenlander Bands", "Werhenlanders"], "kinone": ["Kinone Clans", "Kinones"], "deepgnome": ["Deep Gnomes", "Deep-Gnome"],
    "lechii": ["Lechii Clans", "Zerywani"], "zechii": ["Zechii Clans", "Zerywani"], "pomeran": ["Pomeran Clans", "Pomeran-Confederacy"], "rossovi": ["Rossovi Tribes", "Zerywani"],
    "gnome": ["Gnomish Hearths", "Gnome"], "polarian": ["Polarian Settlers", "Polaria"], "horteonian": ["Horteonian Tribes", "Horteon"], "highelf": ["High Elven Citadels", "High-Elf"],
    "northarteon": ["Northern Arteonian Tribes", "Arteon"], "arteonian": ["Myahudyan and Arteonian Towns", "Arteon"], "midarteon": ["Arungishay Tribes", "Arteon"],
    "westarteon": ["Western Arteonian Tribes", "Arteon"], "alusarian": ["Alu-sarian Highlanders", "Alu-saria"], "eptelonian": ["Eptelonian Tribes", "Eptelon"],
    "snakefolk": ["Snakefolk Isles", "Ular-Pria"], "naga": ["Austropetolian Naga", "Austropetolian"], "seaelf": ["Sea Elves", "Sea-Elf"],
    "jadedwarf": ["Jade Dwarves", "New-World"], "mycelar": ["Mycelar Schools", "Mycelar"], "ettin": ["Sea Ettin", "New-World"], "chivix": ["Chivix Hives", "Chivix"],
    "arame": ["High Arame Clans", "Arame"], "ayrith": ["Ayrith Wardens", "Ayrith"], "kahim": ["Kahim Islanders", "Western-Isles"], "kharaz": ["Kharaz Shipmasters", "Luxterra-Offshore-Isles"],
    "nevyriai": ["Nevyriai", "Luxterra-Offshore-Isles"], "dissolved": ["The Dissolved Lands", "Great-Collapse"],
}
OF_GROUP = {
    "vetalian": "vetalian", "zani_vetalian": "zanivetalian", "western_half_elves": "halfelf", "morrigon_forest_elves": "westelf", "forest_elves": "deepelf",
    "southern_forest_elves": "leshelf", "rohenoan": "rohenoan", "aralans": "aralan", "seeker": "seeker", "silver_dwarves": "silverdwarf", "common_dwarves": "copperdwarf",
    "gold_dwarves": "golddwarf", "hobgoblin": "hobgoblin", "goblin": "goblin", "orcish": "orc", "orcish_humano": "orcport", "dragkhanic": "dragkhan",
    "dragkhanic_western": "dragkhan", "dragkhanic_eastern": "eastdragkhan", "dragkhanic_jarenam": "jazari", "dragkhanic_islander": "kahim", "colonial_zani": "bhaxian",
    "esquelian": "esquelian", "etaredican": "etaredican", "phanician": "phanician", "beatepian": "baetepian", "beatepian_upper": "upperbaetepian", "alaguric": "alaguric",
    "selaskusian": "selaskusian", "hazalars": "hazalar", "zinduidian": "zinduidian", "zarakens": "zaraken", "intermarenican": "illorian", "halfling": "halfling",
    "werhenlander": "werhen", "werhenssian": "werhenssian", "northlander": "northlander", "norrfallian": "norrfalie", "drow": "drow", "errnorfallian": "ernorrfalie",
    "flusenlander": "flusen", "kinones": "kinone", "deep_gnome": "deepgnome", "western_zerywani": "lechii", "eastern_zerywani": "rossovi", "gnome": "gnome",
    "polarian": "polarian", "horteonian": "horteonian", "high_elves": "highelf", "northern_arteonian": "northarteon", "arteonian": "arteonian", "middleonian": "midarteon",
    "westeonian": "westarteon", "high_half_elves": "alusarian", "eptelon": "eptelonian", "snakefolk": "snakefolk", "austropetolian": "naga", "sea_elves": "seaelf",
    "castaway_dwarves": "jadedwarf", "islander_mycelar": "mycelar", "sporling": "mycelar", "sea_giants": "ettin", "chivix": "chivix", "southern_arame": "arame",
    "angel_elves": "ayrith", "kharaz": "kharaz", "nevyriai": "nevyriai", "dissolved": "dissolved", "celtican": "celtican", "borderlander": "borderlander",
}


CROWNS.update(new_world.CROWNS)
PEOPLES.update(new_world.PEOPLES)
OF_GROUP.update(new_world.OF_GROUP)


def first_peoples():
    """Homelands at 1 LC: the peoples of 1000 LC with every later migration undone, then replayed."""
    for p, r in ROWS.items():
        if p not in peoples or r[4] < 0:
            continue
        g = MAP["cultures"][r[4]][1]
        put(peoples, p, 1, OF_GROUP.get(g, "geallian"))
    settle(1, 1, "lechii", reg("Lechia"))
    settle(1, 1, "zechii", reg("Polnebowie|Dolny"))
    settle(1, 1, "pomeran", reg("Ponoramia"))
    settle(1, 1, "marshlander", reg("Marshlands"))
    settle(1, 1, "weagelian", reg("North Wegalia|Central Wegalia|South Wegalia"))
    settle(1, 1, "ytalian", reg("Ytalia"))
    settle(1, 1, "geallian", reg("Eagelia|Shawuante|Enente"))
    settle(1, 1, "illorian", reg("Adanvem|Ar-Marrenica|Ur-Marrenica|Yr-Marrenica"))  # [M] the Kunnstri held Adanvem before Zanis
    settle(1, 1, "pollian", reg("Pror-Marrenica"))                                    # [M] "northern Pollians", later driven near extinction
    settle(1, 1, "celtican", (reg("Celtica|Northern Celtica|Gelica")))
    settle(1, 1, "borderlander", reg("Borderlands|Old Frontlines") - group("celtican"))
    settle(1, 1, "silverdwarf", area("Pjershya"))
    settle(1, 1, "vetalian", reg("Northern Vetalia|Central Vetalia|Western Vetalia"))
    settle(1, 1, "westelf", reg("The Farlands"))
    settle(1, 1, "rohenoan", reg("Rohenoa|Rohevia"))
    settle(1, 1, "hobgoblin", reg("Dragon Pass") - area("Dragon Pass|Alda"))
    settle(1, 1, "goblin", area("Dragon Pass|Alda"))
    settle(1, 1, "esquelian", reg("Southern Bhaxnmrechtem|Kainaxarthos") | area("Braentan|Zeun"))  # [M] first people of both plains
    settle(1, 1, "etaredican", area("Iquelantgorar|Enntuzenn|Quibaijlez|Eiesar") | (group("etaredican") & reg("The Iron Foothills|Southern Bhaxnmrechtem")))
    settle(1, 1, "phanician", group("phanician") | area("Arbaijbillar|Tortabarez"))
    settle(1, 1, "baetepian", reg("Lower Baetep|Cyamaza"))
    settle(1, 1, "upperbaetepian", reg("Upper Baetep|Usire Baetep") - group("gold_dwarves"))
    settle(1, 1, "golddwarf", (reg("The Iron Foothills") - group("etaredican|zinduidian")) | area("Orkhoe|Iseshdag|Zisak"))
    settle(1, 1, "zinduidian", reg("Western Karksm|Eastern Karksm|The Golden Foothills") - group("gold_dwarves"))
    settle(1, 1, "zarakennomad", reg("Karshkek|Zainddia") | area("Hajar"))   # [M] they came "flooding in from the east"
    settle(1, 1, "hazalar", reg("Eastern Skyreach Foothills") | area("Jarrichra|Sandville|Upper Lesmaria"))
    settle(1, 1, "leshelf", group("southern_forest_elves"))
    settle(1, 1, "duny", reg("The Skyreach Steppes"))
    settle(1, 1, "alaguric", reg("Eqalugaargaamiut"))
    settle(1, 1, "zechii", reg("Dochry"))                                    # [M] the Zechii "lost centuries ago" their old homes
    settle(1, 1, "copperdwarf", reg("The Skyreach Passages") | (group("goblin|halfling") & reg("Western Skyreach Foothills")))
    settle(1, 1, "deepelf", group("forest_elves") | reg("World's Lungs Forest") | (reg("Werhenssia") - group("intermarenican")))
    settle(1, 1, "flusen", reg("Northern Flusenlands|Central Flusenlands|Southern Flusenlands") - group("southern_forest_elves"))
    settle(1, 1, "ernorrfalie", reg("Central Ernorrfalie|South Ernorrfalie|North Ernorrfalie"))
    settle(1, 1, "werhen", reg("Northern Werhen|Central Werhen|Eastern Werhen"))
    settle(1, 1, "norrfalie", reg("Norrfalian Highlands|Herulia|Balthazaria|Western Arzocan"))
    settle(1, 1, "northlander", reg("Eastern Arzocan") | (group("drow") & reg("Eastern Arzocan|North Ernorrfalie")))
    settle(1, 1, "drow", area("Xevza"))                                      # [C] 325 BLC: they stay in the caves
    settle(1, 1, "gnome", reg("Polarian Lowlands|Saamjennam|Northern Horteon"))  # [C] no humans in Polaria before 672
    settle(1, 1, "horteonian", (reg("Nova Atheus|Cymevia") - group("gnome")))
    settle(1, 1, "northarteon", reg("Northern Arteon|Mtslasria"))
    settle(1, 1, "westarteon", reg("Nalasahilnava") - group("middleonian"))
    settle(1, 1, "midarteon", group("middleonian"))
    settle(1, 1, "arteonian", reg("Agadzewgmen") - group("middleonian"))
    settle(1, 1, "eptelonian", reg("Southern Eptelon|Northern Eptelon") - group("arteonian|horteonian"))
    settle(1, 1, "eptelonian", group("high_elves") & reg("Northern Eptelon"))
    settle(1, 1, "westarteon", (group("high_half_elves|high_elves") & reg("Infernal Isles|Arteon Islands Region|Aganum Ring")))
    settle(1, 1, "deepelf", tag("CFW"))
    settle(1, 1, "", tag("CFW"))
    settle(1, 1, "", group("dissolved"))

    # [C] 95-260 Dragkhan migrations; most settle around the Dragon Mountains
    settle(1, 1, "westelf", group("morrigon_forest_elves") & reg("The Dragonlands"))
    settle(95, 260, "dragkhan", reg("The Dragonlands") - group("morrigon_forest_elves"), 5017)
    settle(120, 260, "dragkhan", group("dragkhanic_western") & reg("Dragon Pass|The Farlands"), 5017)
    settle(91, 180, "bhaxian", group("colonial_zani") & reg("Southern Bhaxnmrechtem|Central Bhaxnmrechtem|Northern Bhaxnmrechtem"), 4588)  # [C] 91 LC
    settle(110, 200, "kainaxari", reg("Kainaxarthos"), 4557)
    settle(1, 1, "", tag("VKC"))
    settle(120, 140, "bhaxian", tag("VKC"))
    settle(1, 1, "esquelian", group("colonial_zani") & reg("The Dragonlands"))
    settle(95, 260, "dragkhan", group("colonial_zani") & reg("The Dragonlands"), 5017)
    settle(868, 910, "kainaxari", group("colonial_zani") & reg("The Dragonlands"), 4864)                      # [M] Uttarasmake favors his Kainaxari subjects
    settle(70, 130, "geallian", reg("Adanvem"), 2348)
    settle(412, 521, "alusarian", group("high_half_elves") & reg("Agadzewgmen|Mtslasria|Northern Arteon"), 662)  # [C] 412, 521
    settle(578, 632, "aralan", group("aralans") & reg("Rohevia"), 2805)                                     # [C] 578
    settle(587, 610, "alusarian", tag("AUV"))                                                                # [C] 587
    # [M] Alagurs and Selaskusians press north and west; [C] 650-700 the great steppe migrations
    settle(560, 640, "alaguric", reg("Dochry"), 5039)
    settle(600, 660, "alaguric", (group("alaguric") & reg("Lesmodir|Dolny")), 5039)
    settle(610, 655, "selaskusian", area("Illornaarsuk") | area("Thesna|Thessomin"), 4865)
    settle(640, 690, "zaraken", (group("zarakens") | area("Zakaria|Kashan|Shizar|Zarqan|Hajar")) - group("gold_dwarves|zinduidian"), 4662)
    settle(655, 700, "hazalar", reg("Karshkek") - area("Illornaarsuk"), 4603)
    settle(650, 672, "selaskusian", (group("selaskusian") & reg("The Skyreach Steppes|The Bronze Foothils")) | area("Zanjan"), 4466)
    settle(660, 700, "eastdragkhan", group("dragkhanic_eastern"), 4603)
    settle(655, 720, "alaguric", (group("alaguric") & reg("Northern Flusenlands|South Ernorrfalie|Cyamaza")))
    # [C] 670-700 after the Collapse
    settle(670, 670, "dissolved", group("dissolved"))
    settle(670, 676, "goblin", group("goblin") & reg("The Skyreach Passages|Western Skyreach Foothills|Eastern Skyreach Foothills"), 5550)
    settle(676, 690, "goblin", group("goblin") & reg("The Skyreach Steppes"), 5550)
    settle(672, 779, "polarian", reg("Polarian Lowlands") - group("gnome"), 323)                              # [C] 672, 779
    settle(678, 789, "drow", group("drow") | area("Idorzam|Nimzur"), 1249)                                    # [C] 678-789
    settle(678, 700, "deepgnome", group("deep_gnome"))
    settle(672, 700, "copperdwarf", area("The Broken Keep"))
    settle(675, 705, "werhenssian", group("werhenssian") | group("werhenlander") & reg("Werhenssia"), 2098)   # [R] in the lands the forest lost
    settle(690, 760, "halfling", group("halfling"))
    settle(680, 690, "deepelf", tag("CFW"))
    # [C] 707 Werhenlander migrations into Intermarenica
    settle(707, 800, "werhen", reg("Pror-Marrenica") - group("intermarenican"), 2098)
    settle(708, 798, "halfelf", group("western_half_elves"), 3323)                                            # [C] 708, 798
    settle(620, 760, "zanivetalian", group("zani_vetalian"), 3323)                                            # [M] settlers who stayed
    # [C] 742 orcish colonies, 880 opium ports, 934 they expand
    settle(742, 760, "orcport", closest((770, 1080), 7, group("orcish_humano")), (750, 1080))
    settle(880, 890, "orcport", closest((770, 1080), 12, group("orcish_humano")), (750, 1080))
    settle(934, 945, "orcport", group("orcish_humano"), (750, 1080))
    settle(870, 890, "jazari", group("dragkhanic_jarenam") & reg("Southern Bhaxnmrechtem|Central Bhaxnmrechtem"), 4588)  # [C] 870
    settle(698, 900, "copperdwarf", group("common_dwarves"))
    settle(931, 945, "seeker", group("seeker"))                                                               # [M] about seventy years ago
    settle(876, 900, "highelf", group("high_elves") & reg("Northern Eptelon"))                                # [C] 876
    settle(971, 990, "highelf", group("high_elves") & reg("Central Ernorrfalie"))                             # [C] slaver fleets return
    settle(880, 930, "highelf", tag("CFW"), 6014)                                                             # [M]
    # [M] the Western Zerywani have moved their herds onto the steppe "over the last few decades"
    settle(955, 985, "zechii", (group("western_zerywani") & reg("Eqalugaargaamiut")), 5157)
    settle(780, 860, "rossovi", culture("Przykrainian|Rossovii") & reg("Ponoramia"), 5143, True)


def drift():
    """[R] Where two peoples meet and no chronicle speaks, the frontier wanders a little each generation."""
    grid = {}
    for p in peoples:
        if p in ALL:
            grid.setdefault((ROWS[p][12] // 24, ROWS[p][13] // 24), []).append(p)

    def around(p):
        x, y = ROWS[p][12] // 24, ROWS[p][13] // 24
        return [q for i in (-1, 0, 1) for j in (-1, 0, 1) for q in grid.get((x + i, y + j), ()) if q != p and far(p, q) < 24]

    def folk_moves(k):  # herders, and the ever-warring Zerywani
        return k in {"lechii", "zechii", "pomeran", "rossovi", "alaguric", "hazalar", "selaskusian", "duny", "flusen", "northlander", "dragkhan", "zarakennomad"}

    held_back = {"dissolved", "", "gnome", "polarian"}
    changes = []
    for p in peoples:
        if p not in ALL:
            continue
        neighbors = around(p)
        for step in range(1, 26):
            year = step * 37 + int(noise("when", ROWS[p][12] // 60, ROWS[p][13] // 60, step) * 30)
            if year > 930:
                break
            own = at(peoples, p, year)
            others = [k for k in (at(peoples, q, year) for q in neighbors) if k != own and k not in held_back]
            if own in held_back or len(others) < 1:
                continue
            tide = math.sin(ROWS[p][12] / 37 + step * 1.9) + math.cos(ROWS[p][13] / 31 - step * 1.3)
            if tide > (0.35 if folk_moves(own) else 0.6):
                other = max(sorted(set(others)), key=others.count)
                changes.append((p, year, year + 30 + int(noise("back", p, step) * 25), other, own))
    for p, year, back, other, own in changes:
        line = peoples[p]
        if any(year - 6 <= y <= back + 6 for y, _ in line if y > 1):
            continue  # a dated migration is under way here: leave it be
        peoples[p] = sorted(line + [(year, other), (back, own)], key=lambda e: e[0])


# ---------------------------------------------------------------- places
DUROBAERASTE, GEVANNI, BHARAMUNTACHO, TIUBAN, RUZEL, KYAXARES, MAKOX, NUNAHNU = 2478, 2470, 2720, 4262, 4293, 4662, 4790, 4702
ZEMMAIRTHIA, SAPTABI, GORGERRABI, HLIVIKKABI, JARAHABI, SAOUSVAD, YEZA, OUSRED = 4588, 2559, 3883, 4048, 5562, 662, 888, 142
USSON, SHALL, SOVENERIA, ZTANNE, BUBDONNO, DAWAON, BALTHAZARIA, RIDONNORR, BADFURQORIN = 345, 1253, 4864, 4675, 4557, 1199, 870, 877, 3816
ADEM, TARIKU, DJEBA, TELAMON, CUWA, WIAALDA, LINUPOM, APMLD, SIZNL, IPRNK, SHOPLOTAN = 3466, 2805, 3735, 4012, 1849, 5143, 3808, 5601, 5607, 5694, 4187
RANTATOTUM, PETRAMONIS, UNKEDAK, GURHAK, TTEBUZPO, ERDUTEGH, VENERURICH, ASGAVSKOO = 3632, 1167, 3837, 4358, 2519, 2098, 2356, 198

WEGALIA = "North Wegalia|Central Wegalia|South Wegalia"
MARRENICA = "Pror-Marrenica|Ar-Marrenica|Yr-Marrenica|Ur-Marrenica"
BHAX = "Northern Bhaxnmrechtem|Central Bhaxnmrechtem|Southern Bhaxnmrechtem"
KARKSM = "Western Karksm|Eastern Karksm"
WERHEN = "Northern Werhen|Central Werhen|Eastern Werhen"


def zani_and_the_south():
    everything_geallian = reg("Eagelia|Shawuante|Enente|Ytalia")
    # ---- 1-44: Sumun's kingdom among its rivals [C]
    take(1, 1, "EAG", near(DUROBAERASTE, 34, reg("Eagelia")))
    take(1, 1, "GEL", area("Gevannia") | reg("Shawuante"))
    take(1, 1, "YTA", reg("Ytalia"))
    take(1, 1, "BAE", reg("Lower Baetep|Upper Baetep|Usire Baetep|Cyamaza") - tag("KDM"))
    take(1, 1, "KDM", tag("KDM") & reg("Usire Baetep"))                       # [M] Egunnit paid tribute but was never annexed
    take(1, 1, "PHN", group("phanician") & reg("Northern Bhaxnmrechtem|Cyamaza") | area("Arbaijbillar|Tortabarez"))
    take(1, 1, "AZE", (reg("The Iron Foothills") - tag("ET2|ET6|EK6")) | area("Orkhoe") | near(TIUBAN, 95, reg("Western Karksm")))
    take(1, 1, "YMH", near(GURHAK, 30, reg("The Golden Foothills")) | area("Iseshdag|Zisak"))             # [M] Yamhad, once master of the Zaraken nomads
    take(1, 1, "SHZ", near(KYAXARES, 40, area("Kashan|Zakaria")))                                        # [M] stewards of Kyaxares "for generations"
    take(4, 32, "EAG", reg("Eagelia") - area("Gevannia"), DUROBAERASTE)       # [C] reign of Sumun
    free(37, 41, closest((1200, 1125), 6, held("EAG", 36)), (1200, 1125))    # [C] 39 LC, some territory lost
    # ---- 44-97: Zanis [C]
    take(44, 44, "ZAN", held("EAG", 43))
    take(44, 46, "ZAN", reg("Eagelia"), DUROBAERASTE)
    take(46, 49, "ZAN", reg("Shawuante|Enente"), DUROBAERASTE)
    take(49, 55, "ZAN", reg("Ytalia"), (1360, 1200))
    take(51, 51, "LRS", closest(RUZEL, 3, tag("LRS")))                         # [C]/[M] the betrayal at Ruzel buys Larsa a crown
    take(52, 61, "ZAN", held("AZE", 50, reg("The Iron Foothills")) - closest(RUZEL, 3, tag("LRS")), (1090, 1330))
    take(56, 58, "ZAN", reg("Lower Baetep|Cyamaza") - held("PHN", 50), DUROBAERASTE)
    take(58, 58, "DUN", reg("Usire Baetep") - tag("KDM"))                     # [C] the throne goes to Dune
    take(58, 64, "ZAN", reg("Upper Baetep"), TARIKU)
    take(59, 61, "ZAN", held("PHN", 58), (1110, 1180))
    free(61, 66, held("AZE", 61))                                            # what was left of the Golden Kingdom
    take(61, 65, "ZAN", reg(WEGALIA), (940, 1090))
    take(71, 75, "ZAN", reg("Adanvem|Ar-Marrenica"), GEVANNI)                 # [C] west of Intermarenica
    take(80, 86, "ZAN", reg("Ur-Marrenica"), (1400, 1180))                    # [C] south
    take(89, 91, "ZAN", reg("Southern Bhaxnmrechtem|Central Bhaxnmrechtem"), (1050, 1290))
    take(90, 94, "ZAN", reg("Northern Bhaxnmrechtem"), (1050, 1250))
    # ---- 97-328: the settled empire. Provinces named in the lore, their dates [R]
    take(105, 135, "ZAN", reg("Yr-Marrenica"), (1500, 1130))
    take(110, 128, "ZAN", reg("Kainaxarthos"), (900, 1400))
    take(120, 165, "ZAN", reg("Borderlands") - near(SAPTABI, 42), (870, 1070))
    take(140, 190, "ZAN", reg("Marshlands"), (900, 1250))
    take(150, 185, "ZAN", reg("Pror-Marrenica"), (1500, 1060))
    take(170, 220, "ZAN", reg("Old Frontlines"), (870, 1190))
    take(195, 245, "ZAN", reg("Rohenoa"), (680, 1070))
    take(200, 262, "ZAN", reg("Central Werhen") | area("Marland|Austphalia|Rochphalia"), (1530, 1020))
    take(230, 280, "ZAN", reg("Rohevia"), (640, 1080))
    take(250, 296, "ZAN", reg("Northern Vetalia") | area("Lakhkorbaile|Bailenik"), (600, 1200))
    take(270, 298, "ZAN", reg("Gelica"), (820, 1180))
    # [C] 299 Ancordica fixes the western border; [M] Khillighkorsword stops the legions in Gelica
    free(299, 303, (held("ZAN", 299, reg("Northern Vetalia")) - near(3323, 44)) | area("Lakhkorbaile|Bailenik"), (520, 1240))
    free(299, 306, near(3298, 34, reg("Gelica")) | area("Korneck"), 3298)
    # ---- the Zarakens [M]; the text gives no dates for the old empire, so these are [R]:
    # it rises in the vacuum the Azari left (after 61), rivals the Zani, is worn down by Alagurs, Selaskusians, and
    # pirates, and is broken by Dunydurceg from the west, which fits the Second Ulus of 629-673 [C].
    settle(62, 105, "zarakennomad", area("Zarqan|Zakaria"), 4865)
    free(90, 104, held("SHZ", 89) - closest(KYAXARES, 3, held("SHZ", 89)), KYAXARES, True)   # the hordes overrun Zarakia
    take(112, 118, "ZRE", closest(KYAXARES, 14, reg("The Golden Foothills")), 4865)           # Eszarakayn retakes Kyaxares with the Umbushmir
    take(118, 140, "ZRE", reg("The Golden Foothills") - near(GURHAK, 9), KYAXARES)
    take(128, 160, "ZRE", reg("Zainddia") | area("Illornaarsuk"), KYAXARES)
    take(135, 185, "ZRE", reg("Eastern Karksm"), KYAXARES)
    take(165, 215, "ZRE", reg("Karshkek"), 4865)
    take(170, 205, "ZRE", area("Zisak"), KYAXARES)
    take(190, 262, "ZRE", reg("Western Karksm"), MAKOX)
    take(215, 240, "ZRE", near(GURHAK, 9, reg("The Golden Foothills")), KYAXARES)
    # ---- 328-353: War of the Three Emperors [C]; sides by region [R]
    west = held("ZAN", 327, reg(f"{WEGALIA}|Borderlands|Marshlands|Old Frontlines|Rohenoa|Rohevia|Northern Vetalia|Gelica|Kainaxarthos"))
    south = held("ZAN", 327, reg(f"Lower Baetep|Upper Baetep|Cyamaza|{BHAX}|The Iron Foothills"))
    take(328, 330, "Z3C", west, BHARAMUNTACHO)
    take(328, 330, "Z3B", south, TARIKU)
    take(334, 339, "Z3B", near((1210, 1125), 42, reg("Lower Baetep|Eagelia")) | near((1330, 1240), 45, reg("Enente")), TARIKU)
    take(331, 344, "ZRE", held("Z3B", 330, reg("The Iron Foothills")), (1230, 1400))           # [R] their high-water mark
    take(340, 347, "ZAN", held("Z3B", 340, reg("Eagelia|Enente|Lower Baetep|Cyamaza")), DUROBAERASTE)
    take(345, 350, "ZAN", held("Z3B", 345), TARIKU)
    take(348, 353, "ZAN", held("Z3C", 347), DUROBAERASTE)
    take(356, 380, "ZAN", held("ZRE", 355, reg("The Iron Foothills")) | closest(RUZEL, 3, tag("LRS")), (1080, 1330))
    # ---- 361-385 [C]
    take(361, 363, "Z3B", near((1400, 1215), 38, reg("Enente|Ytalia|Ur-Marrenica")))           # the Legate-Nobles
    take(364, 377, "ZAN", held("Z3B", 363), DUROBAERASTE)
    take(363, 363, "UNE", {1167, 1198} | group("dissolved"))
    take(364, 370, "UNE", (reg("Northern Werhen") | area("Hildesheim|Gealand")) & near((1450, 960), 78), (1420, 930))
    take(379, 385, "ZAN", held("UNE", 378, reg("Pror-Marrenica|Northern Werhen")), (1480, 1040))
    take(386, 440, "ZAN", reg("Northern Werhen|Eastern Werhen"), ERDUTEGH)
    take(400, 455, "ZAN", area("Golden Pathway") | area("Iseshdag"), (1460, 1240))              # [M] colonies on Duny hunting grounds
    # ---- 290-487: the Great Dunydurceg Ulus [C]
    take(290, 292, "UL1", near(ZTANNE, 60, reg("The Dragonlands")))
    take(292, 330, "UL1", reg("The Dragonlands"), ZTANNE)
    take(320, 400, "UL1", group("dragkhanic_western") & reg("Dragon Pass") | area("Yaliardhi"), 5017)
    take(467, 469, "UL1", reg(f"Kainaxarthos|{BHAX}"), ZTANNE)
    take(468, 470, "UL1", reg("Marshlands|South Wegalia") | area("Shenoudah|Tepio|Rumadresix"), ZTANNE)   # [M] "a third of their empire", almost the capital
    take(471, 475, "ZAN", held("UL1", 470, reg("Marshlands|South Wegalia|Cyamaza|Lower Baetep")), DUROBAERASTE)
    take(474, 477, "ZAN", reg("Kainaxarthos"), (850, 1340))                                       # [C] the legions reach Kharaquarum...
    take(478, 480, "UL1", reg("Kainaxarthos"), ZTANNE)                                            # ...and are broken under the foothills
    free(487, 489, held("UL1", 486, reg("The Dragonlands|Dragon Pass|The Farlands")), ZTANNE, True)
    take(487, 492, "ZAN", held("UL1", 486, reg(f"Kainaxarthos|{BHAX}")), (1040, 1260))
    # ---- 500-620: Pax Zanica [C]
    take(500, 520, "ZAN", reg("Western Karksm"), (1130, 1405))                                    # [M] "to the coasts of ... Western Karksm" at its height
    take(505, 545, "ZAN", area("Minya|Kuzit") - tag("KDM"), ADEM)
    take(510, 560, "ZAN", reg("Northern Vetalia") - near((480, 1255), 40), 3323)
    take(568, 572, "WER", reg("Central Werhen") | area("Austphalia|Verchstadt"), ERDUTEGH)          # [M] the failed rebellion "a century" before the fall
    take(573, 581, "ZAN", held("WER", 572), (1520, 1030))
    # Saptarum [C] 550 its greatest extent, 619 the sack
    take(1, 1, "SAP", near(SAPTABI, 16, reg("Borderlands")))
    take(300, 420, "SAP", area("Pjershya"), SAPTABI)
    take(480, 550, "SAP", near(SAPTABI, 58, reg("Borderlands|Old Frontlines")), SAPTABI)
    take(618, 619, "ZAN", held("SAP", 617), (900, 1090))
    # Srrorum [C]
    take(602, 602, "SR2D", near(GORGERRABI, 13, reg("Green Valley")))
    take(603, 610, "SR2D", reg("Green Valley"), GORGERRABI)
    take(622, 654, "SR2D", near((640, 1300), 62, reg("Dragon Pass|The Farlands|Celtica")) - near(JARAHABI, 26), GORGERRABI)
    take(620, 620, "ZAN", area("Setgerrenpi") - {HLIVIKKABI} | near((600, 1290), 26, reg("Central Vetalia")))
    free(621, 621, held("ZAN", 620, reg("Central Vetalia")))
    take(621, 622, "SR2D", held("ZAN", 620, reg("Green Valley")))
    free(669, 676, held("SR2D", 668), GORGERRABI, True)
    # Kana'i and Dolin [C]
    take(598, 602, "KHU", tag("GB8|GB9|GBA") | near(JARAHABI, 18, area("Dragon Pass|Alda|Borysthenes")), 5551)
    take(605, 606, "SV0", tag("SV0"), JARAHABI)
    free(616, 618, held("KHU", 615))
    # [C] 620-632 the west slips away
    take(620, 622, "ROH", held("ZAN", 619, reg("Rohenoa")), (610, 1010))
    free(621, 624, held("ZAN", 620, reg("Northern Vetalia")), (500, 1250))
    take(632, 633, "ROH", held("ZAN", 631, reg("Rohevia")) - group("aralans"), (620, 1120))
    take(632, 640, "ARL", group("aralans") & reg("Rohevia"), (680, 1130))                         # [M] the Racgerri hold the Aralans together
    # ---- 629-669: the Second Ulus and the fall of the Zaraken Empire
    take(629, 632, "UL2", reg("The Dragonlands") | group("dragkhanic_western") & reg("Dragon Pass|The Farlands"), ZTANNE)
    free(598, 638, area("Atamvik|Dumoros") & held("ZRE", 597), (1640, 1440))                         # Alagurs and Selaskusians on the steppe marches
    free(618, 648, area("Thesna|Thessomin|Illornaarsuk") & held("ZRE", 617), (1540, 1440))
    take(636, 640, "UL2", reg("Kainaxarthos"), ZTANNE)
    take(638, 642, "UL2", reg(BHAX), ZEMMAIRTHIA)
    take(642, 648, "UL2", reg("Western Karksm|The Iron Foothills"), (1090, 1400))                   # "wherever they went", though never all of Zarakia
    take(646, 652, "ZRK", held("ZRE", 645, reg("The Golden Foothills|Eastern Karksm")) | area("Zanjan"), KYAXARES, True)   # Those Days of Reckoning
    free(650, 664, held("ZRK", 652, reg("Eastern Karksm")) | area("Zanjan"), MAKOX)
    free(650, 668, held("ZRE", 649), KYAXARES, True)
    take(650, 662, "ZAN", reg("The Iron Foothills|Western Karksm"), (1140, 1330))                    # [C] a southern legion stands in Karksm by 671
    take(655, 666, "ZAN", area("Pabmech|Megkistguggex"), NUNAHNU)
    free(650, 668, area("Golden Pathway"), (1500, 1290))                                            # [M] Orcuz Gundogdu frees the Duny in the 650s
    # ---- 652-670: the Great Northern War [C]
    take(655, 660, "ZAN", area("Southern Dissolved Island"))
    take(661, 662, "ZAN", area("Central Dissolved Island"))
    take(666, 668, "ZAN", area("Northern Dissolved Island") | {1198})


def after_the_collapse():
    free(670, 670, group("dissolved") | {1167, 1198})
    # ---- 670-690: the crisis [C]
    take(671, 671, "WGA", held("ZAN", 670, reg(f"{WEGALIA}|Borderlands|Old Frontlines|Gelica|Marshlands")), BHARAMUNTACHO)
    take(671, 671, "KRK", held("ZAN", 670, reg("Western Karksm|Eastern Karksm")))
    take(671, 672, "ULE", held("UL2", 670, reg(BHAX)), ZEMMAIRTHIA)
    free(673, 676, held("UL2", 672, reg("The Dragonlands|Dragon Pass|The Farlands")), ZTANNE, True)
    free(673, 676, held("UL2", 672, reg("Kainaxarthos")), (850, 1360), True)
    free(673, 674, reg("Upper Baetep") | area("Yaraklas"), (1310, 1320))
    take(675, 675, "SEZ", held("ZAN", 674, reg("Lower Baetep|Usire Baetep")) - near(DUROBAERASTE, 40) | reg("Upper Baetep") | area("Yaraklas"), ADEM)
    # goblins [C]
    take(673, 676, "GOB", (group("goblin") & reg("The Skyreach Passages|Western Skyreach Foothills")) | area("Infuras|Thois|Noao"), 5550)
    take(675, 680, "GOB", reg("The Skyreach Steppes") - area("Golden Pathway") | area("Thesna|Dhidorwen|Dofield|Itiltalik"), (1610, 1260))
    take(672, 677, "GOB", area("Dragon Pass|Alda|Borysthenes|Storanê|Maiôsara") - near(JARAHABI, 9), 5551)
    take(675, 678, "GOB", reg("Celtica|Marshlands") | area("Kathghan|Iberica"), 5551)
    take(677, 679, "GOB", reg("South Wegalia") | area("Remadtudenenn"), RANTATOTUM)
    take(685, 687, "WGA", held("GOB", 684, reg(WEGALIA)), (930, 1080))
    take(686, 688, "WGA", held("GOB", 684, reg("Marshlands")), RANTATOTUM)
    free(685, 688, held("GOB", 684) - reg(f"{WEGALIA}|Marshlands"), (740, 1290), True)
    free(686, 688, reg("Old Frontlines|Gelica"), (760, 1180))                                       # [C] everything west of the Borderlands abandoned
    # Werhen [C]
    take(677, 678, "WER", reg(WERHEN), ERDUTEGH)
    take(679, 680, "ZAN", held("WER", 679), (1520, 1040))
    free(680, 682, reg("Eastern Werhen|Northern Werhen") | area("Schawiy|Deitschod"), (1640, 930))
    take(682, 684, "PUN", held("ZAN", 681, reg("Central Werhen|Pror-Marrenica")), (1520, 1030))
    take(684, 686, "PUN", reg("Yr-Marrenica"), (1540, 1070))
    # Gold dwarves, Zarakens, O-punnz [C]
    free(683, 694, reg("The Iron Foothills") - {RUZEL}, TIUBAN)
    take(683, 684, "ZAN", held("ULE", 682), (1050, 1270))
    take(685, 686, "ZAN", held("KRK", 684), (1110, 1420))
    take(683, 695, "ZRK", area("Mamkunukech|Kashan|Zakaria|Shizar") - near(GURHAK, 9), KYAXARES)
    take(686, 688, "ZAN", held("SEZ", 685) - area("Minya"), TARIKU)
    take(686, 688, "DUN", area("Minya") - tag("KDM"), DJEBA)
    take(685, 689, "WGA", reg("Kainaxarthos"), (850, 1330))
    take(688, 689, "ZAN", held("PUN", 687), DUROBAERASTE)
    take(690, 690, "EGA", held("ZAN", 689))                                                          # [C] the Split
    take(690, 700, "EGA", area("Golden Pathway") & near((1470, 1250), 20), (1450, 1240))
    # ---- 697-800 in the east [C]
    take(694, 697, "GDK", reg("The Iron Foothills") - tag("ET2|ET6|EK6") | area("Orkhoe"), TIUBAN)
    free(697, 698, group("etaredican") & reg("Central Bhaxnmrechtem|Northern Bhaxnmrechtem"))
    free(697, 698, tag("ET2|ET6|EK6"))
    take(697, 701, "ZRK", area("Pabmech|Megkistguggex") - {MAKOX}, KYAXARES)
    free(697, 699, held("EGA", 696, reg("Central Werhen")), (1600, 990))
    take(704, 704, "ZHD", near(MAKOX, 14, reg(KARKSM)))
    take(704, 706, "ZHD", reg("Eastern Karksm") - area("Orkhoe"), MAKOX)
    take(706, 707, "ZHD", reg("The Golden Foothills") - near(GURHAK, 9), MAKOX)
    take(707, 708, "YMH", near(GURHAK, 9, reg("The Golden Foothills")) | area("Iseshdag|Zisak"), GURHAK)
    take(708, 710, "ZHD", reg("Western Karksm"), MAKOX)
    take(714, 717, "ZHD", held("GDK", 713), (1180, 1410))
    take(719, 725, "ZHD", reg("Southern Bhaxnmrechtem|Central Bhaxnmrechtem"), (1080, 1410))
    # Intermarenica [C] 707
    take(707, 707, "KUN", reg("Adanvem") | area("Ka-Telon"), TTEBUZPO)
    take(707, 708, "ILC", held("EGA", 706, reg(MARRENICA)) - area("Ka-Telon"), (1400, 1140))
    free(720, 760, held("ILC", 719, reg("Pror-Marrenica")), (1530, 1000))
    take(747, 749, "ZHW", held("ZHD", 746) - reg("The Iron Foothills") - area("Orkhoe"), MAKOX, True)
    take(747, 748, "GDK", held("ZHD", 746, reg("The Iron Foothills")) | area("Orkhoe"), TIUBAN)
    free(749, 768, area("Koknoppuñ|Ñubgatna|Mattijmunbud") | area("Zeun|Quibaijlez") & held("ZHW", 748), (1165, 1430))
    take(750, 768, "EGA", held("ZHW", 749, reg("Northern Bhaxnmrechtem")), (1050, 1250))
    take(752, 766, "ZRK", reg("The Golden Foothills") - near(GURHAK, 9), KYAXARES)
    # ---- 771-952 the Zakara Kephal [C]
    take(771, 771, "ZKK", held("ZRK", 770), KYAXARES)
    take(772, 782, "ZKK", reg(KARKSM) - area("Orkhoe"), KYAXARES)
    free(789, 789, near((1165, 1430), 22, reg("Western Karksm")))
    take(790, 790, "ZKK", near((1165, 1430), 22, reg("Western Karksm")))
    take(792, 794, "ZKK", held("GDK", 791) - near(TIUBAN, 14), (1220, 1400))
    take(795, 801, "ZKK", reg("Southern Bhaxnmrechtem|Central Bhaxnmrechtem"), (1080, 1410))
    take(815, 850, "ZKK", area("Zanjan|Thesna|Thessomin"), KYAXARES)
    take(845, 880, "ZKK", area("Illornaarsuk|Atamvik") | near(GURHAK, 9, reg("The Golden Foothills")) | area("Zisak|Quibaijlez"), KYAXARES)
    free(896, 898, area("Illornaarsuk|Atamvik|Thesna|Thessomin|Zanjan|Zisak|Hajar|Zarqan"), (1560, 1430))
    take(901, 904, "ZKK", area("Hajar|Zarqan|Zanjan"), KYAXARES)
    take(897, 899, "YMH", near(GURHAK, 9, reg("The Golden Foothills")) | area("Zisak"), GURHAK)
    free(924, 925, group("etaredican|esquelian") & held("ZKK", 923))
    take(924, 928, "EGA", held("ZKK", 923, reg(BHAX)) - group("etaredican"), (1000, 1290))
    take(929, 930, "GDK", held("ZKK", 928, reg("The Iron Foothills")) | area("Orkhoe") | near(TIUBAN, 14), TIUBAN)
    take(934, 934, "ZNC", tag("ZT3"))
    take(934, 941, "ZNC", reg(KARKSM) - area("Orkhoe"), 4728)
    take(943, 946, "ZNC", area("Kashan|Shizar") - near(GURHAK, 9), (1340, 1430))
    free(946, 951, held("ZKK", 945, area("Zarqan|Hajar|Zakaria|Zanjan")), KYAXARES, True)
    take(952, 952, "ZKK", near(KYAXARES, 26, reg("The Golden Foothills")))
    free(954, 962, held("ZNC", 953), MAKOX, True)
    core = closest(KYAXARES, 9, held("ZKK", 954))
    free(955, 970, held("ZKK", 954) - core, KYAXARES, True)
    take(957, 960, "ZAK", core, KYAXARES)
    free(966, 984, core - tag("ZAK"), KYAXARES, True)                                                 # [M] the princes "had grown used to giving orders in their own names"
    # ---- Intermarenica and Werhen again [C]
    take(805, 812, "EGA", reg("Adanvem|Ar-Marrenica|Ur-Marrenica") | near((1530, 1090), 42, reg("Yr-Marrenica")), DUROBAERASTE)
    free(819, 820, near((1450, 1165), 34, reg("Ur-Marrenica")), 3223)
    take(822, 823, "EGA", held("KUN ILC", 822, reg("Ur-Marrenica")) | near((1450, 1165), 34, reg("Ur-Marrenica")))
    take(812, 820, "EGA", reg("Pror-Marrenica") | near((1540, 1000), 40, reg("Central Werhen")), (1480, 1040))
    free(838, 845, held("EGA", 837, reg("Pror-Marrenica|Central Werhen")), (1560, 990))
    take(812, 814, "ILC", reg("Yr-Marrenica") - held("EGA", 812), (1580, 1130))
    take(856, 857, "ILC", held("EGA", 855, reg("Yr-Marrenica")), (1590, 1110))
    take(862, 864, "EGA", reg("Yr-Marrenica"), (1490, 1130))
    free(874, 877, reg("Yr-Marrenica"), (1580, 1070))
    settle(874, 900, "werhen", near((1545, 1080), 26, reg("Yr-Marrenica")), (1540, 1040))
    settle(912, 950, "illorian", near((1545, 1080), 26, reg("Yr-Marrenica")), (1540, 1130))
    take(896, 897, "OPN", near((1450, 1165), 30, reg("Ur-Marrenica")))
    take(899, 902, "OPN", reg("Ur-Marrenica"), (1450, 1165))
    free(908, 940, held("OPN", 907), (1450, 1165), True)
    free(912, 913, reg("Ar-Marrenica"), (1400, 1080))
    # the steppe [C]/[M]
    take(773, 775, "SR4", near(BADFURQORIN, 16), BADFURQORIN)
    take(775, 819, "SR4", near(BADFURQORIN, 40, reg("The Skyreach Steppes|Eastern Skyreach Foothills")), BADFURQORIN)
    free(850, 970, held("SR4", 819) - tag("SR4"), BADFURQORIN, True)
    take(790, 860, "EGA", area("Golden Pathway|Iseshdag") - near(UNKEDAK, 10), (1450, 1230))          # [M] the Razani march on the Duny once recovered
    free(977, 981, held("EGA", 976, area("Golden Pathway|Iseshdag")) - tag("EGA|YGA"), (1500, 1280))
    # ---- 977-998 Jarenam [C]
    take(977, 977, "JRE", near(ZEMMAIRTHIA, 22, reg("Southern Bhaxnmrechtem")))
    take(977, 980, "JRE", reg("Southern Bhaxnmrechtem|Central Bhaxnmrechtem"), ZEMMAIRTHIA)
    take(980, 984, "KAF", tag("KAF"), (1120, 1400))
    take(981, 985, "JRE", reg("Northern Bhaxnmrechtem"), (1020, 1300))
    take(985, 987, "JRE", held("EGA", 984, reg("Cyamaza")) - tag("MJR"), (1100, 1200))
    take(986, 988, "JRE", near((1178, 1165), 48, reg("Lower Baetep")), (1130, 1170))
    take(989, 991, "EGA", held("JRE", 988, reg("Lower Baetep")), DUROBAERASTE)
    free(988, 992, reg("Upper Baetep"), (1310, 1320))
    take(993, 994, "EGY", (reg("Lower Baetep|Cyamaza") | tag("EGY")) - tag("EGM|HF2|MJR|KDM|NEB|PH0|PH2"), TARIKU)
    free(989, 993, held("JRE", 988, reg(BHAX)) - tag("JRE"), (1050, 1250))


def morrigon():
    # Borderlands and Marshlands [C]
    free(697, 698, held("WGA", 696, reg("Borderlands|Marshlands")))
    take(698, 700, "GOB", near((820, 1290), 48, reg("Marshlands|Kainaxarthos")) | near((900, 1235), 34, reg("South Wegalia")) | near((850, 1190), 26, reg("Old Frontlines")), 5551)  # the O'ohune raid
    take(703, 706, "WGA", held("GOB", 702, reg("South Wegalia|Kainaxarthos")), BHARAMUNTACHO)
    free(704, 707, held("GOB", 702) - reg("South Wegalia|Kainaxarthos"), (850, 1190))
    take(712, 712, "SV2", near(SAPTABI, 14, reg("Borderlands")))
    take(708, 709, "WGA", reg("Marshlands"), RANTATOTUM)
    take(738, 740, "HMI", near(BUBDONNO, 12, reg("Kainaxarthos")), BUBDONNO)
    take(740, 744, "HMI", near((825, 1395), 30, reg("Kainaxarthos")) - near((800, 1440), 22), BUBDONNO)
    take(745, 747, "WGA", held("HMI", 744, reg("Kainaxarthos")) - near(BUBDONNO, 9), (850, 1350))
    free(749, 750, reg("Marshlands"))
    take(700, 750, "SOT", near(SOVENERIA, 30, reg("The Dragonlands")), 5017)
    take(754, 757, "SOT", reg("Kainaxarthos"), SOVENERIA)
    take(770, 776, "WGA", near((835, 1370), 26, reg("Kainaxarthos")), (850, 1330))                      # [R] the war swings before 795
    take(790, 795, "SOT", held("WGA", 789, reg("Kainaxarthos")), SOVENERIA)
    take(800, 806, "WGA", reg("Marshlands"), RANTATOTUM)                                                # [C] O-anutebu, d. 819, "repeatedly pacified" them
    free(819, 821, reg("Marshlands"))
    take(826, 827, "WGA", reg("Marshlands"), RANTATOTUM)
    take(866, 868, "WGA", area("Pjershya|Tsezpthynurf") - near(SAPTABI, 14), (880, 1100))
    free(868, 870, reg("Marshlands") | held("WGA", 868, reg("Borderlands")))
    take(922, 924, "WGA", reg("Marshlands"), RANTATOTUM)
    take(956, 956, "MRW", reg("Marshlands"))
    free(957, 960, held("MRW", 956), TELAMON, True)
    take(963, 972, "WGA", near((875, 1262), 26, reg("Marshlands")), RANTATOTUM)
    free(980, 990, held("WGA", 979, reg("Marshlands")), TELAMON)
    take(991, 993, "WGA", reg("Marshlands"), RANTATOTUM)
    free(994, 994, held("WGA", 993, reg("Marshlands")) - tag("WGA"))
    # the Sovenerians [C]
    take(812, 852, "SOT", reg("The Dragonlands") | group("dragkhanic_western") & reg("Dragon Pass|The Farlands") | area("Yaliardhi"), SOVENERIA)
    take(868, 868, "SOV", held("SOT", 867))
    take(870, 902, "SOV", near((780, 1350), 34, reg("Dragon Pass|Marshlands")) - held("WGA", 902), SOVENERIA)
    free(940, 985, held("SOV", 939, reg("The Farlands|Dragon Pass|Marshlands")), SOVENERIA, True)
    free(987, 999, held("SOV", 986) - tag("SOV"), SOVENERIA, True)
    # Vetalia: Rilsidhiar and Lindom
    take(708, 712, "FM9", near((585, 1262), 16, reg("Central Vetalia")))
    take(712, 780, "FM9", near((580, 1262), 40, reg("Central Vetalia|Northern Vetalia")), (580, 1262))
    free(850, 960, held("FM9", 849) - tag("FM9"), (580, 1262), True)
    take(705, 712, "VT3", closest(LINUPOM, 3, tag("VT3")), LINUPOM)                                         # [M] refugees from Zanisite rule; date [R]
    take(780, 930, "VT3", near(LINUPOM, 62, reg("Western Vetalia")), LINUPOM)
    # Rohenoa: one Aralan kingdom, then many [M]
    take(700, 790, "ARL", reg("Rohevia") | area("Mustroige|Numluñapal|Rohenoa"), (680, 1130))
    free(840, 950, held("ARL", 839) - tag("ARL"), (680, 1130), True)
    take(820, 900, "BRE", near((640, 1030), 42, reg("Rohenoa")), (640, 1030))
    free(860, 960, held("ROH", 859), (620, 1040), True)
    # Green Valley, Dragon Pass
    take(669, 675, "SV1", closest((650, 1300), 2, tag("SV1")))
    take(990, 997, "HOB", tag("HOB"), 4187)
    # Arzocan and the north are in north()


def north():
    # Drow invasions [C] 678-852
    take(678, 684, "DRW", area("Xevza|Nimzur|Idorzam|Mavruzc"), 1249)
    take(684, 723, "DRW", area("Kosrdullaidh|Yivzrem|Arnuczm|Faldulcu|Lannorddadals"), 1249)
    take(690, 740, "IOL", reg("Herulia"), 1228)
    take(720, 789, "DRW", reg("Balthazaria|Norrfalian Highlands"), 1078)
    take(760, 789, "DRW", area("Natschenland|Ggieinreid|Yngvwiilsdul|Loerrerr"), 1249)
    free(792, 793, near(RIDONNORR, 22) | near(BALTHAZARIA, 12))
    take(795, 796, "BLZ", near(BALTHAZARIA, 14, reg("Balthazaria")), BALTHAZARIA)
    take(797, 814, "BLZ", reg("Balthazaria"), BALTHAZARIA)
    free(796, 818, held("DRW", 795, reg("Norrfalian Highlands")), RIDONNORR)
    take(823, 823, "HRU", near(DAWAON, 24, reg("Herulia")), DAWAON)
    take(824, 840, "HRU", reg("Herulia"), DAWAON)
    take(860, 894, "HRU", near((1500, 720), 52, reg("Norrfalian Highlands")) | area("Lannorddadals"), DAWAON)
    take(818, 845, "BLZ", near(BALTHAZARIA, 62, reg("Norrfalian Highlands|Western Arzocan")) - area("Xevza"), BALTHAZARIA)
    free(818, 852, held("DRW", 817) - area("Xevza"), 1249, True)
    free(852, 852, held("DRW", 851))
    free(930, 956, held("HRU", 929) - reg("Herulia"), DAWAON, True)
    free(935, 992, held("BLZ", 934) - tag("BLZ"), BALTHAZARIA, True)
    take(988, 989, "HRB", near(DAWAON, 27, reg("Herulia")), (1520, 730))
    free(989, 991, near((1545, 735), 18, reg("Herulia")) & held("HRU HRB", 989))
    take(989, 993, "DRW", area("Xevza|Nimzur") | near(1078, 26), 1249)
    free(996, 998, held("DRW", 995) - tag("DE0|DE1|DE2|DE3"), 1228)
    take(997, 997, "GN1", tag("GN1"))
    take(997, 997, "GN2", tag("GN2"))
    take(999, 999, "NR5", tag("NR5"), DAWAON)
    # Polaria [C]
    take(974, 978, "JMN", tag("JMN"), ASGAVSKOO)
    # Stellaric [M] a century-old quarrel over taxes; the rest [R]
    take(310, 420, "STF", area("Northstar"), CUWA)
    take(700, 705, "GCS", held("STF", 699), CUWA)
    take(740, 860, "GCS", near(CUWA, 34, reg("Central Ernorrfalie")), CUWA)
    free(880, 950, held("GCS", 879) - tag("GCS|DR7"), CUWA, True)
    take(920, 920, "DR7", tag("DR7"))
    # Pomerans [M] Gardowie's league, "a shadow of what it once was"; dates [R]
    take(640, 720, "POM", near(WIAALDA, 30, reg("Ponoramia")), WIAALDA)
    take(720, 850, "POM", culture("Pomeran") & reg("Ponoramia"), WIAALDA)
    free(870, 988, held("POM", 869) - tag("PT5"), WIAALDA, True)


def arteon_and_the_isles():
    # ---- Horteon [C]
    west = reg("Nova Atheus") - group("gnome")
    take(1, 1, "ATD", near(OUSRED, 62, west))
    take(4, 30, "ATD", near(OUSRED, 80, west), OUSRED)
    free(8, 14, near((760, 340), 30, west), (790, 350))
    take(40, 47, "ATD", west - area("Vaus") | area("Nasaasa|Meaelva"), OUSRED)
    take(50, 110, "ATD", near(USSON, 62, reg("Cymevia")), USSON)
    free(115, 135, held("ATD", 114, reg("Cymevia")) - near(USSON, 12) - near(360, 8), (970, 380))
    free(135, 160, area("Oususous") & held("ATD", 134), (800, 350))
    take(405, 409, "ATD", west - near((800, 365), 14), OUSRED)
    take(410, 440, "ATD", area("Nasaasa|Solak|Meaelva"), USSON)
    take(470, 600, "ATD", near(USSON, 60, reg("Cymevia")), USSON)
    take(635, 636, "ATH", held("ATD", 634, reg("Nova Atheus")), OUSRED)
    take(635, 636, "ACY", held("ATD", 634, reg("Cymevia")), USSON)
    take(645, 658, "ATH", near((840, 392), 34, reg("Cymevia")), OUSRED)
    take(700, 712, "ACY", held("ATH", 699, reg("Cymevia")) | near((805, 360), 26, reg("Nova Atheus")), USSON)
    take(742, 756, "ATH", near((825, 385), 42, reg("Nova Atheus|Cymevia")), OUSRED)
    take(800, 815, "ACY", near((850, 400), 40, reg("Cymevia")), USSON)
    take(845, 856, "ATH", tag("ATH") & reg("Cymevia|Nova Atheus"), OUSRED)
    take(850, 856, "ACY", held("ATH", 849, reg("Cymevia")) - tag("ATH"), USSON)
    free(700, 850, area("Lusagyugh|Bayburd") & held("ACY", 699), (980, 390))
    free(858, 940, (held("ATH", 857) - tag("ATH")) | (held("ACY", 857) - tag("ACY")))
    take(876, 885, "CEP", group("high_elves") & reg("Northern Eptelon"), (940, 540))
    # ---- Arteon [C]
    take(1, 1, "NIV", group("horteonian") & reg("Northern Arteon") | near((760, 515), 34, reg("Northern Arteon")))
    free(150, 195, held("NIV", 149), (760, 515), True)
    colonies = group("high_elves") & reg("Northern Arteon|Mtslasria")
    malvan = near(SHALL, 30, reg("Nalasahilnava"))
    take(95, 99, "USR", colonies | tag("ESQ|LTX"), (640, 560))
    take(95, 100, "MAL", closest(SHALL, 5, malvan), SHALL)
    free(125, 160, held("USR", 124) - tag("ESQ|LTX") - closest((640, 560), 3, colonies), (640, 560), True)
    take(160, 162, "ATD", tag("ESQ|LTX") | held("USR", 161))
    take(175, 197, "ATD", reg("Mtslasria") - area("Asherakhena") | near((720, 545), 40, reg("Northern Arteon")), (640, 540))
    free(198, 240, held("ATD", 197, reg("Mtslasria|Northern Arteon")) - colonies, SAOUSVAD)
    take(260, 498, "ATD", near((660, 565), 62, reg("Mtslasria|Northern Arteon")), (650, 550))
    take(497, 498, "ATD", near((665, 632), 24, reg("Agadzewgmen|Mtslasria")), (650, 580))
    free(498, 503, near((665, 632), 34, reg("Agadzewgmen|Mtslasria")) & held("ATD", 498), (690, 650))
    take(210, 420, "MAL", malvan, SHALL)
    take(567, 575, "ALS", near(SAOUSVAD, 26, reg("Agadzewgmen|Mtslasria")), SAOUSVAD)
    take(576, 640, "ALS", group("high_half_elves") & reg("Agadzewgmen|Mtslasria") | near(SAOUSVAD, 32, reg("Agadzewgmen")), SAOUSVAD)
    take(587, 596, "ATD", near((735, 555), 46, reg("Northern Arteon|Mtslasria")) - held("ALS", 586), (670, 550))
    take(626, 626, "USR", held("ATD", 625, reg("Mtslasria|Northern Arteon")))
    take(626, 631, "DMR", near((690, 560), 34, reg("Mtslasria|Northern Arteon")) - held("ALS", 626), (680, 550))
    take(690, 860, "DMR", tag("DMR"), (690, 560))
    take(640, 641, "ESQ", tag("ESQ"))                                                                       # [M] the serfs rise after 635
    take(650, 651, "LTX", tag("LTX"))
    take(1, 1, "MYC", reg("Agadzewgmen") & (area("Upper Myahudyazan|Lower Myahudyazan")))
    take(755, 758, "YEZ", near(YEZA, 14, reg("Agadzewgmen")), YEZA)
    take(758, 778, "YEZ", area("Upper Myahudyazan|Lower Myahudyazan"), YEZA)
    take(778, 778, "MH1", held("YEZ", 777))
    take(779, 894, "MH1", near((745, 645), 58, reg("Agadzewgmen|Northern Arteon|Mtslasria")) - held("ALS", 779) - near((690, 560), 34), YEZA)
    free(900, 972, held("MH1", 899) - tag("MH1"), YEZA, True)
    free(700, 800, held("USR", 699), (740, 540), True)
    free(760, 900, held("ALS", 759) - tag("ALS"), SAOUSVAD, True)
    free(890, 975, held("DMR", 889) - tag("DMR"), (640, 560), True)
    # ---- the snakefolk [C]/[M]
    take(1, 1, "ULA", reg("Austropetolian Archipelago|Southern Austropetolian Isles|Northern Austropetolian Isles"))
    take(183, 184, "UPL", tag("UPL"))                                                                        # [C] Heskoh
    take(200, 330, "ULA", near((905, 720), 26, reg("Southern Eptelon")), (900, 760))                         # [M] slavers on the Eptelonian shore; [R]
    free(420, 560, held("ULA", 419, reg("Southern Eptelon")), (900, 680))
    take(655, 660, "ULB", held("ULA", 654, reg("Southern Austropetolian Isles")) | near((970, 890), 36, reg("Austropetolian Archipelago")), SIZNL)   # [M] the twin sons' war
    free(670, 670, held("ULA ULB", 669))
    take(680, 700, "UPJ", closest(SIZNL, 5, tag("UPJ")), SIZNL)
    take(720, 930, "UPJ", tag("UPJ"), SIZNL)
    take(705, 760, "UP4", tag("UP4"), IPRNK)
    take(1, 1, "SEA", group("sea_elves") & reg("Central Omniluxian Isles"))
    free(670, 670, held("SEA", 669))
    # ---- the eastern isles [M]; every date [R]
    take(1, 1, "AS1", reg("Northern Dawostir"))
    free(120, 880, held("AS1", 119) - tag("AS1"), (3324, 1125), True)
    take(1, 1, "AS3", reg("Ousri Nomas"))
    free(200, 760, held("AS3", 199) - tag("AS3"), (3660, 1665), True)
    take(690, 830, "MUI", reg("Wiishmshoo"), 4673)
    take(1, 1, "SAA", near((3850, 1640), 30, reg("Wuruwijab")))
    take(150, 420, "SAA", reg("Wuruwijab|Yugjigun"), (3850, 1640))
    free(890, 905, held("SAA", 889) - tag("SAA"), (3850, 1640), True)
    # ---- offshore [M]
    take(977, 980, "KHF", tag("AZQ|QTB|QTR"), 6026)


# Realms of 1000 LC whose founding the lore dates: tag -> (first year, last year).
MODERN = {
    "IC8": (929, 935), "YGA": (929, 933), "EGM": (989, 992), "SV6": (848, 890), "SV5": (900, 960), "SV3": (880, 960), "SV7": (880, 950), "SV8": (890, 955),
    "SV4": (996, 996), "SV2": (930, 990), "HO4": (999, 999), "ACY": (880, 940), "ATH": (870, 930), "MAL": (860, 940), "AUV": (610, 640), "SVC": (700, 760),
    "FM9": (930, 960), "AZQ": (993, 995), "QTB": (993, 995), "QTR": (993, 995), "GB8": (720, 800), "GB9": (720, 800), "GBA": (760, 840), "MO0": (934, 950),
    "MO1": (936, 960), "MO4": (938, 962), "HF2": (985, 992), "HF1": (980, 990), "AGE": (988, 996), "PIL": (989, 996), "AKH": (990, 997), "PTH": (989, 997), "SNP": (990, 997),
    "MJR": (988, 992), "EGY": (993, 996), "PH1": (993, 996), "PH0": (993, 996), "DNY": (978, 996), "NR7": (990, 997), "NR8": (991, 998), "NR6": (991, 996), "BLZ": (985, 993),
    "PW3": (900, 985), "PW1": (905, 985), "ITC": (912, 935), "IT8": (912, 938), "IP6": (913, 960), "IP7": (913, 958), "IP8": (925, 965), "IF3": (902, 910),
    "SOV": (870, 990), "CFW": (930, 955), "SKU": (700, 780), "SVI": (690, 760), "ZTC": (955, 958), "ZT3": (955, 975), "AKK": (931, 962), "LRS": (931, 950), "YMH": (940, 975),
    "KDM": (1, 2), "DUN": (900, 960), "ESQ": (640, 700), "LTX": (650, 700), "PT5": (988, 994), "SR4": (960, 970), "JRE": (993, 998), "UCT": (955, 985),
}


def kings_of_eptelon():
    """The thirty-one petty kings of the interior [M]: clans divided for generations. Every date [R]."""
    inner = reg("Southern Eptelon|Northern Eptelon")
    kings = sorted(t for t in REALMS if t.startswith("ZL"))
    taken_now = {p for p in inner if ROWS[p][3] >= 0}
    for t in kings:
        seat, mine, n = REALMS[t][5], set(BY["tag"][t]), noise("king", t)
        first = 540 + int(n * 330)
        open_land = lambda year: {p for p in inner - taken_now if all(k is None for _, k in crowns[p])} | mine
        take(first, first + 24, t, mine, seat)
        spread = first + 60 + int(noise("spread", t) * 50)      # a good generation...
        gained = closest(seat, len(mine) + 2 + int(noise("reach", t) * 4), open_land(spread)) - mine
        take(spread, spread + 30, t, gained, seat)
        free(spread + 70, min(985, spread + 70 + int(noise("fall", t) * 60)), gained, seat, True)   # ...and the raiders after it


def realms_of_the_present():
    """The borders of 1000 LC, reached only in the final decades."""
    for t, lands in BY["tag"].items():
        lands = {p for p in lands if p in crowns}
        first, last = MODERN.get(t, (0, 0))
        if not first:
            first = 961 + int(noise("rise", t) * 27)
            last = min(998, first + 4 + round(min(len(lands), 24) * (0.6 + noise("grow", t))))
        seat = REALMS[t][5] if REALMS[t][5] in ROWS else sorted(lands)[0]
        order = sorted(lands, key=lambda p: far(p, seat) * (0.84 + 0.32 * noise(t, p)))
        for i, p in enumerate(order):
            year = first + round((last - first) * i / max(1, len(order) - 1))
            line = crowns[p]
            if at(crowns, p, 999) == t:
                continue
            # never cut short a dated crown: wait until the land is free
            busy = max((y for y, _ in line), default=1)
            now = at(crowns, p, year)
            if now is not None or busy > year:
                year = min(999, max(year, busy + 1 + int(noise("wait", p) * 3)))
            put(crowns, p, year, t)
    for p, r in ROWS.items():  # country that no crown claims in 1000 LC
        if p in crowns and r[3] < 0 and at(crowns, p, 999) is not None:
            put(crowns, p, 970 + int(noise("wild", p) * 29), None)


def exact():
    """[C] A moving front reaches these cities a year or two early or late; the chronicle names the year."""
    for city, year, key in [(TIUBAN, 61, "ZAN"), (TARIKU, 58, "ZAN"), (SAPTABI, 619, "ZAN"), (MAKOX, 704, "ZHD"), (KYAXARES, 707, "ZHD"), (KYAXARES, 946, "ZNC"),
                            (ZEMMAIRTHIA, 977, "JRE"), (DAWAON, 823, "HRU"), (BADFURQORIN, 773, "SR4"), (TARIKU, 987, "JRE"), (TARIKU, 993, "EGY"), (SHOPLOTAN, 999, "HO4")]:
        line = crowns[city]
        i = min((i for i, e in enumerate(line) if e[1] == key), key=lambda i: abs(line[i][0] - year), default=None)
        if i is None or abs(line[i][0] - year) > 12:
            raise SystemExit(f"{key} never takes {ROWS[city][1]} near {year} LC")
        line[i] = (year, key)
        crowns[city] = [e for j, e in enumerate(line) if j == i or (e[0] < year if j < i else e[0] > year)]


# ---------------------------------------------------------------- where each entry of the chronicle happened
# (year, words that begin or appear in the entry) -> places to mark, and optionally a wider view:
#   ints are territories and are marked with a pin; "r:Region", "a:Area", and "k:CROWN" widen the view without a pin.
from world_history_places import FOUNDED, PLACES, RENAMED, UNDATED  # noqa: E402

PLACES = PLACES | new_world.PLACES


NAMED = {r[0]: r[5] for r in REALMS.values()} | {r[1]: p for p, r in reversed(list(ROWS.items()))}


def view_of(token: str, year: int) -> set[int]:
    kind, name = token.split(":", 1)
    if kind == "r":
        return reg(name)
    if kind == "a":
        return area(name)
    return held(name, min(999, year)) or held(name, max(1, year - 1))


def events():
    out, missing = [], []
    def mended(text):  # misspellings since put right on the pages; world-map.js may still hold the old wording
        return text.replace("at its greatest extend,", "at its greatest extent,").replace("witht eh", "with the")
    chronicle = [[year, places, mended(text), page, None] for year, places, text, page in MAP["events"] if text] + [[year, [], text, page, places] for year, text, page, places in UNDATED]
    for year, marks, text, page, given in sorted(chronicle, key=lambda e: e[0]):
        found = given or next((v for (y, words), v in PLACES.items() if y == year and words in text), None)
        if found is None:
            missing.append((year, text[:80]))
            found = marks
        pins = [p if isinstance(p, int) else NAMED[p] for p in found if isinstance(p, int) or ":" not in p]
        wide = set().union(*[view_of(t, year) for t in found if isinstance(t, str) and ":" in t])
        box = None
        if wide:
            pts = [spot(p) for p in wide | set(pins)]
            xs, ys = sorted(x for x, _ in pts), sorted(y for _, y in pts)
            box = [xs[0] - 8, ys[0] - 8, xs[-1] + 8, ys[-1] + 8]
        out.append([year, pins, text, page] + ([box or 0, 1] if given else [box] if box else []))
    if missing:
        raise SystemExit("chronicle entries without a place in tools/world_history_places.py:\n" + "\n".join(f"  {y}: {t}" for y, t in missing))
    return out


# Spot checks against the chronicle: (year, territory, who should hold it).
CHECKS = [
    (706, KYAXARES, "ZRK"), (707, KYAXARES, "ZHD"), (945, KYAXARES, "ZKK"), (946, KYAXARES, "ZNC"), (951, KYAXARES, "ZNC"), (965, KYAXARES, "ZAK"), (972, KYAXARES, "ZAK"), (985, KYAXARES, "ZAK"),
    (60, TIUBAN, "AZE"), (57, TARIKU, "BAE"), (58, TARIKU, "ZAN"), (618, SAPTABI, "SAP"), (976, ZEMMAIRTHIA, "EGA"), (977, ZEMMAIRTHIA, "JRE"), (986, TARIKU, "EGA"), (992, TARIKU, "EGA"), (993, TARIKU, "EGY"),
    (1, DUROBAERASTE, "EAG"), (43, DUROBAERASTE, "EAG"), (44, DUROBAERASTE, "ZAN"), (57, DJEBA, "BAE"), (60, DJEBA, "DUN"), (59, TARIKU, "ZAN"),
    (50, TIUBAN, "AZE"), (61, TIUBAN, "ZAN"), (60, BHARAMUNTACHO, None), (66, BHARAMUNTACHO, "ZAN"), (92, ZEMMAIRTHIA, "ZAN"), (100, KYAXARES, "SHZ"), (300, KYAXARES, "ZRE"), (300, MAKOX, "ZRE"),
    (335, BHARAMUNTACHO, "Z3C"), (354, BHARAMUNTACHO, "ZAN"), (400, PETRAMONIS, "UNE"), (470, ZEMMAIRTHIA, "UL1"), (493, ZEMMAIRTHIA, "ZAN"), (478, ZTANNE, "UL1"), (550, SAPTABI, "SAP"), (619, SAPTABI, "ZAN"),
    (611, GORGERRABI, "SR2D"), (622, HLIVIKKABI, "SR2D"), (606, JARAHABI, "SV0"), (643, ZEMMAIRTHIA, "UL2"), (669, PETRAMONIS, "UNE"), (669, KYAXARES, None), (671, BHARAMUNTACHO, "WGA"), (672, NUNAHNU, "KRK"),
    (675, ADEM, "SEZ"), (679, RANTATOTUM, "GOB"), (678, ERDUTEGH, "WER"), (689, BHARAMUNTACHO, "WGA"), (690, DUROBAERASTE, "EGA"), (690, RANTATOTUM, "WGA"), (690, SOVENERIA, "WGA"),
    (699, TIUBAN, "GDK"), (703, KYAXARES, "ZRK"), (705, MAKOX, "ZHD"), (708, KYAXARES, "ZHD"), (711, NUNAHNU, "ZHD"), (709, TTEBUZPO, "KUN"), (720, TIUBAN, "ZHD"), (726, ZEMMAIRTHIA, "ZHD"), (713, SAPTABI, "SV2"),
    (715, TELAMON, "WGA"), (751, TELAMON, None), (742, BUBDONNO, "HMI"), (758, SOVENERIA, "SOT"), (771, KYAXARES, "ZKK"), (783, MAKOX, "ZKK"), (775, BADFURQORIN, "SR4"), (789, 1078, "DRW"), (789, BALTHAZARIA, "DRW"),
    (796, BALTHAZARIA, "BLZ"), (796, SOVENERIA, "SOT"), (802, ZEMMAIRTHIA, "ZKK"), (813, TTEBUZPO, "EGA"), (822, DAWAON, "IOL"), (823, DAWAON, "HRU"), (828, TELAMON, "WGA"), (869, SOVENERIA, "SOV"),
    (852, ERDUTEGH, None), (880, KYAXARES, "ZKK"), (894, YEZA, "MH1"), (903, 3223, "OPN"), (911, 2917, "EGA"), (914, 2917, "IP6"), (929, ZEMMAIRTHIA, "EGA"), (931, TIUBAN, "AKK"), (942, MAKOX, "ZNC"),
    (946, KYAXARES, "ZNC"), (952, KYAXARES, "ZKK"), (978, ZEMMAIRTHIA, "JRE"), (988, TARIKU, "JRE"), (992, TARIKU, "EGA"), (994, TARIKU, "EGY"), (995, TELAMON, None), (992, TELAMON, "WGA"), (997, SHOPLOTAN, None), (999, DAWAON, "NR5"),
]


def main() -> None:
    first_peoples()
    drift()
    zani_and_the_south()
    after_the_collapse()
    morrigon()
    north()
    arteon_and_the_isles()
    kings_of_eptelon()
    new_world.write(globals())
    realms_of_the_present()
    exact()

    off = [(y, ROWS[p][1], at(crowns, p, y), want) for y, p, want in CHECKS if p in crowns and at(crowns, p, y) != want]
    print(len(CHECKS) - len(off), "of", len(CHECKS), "spot checks hold")
    for year, place, got, want in off:
        print(f"   {year} LC {place}: map says {got}, chronicle says {want}")
    names, realms = [], {}

    def number(key):
        if key not in names:
            names.append(key)
        return names.index(key)

    lines, moves = {}, {}
    for p in sorted(crowns):
        years = sorted({y for y, _ in crowns[p]} | {y for y, _ in peoples[p]})
        line, last = [], None
        for y in years:
            crown = at(crowns, p, y)
            folk = at(peoples, p, y)
            if ROWS[p][3] < 0 and y > 955 and crown is None and folk != "hollowed":
                folk = folk if y < 955 + int(noise("fade", p) * 40) else ""
            key = crown if crown is not None else ("~" + folk if folk else "")
            if key != last:
                line += [y, number(key)]
                if last is not None:
                    moves[y] = moves.get(y, 0) + 1
                last = key
        if line != [1, number("")]:
            lines[p] = line
    for key in names:
        if key.startswith("~"):
            name, page = PEOPLES[key[1:]]
            hue = noise("hue", key) * 360
            realms[key] = [name, folk_color(key[1:], hue), page]
        elif key in CROWNS:
            realms[key] = CROWNS[key]
        elif key and key not in REALMS:
            raise SystemExit(f"unnamed crown {key}")
    body = {"names": names, "realms": realms, "lands": lines, "events": events(), "founded": FOUNDED, "renamed": RENAMED}
    text = json.dumps(body, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    head = "/* Generated by tools/generate_world_history.py. Edit that file, not this one. */\n"
    (DATA / "world-history.js").write_text(head + f"window.OMNI_HISTORY={text};\n", encoding="utf-8", newline="\n")
    wrong = [p for p in crowns if ROWS[p][3] >= 0 and at(crowns, p, 999) != TAGS[ROWS[p][3]]]
    print(len(lines), "territories;", sum(moves.values()), "changes of hands in", len(moves), "different years;", len(body["events"]), "entries placed;", len(wrong), "territories not in their 1000 LC realm by 999")
    if wrong:
        print("  ", [(p, ROWS[p][1], at(crowns, p, 999), TAGS[ROWS[p][3]]) for p in wrong[:12]])


def folk_color(key: str, hue: float) -> list[int]:
    """Quiet earth tones, so that crowns stand out against peoples."""
    group_of = {v: k for k, v in reversed(list(OF_GROUP.items()))}
    base = MAP["groups"].get(group_of.get(key, ""), ["", None])[1]
    if not base:
        i, f = int(hue // 60) % 6, hue / 60 % 1
        v, a, b, c = 150, 96, 150 - 54 * f, 96 + 54 * f
        base = [(v, c, a), (b, v, a), (a, v, c), (a, b, v), (c, a, v), (v, a, b)][i]
    return [round(c * 0.30 + g * 0.70) for c, g in zip(base, (104, 98, 86))]


if __name__ == "__main__":
    main()
