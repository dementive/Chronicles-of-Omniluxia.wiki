#!/usr/bin/env python3
"""Build evidence-rich campaign profiles for every generated country article.

The mod setup and localization files are treated as canon. The script reports
missing authored data explicitly and keeps interpretation close to mechanics.
"""

from __future__ import annotations

import collections
import html
import os
import re
from pathlib import Path

from editorial_refinement import (
    END,
    START,
    government_sentence,
    link,
    military_sentence,
    scale_sentence,
)


ROOT = Path(__file__).resolve().parents[1]
MOD = Path(os.environ.get(
    "OMNILUXIA_MOD",
    Path.home() / "Documents" / "Paradox Interactive" / "Imperator" / "mod" / "Omniluxia",
))
PROFILE_START = "<!-- campaign-profile:start -->"
PROFILE_END = "<!-- campaign-profile:end -->"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="ignore")


def balanced_blocks(text: str, pattern: str):
    for match in re.finditer(pattern, text, re.M):
        depth = 1
        cursor = match.end()
        while cursor < len(text) and depth:
            if text[cursor] == "{":
                depth += 1
            elif text[cursor] == "}":
                depth -= 1
            cursor += 1
        yield match, text[match.end():cursor - 1]


def pretty(key: str) -> str:
    special = {"yedidyah": "Yedidyah", "wedidyah": "Wedidyah", "jedidyah": "Jedidyah"}
    return special.get(key.casefold(), key.replace("_", " ").replace("-", " ").title())


def clean_loc(value: str) -> str:
    for _ in range(2):
        if not any(mark in value for mark in ("Ã", "Â", "â€", "ðŸ")):
            break
        try:
            repaired = value.encode("cp1252").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            break
        if sum(repaired.count(mark) for mark in ("Ã", "Â", "â€", "ðŸ")) < sum(value.count(mark) for mark in ("Ã", "Â", "â€", "ðŸ")):
            value = repaired
        else:
            break
    value = value.replace("\\n", " ").replace("#!", "")
    value = re.sub(r"#[A-Z][A-Z0-9_]*\s*", "", value)
    value = re.sub(r"\[([^\].]+)\.Get[^]]+\]", r"\1", value)
    return re.sub(r"\s+", " ", value).strip()


def localization() -> dict[str, str]:
    values = {}
    for path in (MOD / "localization" / "english").rglob("*.yml"):
        for line in read(path).splitlines():
            match = re.match(r'^\s*([A-Za-z0-9_.-]+):(?:\d+)?\s*"(.*)"\s*$', line)
            if match:
                values[match.group(1).casefold()] = clean_loc(match.group(2))
    return values


def country_blocks() -> dict[str, str]:
    text = read(MOD / "setup" / "main" / "02_countries.txt")
    return {m.group(1): block for m, block in balanced_blocks(text, r"^\s*([A-Z][A-Z0-9]{2})\s*=\s*\{")}


def culture_groups(loc: dict[str, str]):
    by_culture = {}
    for path in (MOD / "common" / "cultures").glob("*.txt"):
        text = read(path)
        top = next(iter(balanced_blocks(text, r"^\s*([A-Za-z0-9_]+)\s*=\s*\{")), None)
        if not top:
            continue
        match, body = top
        group = match.group(1)
        culture_block = next(iter(balanced_blocks(body, r"^\s*culture\s*=\s*\{")), None)
        cultures = re.findall(r"^\s*([A-Za-z0-9_]+)\s*=\s*\{", culture_block[1], re.M) if culture_block else []
        ethnicity_block = next(iter(balanced_blocks(body, r"^\s*ethnicities\s*=\s*\{")), None)
        ethnicities = re.findall(r"=\s*([A-Za-z0-9_]+)", ethnicity_block[1]) if ethnicity_block else []
        for culture in cultures:
            by_culture[culture] = {
                "group": group,
                "group_name": loc.get(group.casefold(), pretty(group)),
                "cultures": cultures,
                "culture_names": [loc.get(item.casefold(), pretty(item)) for item in cultures],
                "ethnicities": [pretty(item) for item in ethnicities],
            }
    return by_culture


def province_data():
    provinces = {}
    for path in (MOD / "setup" / "provinces").glob("*.txt"):
        text = read(path)
        for match, block in balanced_blocks(text, r"^\s*(\d+)\s*=\s*\{"):
            def field(name):
                found = re.search(rf"\b{name}\s*=\s*\"?([A-Za-z0-9_'-]+)", block)
                return found.group(1) if found else ""
            population = sum(int(number) for number in re.findall(r"\bamount\s*=\s*(\d+)", block))
            provinces[int(match.group(1))] = {
                "culture": field("culture"),
                "religion": field("religion"),
                "terrain": field("terrain"),
                "trade": field("trade_goods"),
                "rank": field("province_rank"),
                "population": population,
            }
    return provinces


def ruler_data(loc: dict[str, str]):
    rulers = {}
    for path in (MOD / "setup" / "characters").glob("*.txt"):
        text = read(path)
        country_match = re.search(r'country\s*=\s*"([A-Z][A-Z0-9]{2})"', text)
        ruler_match = re.search(r"set_as_ruler\s*=\s*char:(\d+)", text)
        if not country_match or not ruler_match:
            continue
        ruler_id = ruler_match.group(1)
        char = None
        for match, block in balanced_blocks(text, r"^\s*(\d+)\s*=\s*\{"):
            if match.group(1) == ruler_id:
                char = block
                break
        if char is None:
            continue
        first = re.search(r'first_name\s*=\s*"([^\"]+)"', char)
        family = re.search(r"\.fam:([^\s\r\n]+)", char)
        birth = re.search(r"birth_date\s*=\s*([0-9.]+)", char)
        culture = re.search(r'culture\s*=\s*"([^\"]+)"', char)
        religion = re.search(r'religion\s*=\s*"([^\"]+)"', char)
        stats = {}
        for key in ("martial", "charisma", "finesse", "zeal"):
            found = re.search(rf"add_{key}\s*=\s*(-?\d+)", char)
            if found:
                stats[key] = int(found.group(1))
        traits = re.findall(r'add_trait\s*=\s*"([^\"]+)"', char)
        rulers[country_match.group(1)] = {
            "first": first.group(1) if first else "Unnamed",
            "family": family.group(1) if family else "",
            "birth": birth.group(1) if birth else "",
            "culture": culture.group(1) if culture else "",
            "religion": religion.group(1) if religion else "",
            "stats": stats,
            "traits": [loc.get(t.casefold(), pretty(t.removesuffix("_trait"))) for t in traits],
        }
    return rulers


def panel_data(text: str):
    match = re.search(r"<!-- country-data:start -->(.*?)<!-- country-data:end -->", text, re.S)
    if not match:
        return None
    return {
        html.unescape(re.sub(r"<[^>]+>", "", key)).strip(): html.unescape(re.sub(r"<[^>]+>", "", value)).strip()
        for key, value in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", match.group(1), re.S)
    }


def owned_ids(block: str):
    match = re.search(r"own_control_core\s*=\s*\{([^}]*)\}", block, re.S)
    return [int(value) for value in re.findall(r"\d+", match.group(1))] if match else []


def distribution(ids, provinces, key, loc, limit=5):
    counts = collections.Counter()
    for pid in ids:
        item = provinces.get(pid, {})
        value = item.get(key, "")
        if value:
            counts[value] += max(1, item.get("population", 0))
    total = sum(counts.values()) or 1
    return [(loc.get(name.casefold(), pretty(name)), count, round(count / total * 100)) for name, count in counts.most_common(limit)]


def list_words(items):
    items = list(items)
    if not items:
        return "none recorded"
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + f", and {items[-1]}"


def religion_target(name: str, key: str = ""):
    pages = {p.stem.casefold().replace("_", "-"): p.stem for p in ROOT.glob("*.md")}
    display_key = name.casefold().replace(" ", "-").replace("_", "-")
    aliases = {
        "helluvian": "Helluvianism", "zanisite": "Zanisite", "zainudian": "Zainudianism",
        "yedidyhan": "Yedidyhan", "blood-stained": "Blood-Stained", "zerywanic": "Zerywanic",
        "cult-of-the-soul": "Soul_Cult", "lupinite": "Lupinite", "viktreic": "Viktreic",
        "seekism": "Seekism", "shamanist": "Shamanist", "stellaric": "Stellaric",
        "the-first-emperor": "Zanisite", "imperial-pantheon": "Zanisite",
        "beatepian-pantheon": "Baetepian", "baetepian-pantheon": "Baetepian",
    }
    religion_key = key.casefold().replace("_", "-")
    return aliases.get(religion_key, aliases.get(display_key, pages.get(religion_key, pages.get(display_key))))


def profile(title, data, block, ruler, group, provinces, loc):
    tag = data["Game Tag"]
    ids = owned_ids(block)
    culture_key = re.search(r"primary_culture\s*=\s*([A-Za-z0-9_]+)", block)
    religion_key = re.search(r"religion\s*=\s*([A-Za-z0-9_]+)", block)
    culture_key = culture_key.group(1) if culture_key else data["Primary Culture"].casefold().replace(" ", "_")
    religion_key = religion_key.group(1) if religion_key else data["Faith"].casefold().replace(" ", "_")
    culture_dist = distribution(ids, provinces, "culture", loc)
    religion_dist = distribution(ids, provinces, "religion", loc)
    terrain_dist = distribution(ids, provinces, "terrain", loc, 4)
    trade_dist = distribution(ids, provinces, "trade", loc, 6)
    count = int(re.search(r"\d+", data["Territory"]).group())

    if ruler:
        full_name = ruler["first"] + (f" {ruler['family']}" if ruler["family"] else "")
        birth = ruler["birth"].split(".")[0] if ruler["birth"] else "an unrecorded year"
        stats = ", ".join(f"**{pretty(k)} {v}**" for k, v in ruler["stats"].items()) or "no fixed attributes"
        traits = list_words(ruler["traits"])
        ruler_text = (
            f"**{full_name}** is the fixed, authored ruler at campaign start, born in **{birth} LC**. "
            f"The setup records {stats}; the authored traits are {traits}. "
            f"This is a canonical opening character, not a randomly generated officeholder."
        )
    else:
        full_name = "No fixed ruler"
        ruler_text = (
            "No `set_as_ruler` character is present for this tag in the authored setup files. "
            "Accordingly, no ruler is named here: the campaign supplies the officeholder through game setup rather than fixed lore."
        )

    if group:
        companions = [name for name in group["culture_names"] if name.casefold() != data["Primary Culture"].casefold()]
        group_text = (
            f"**{data['Primary Culture']}** belongs to the **{group['group_name']} culture group**"
            + (f", alongside {list_words(companions)}" if companions else "") + "."
        )
        if group["ethnicities"]:
            group_text += f" The culture definition uses the {list_words(group['ethnicities'])} ethnicity set for character appearance."
    else:
        group_text = f"The files identify **{data['Primary Culture']}** as the primary culture, but no broader group was resolved by the profile builder."

    culture_lines = ", ".join(f"**{name}** ({pct}%)" for name, _, pct in culture_dist) or "no province cultures recorded"
    faith_lines = ", ".join(f"**{name}** ({pct}%)" for name, _, pct in religion_dist) or "no province faiths recorded"
    rights = []
    rights_block = next(iter(balanced_blocks(block, r"^\s*poptype_rights\s*=\s*\{")), None)
    if rights_block:
        for _, entry in balanced_blocks(rights_block[1], r"^\s*\{"):
            c = re.search(r"culture\s*=\s*([A-Za-z0-9_]+)", entry)
            rank = re.search(r"type\s*=\s*([A-Za-z0-9_]+)", entry)
            if c and rank:
                rights.append(f"{loc.get(c.group(1).casefold(), pretty(c.group(1)))} ({pretty(rank.group(1))})")
    rights_text = f" The setup additionally grants explicit status to {list_words(rights)}." if rights else ""

    faith_name = data["Faith"]
    description = loc.get(f"desc_{religion_key}".casefold(), "")
    if len(description) > 560:
        description = description[:description.rfind(" ", 0, 560)].rstrip(" ,;:") + "…"
    target = religion_target(faith_name, religion_key)
    faith_link = link(faith_name, target) if target else f"**{faith_name}**"
    doctrine = f" Game localization describes it this way: “{description}”" if description else " No dedicated religion description was found, so the profile does not invent a doctrine."

    terrain_text = list_words(f"{name.lower()} ({pct}%)" for name, _, pct in terrain_dist)
    trade_text = list_words(f"{name.lower()} ({pct}%)" for name, _, pct in trade_dist)
    cities = sum(1 for pid in ids if provinces.get(pid, {}).get("rank") in {"city", "city_metropolis"})
    city_label = "city or metropolis" if cities == 1 else "cities or metropolises"

    return f"""{PROFILE_START}
## Campaign Profile

**{title}** begins in **{data['Capital']}** as a **{data['Government']}** state led by a **{data['Primary Culture']}** political core and professing {faith_link}. Its opening position is best understood through the people, ruler, land, and institutions recorded in the game files.

### Starting Ruler

{ruler_text}

### Peoples and Cultural World

{group_text} Across the realm's starting provinces, population-weighted provincial culture is recorded as {culture_lines}.{rights_text} Provincial culture is a broad administrative label rather than a census of every household, but it provides firmer evidence than assuming the entire country matches its court.

### Religion in the Realm

The state faith is {faith_link}. Starting provinces are recorded as {faith_lines}.{doctrine}

### Land, Settlements, and Livelihood

{scale_sentence(count, data['Capital'])} The starting provinces contain **{cities} {city_label}**. Their population-weighted terrain is {terrain_text}; their leading trade goods are {trade_text}. These records give the country's culture a material setting without inventing unsupported customs.

### Government and Army

{government_sentence(data['Government'])}

{military_sentence(data['Levy Composition'])}

The army profile should be read together with the terrain and economy above: it shows what the state can raise in 1000 LC, while the province records show the communities and resources supporting that force.

*See also: {link('Countries', 'Countries')}, {link('Cultures', 'Cultures')}, {link('Races', 'Races')}, {link('Religions', 'Religions')}, and {link('Timeline', 'Timeline')}.*
{PROFILE_END}"""


def update_panel(text: str, ruler):
    if not ruler or "<dt>Ruler</dt>" in text:
        return text
    full_name = ruler["first"] + (f" {ruler['family']}" if ruler["family"] else "")
    insertion = f"    <dt>Ruler</dt><dd>{full_name}</dd>\n"
    return text.replace("    <dt>Government</dt>", insertion + "    <dt>Government</dt>", 1)


def main():
    if not MOD.exists():
        raise SystemExit(f"Omniluxia mod not found: {MOD}")
    loc = localization()
    countries = country_blocks()
    groups = culture_groups(loc)
    provinces = province_data()
    rulers = ruler_data(loc)
    changed = []
    skipped = []
    for path in sorted(ROOT.glob("*.md")):
        text = read(path)
        data = panel_data(text)
        if not data or "Game Tag" not in data:
            continue
        if "<!-- country-profile:start -->" in text:  # hand-authored Virfigoriaa standard
            skipped.append(path.name)
            continue
        tag = data["Game Tag"]
        block = countries.get(tag)
        if not block:
            continue
        title_match = re.search(r"(?m)^#\s+(.+)$", text)
        if not title_match:
            continue
        culture_match = re.search(r"primary_culture\s*=\s*([A-Za-z0-9_]+)", block)
        group = groups.get(culture_match.group(1)) if culture_match else None
        new_profile = profile(title_match.group(1).strip(), data, block, rulers.get(tag), group, provinces, loc)
        text = update_panel(text, rulers.get(tag))
        # Remove the superseded editorial summary even when a campaign profile
        # already exists.  Older versions only replaced one block and left the
        # other in place, duplicating government and levy prose on every run.
        text = re.sub(
            re.escape(START) + r".*?" + re.escape(END) + r"\s*",
            "",
            text,
            flags=re.S,
        )
        if PROFILE_START in text and PROFILE_END in text:
            text = re.sub(re.escape(PROFILE_START) + r".*?" + re.escape(PROFILE_END), new_profile, text, flags=re.S)
        elif START in text and END in text:
            text = re.sub(re.escape(START) + r".*?" + re.escape(END), new_profile, text, flags=re.S)
        else:
            text = text.rstrip() + "\n\n" + new_profile + "\n"
        path.write_text(text, encoding="utf-8", newline="\n")
        changed.append(path.name)
    print(f"enriched {len(changed)} country profiles; preserved {len(skipped)} bespoke profiles")
    print("\n".join(changed))


if __name__ == "__main__":
    main()
