#!/usr/bin/env python3
"""Turn generated country stubs into useful, canon-bound wiki articles.

The generated nation panels are the source of truth.  This script deliberately
does not invent rulers, customs, geography, or diplomatic relationships; it
turns the data already displayed on each page into readable context and adds
links to the wiki's established cultural and religious coverage.
"""

from __future__ import annotations

import html
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
START = "<!-- editorial-country:start -->"
END = "<!-- editorial-country:end -->"
PROFILE_START = "<!-- campaign-profile:start -->"
PROFILE_END = "<!-- campaign-profile:end -->"


def link(label: str, target: str) -> str:
    return f"[{label}]({target})"


def identity_links(culture: str) -> tuple[str, str]:
    value = culture.casefold()
    rules = (
        (("dwarf",), "Dwarven", "Races"),
        (("gnom", "jemskoo", "polar"), "Gnomish", "Gnome"),
        (("high elf", "angel elf"), "High Elven", "High-Elf"),
        (("forest elf", "aneic", "waldonian"), "Forest Elven", "Forest-Elf"),
        (("sea elf",), "Sea Elven", "Sea-Elf"),
        (("drow",), "Drow", "Drow"),
        (("half elf", "aralan"), "Half-Elven", "Half-Elf"),
        (("orc", "gozen", "humano", "rendun", "remun"), "Orcish", "Orc"),
        (("hobgoblin", "droishu", "shoishoni"), "Hobgoblin", "Hobgoblin"),
        (("goblin", "ta'ata", "klumik", "kanai"), "Goblin", "Goblin"),
        (("dragkhan", "kharesm"), "Dragkhan", "Dragkhan"),
        (("snake", "ular"), "Snakefolk", "Ular-Pria"),
        (("zerywan",), "Zerywanic", "Zerywanic"),
        (("geall", "eagel", "weagel", "vetal", "ytal", "zani"), "Geallian", "Geallian"),
        (("baetep", "beatep", "tosep", "phanic"), "Baetepian and Phanician", "Baetepian"),
        (("illorian", "intermaren", "lidyan"), "Illorian and Intermarenican", "Illorians"),
        (("werhen", "northlander", "norrfall", "flusen"), "Werhenlander and Northlander", "Werhenlanders"),
        (("zaraken", "zinduid", "zainud", "selaskuz", "hazalar"), "Zainudian and Zaraken", "Zainudian-World"),
        (("stellar",), "Stellaric", "Stellarics"),
    )
    for needles, label, target in rules:
        if any(needle in value for needle in needles):
            return label, target
    return "the wider cultural record", "Cultures"


def faith_link(faith: str) -> tuple[str, str]:
    value = faith.casefold()
    rules = (
        (("helluvian",), "Helluvian tradition", "Helluvianism"),
        (("zanis", "first emperor"), "Zanic tradition", "Zanisite"),
        (("zain",), "Zainudian tradition", "Zainudianism"),
        (("blood",), "Blood-Stained faith", "Blood-Stained"),
        (("sun",), "Sun Religion", "Sun-Religion"),
        (("seek",), "Seekism", "Seekism"),
        (("shaman",), "Shamanist tradition", "Shamanist"),
        (("aentora",), "Aentoran tradition", "Aentora"),
        (("stellar", "visitor"), "Stellaric tradition", "Stellaric"),
        (("old pantheon",), "Old Pantheon", "Old-Pantheon"),
        (("serpent", "ular"), "Ular-Pria tradition", "Ular-Pria"),
        (("dwarf", "stone father", "old father"), "Dwarven religious tradition", "Religions"),
        (("dragkhan",), "Dragkhan religious tradition", "Dragkhan"),
        (("beatep", "baetep"), "Baetepian religious tradition", "Baetepian"),
    )
    for needles, label, target in rules:
        if any(needle in value for needle in needles):
            return label, target
    return "the religious landscape of Omniluxia", "Religions"


def government_sentence(government: str) -> str:
    value = government.casefold()
    if "republic" in value or "league" in value:
        return (
            f"Its **{government}** places the realm among Omniluxia's non-dynastic polities: "
            "public authority is expressed through an office or collective constitution rather than a royal title."
        )
    if "trib" in value or "clan" in value or "confeder" in value or "horde" in value:
        return (
            f"Its **{government}** presents the country as a union of communities or war-bands. "
            "That political form matters as much as its borders: cohesion must be maintained across constituent groups."
        )
    if "order" in value:
        return (
            f"Its **{government}** binds political authority to an organized order, giving the state an institutional "
            "identity distinct from an ordinary hereditary crown."
        )
    if any(word in value for word in ("empire", "imperial")):
        return (
            f"Its **{government}** announces an imperial political ideal: the state claims authority broad enough to "
            "embrace more than a single local community, whether or not its opening territory fulfills that ambition."
        )
    return (
        f"Its **{government}** locates formal power in a crown and dynasty. The title is therefore more than flavor: "
        "succession and the standing of the ruling house are central to the realm's continuity."
    )


def scale_sentence(count: int, capital: str) -> str:
    if count >= 60:
        scale = "a great territorial power"
        pressure = "administer distant communities as well as defend a long frontier"
    elif count >= 30:
        scale = "a major regional state"
        pressure = "coordinate several local centers while protecting a substantial frontier"
    elif count >= 15:
        scale = "a substantial middle power"
        pressure = "turn a meaningful territorial base into durable regional influence"
    elif count >= 7:
        scale = "a compact regional realm"
        pressure = "use a limited but coherent base carefully"
    else:
        scale = "a small and exposed polity"
        pressure = "survive through concentration, timing, and selective expansion"
    return (
        f"At the 1000 LC start it controls **{count} provinces**, making it {scale}. From **{capital}**, its government "
        f"must {pressure}. Province count measures the opening political footprint, not the number or worth of its people."
    )


def military_sentence(levy: str) -> str:
    units = []
    for unit, pct in re.findall(r"([A-Za-z ]+?)\s+(\d+)%", levy):
        units.append((unit.strip(), int(pct)))
    if not units:
        return f"The starting levy is not localized in the current data snapshot. The mechanical profile should be checked against the in-game tooltip before treating it as a settled description."
    units.sort(key=lambda item: item[1], reverse=True)
    lead, lead_pct = units[0]
    support = ", ".join(f"{name.lower()} ({pct}%)" for name, pct in units[1:])
    text = f"The levy is built chiefly around **{lead.lower()} ({lead_pct}%)**"
    if support:
        text += f", supported by {support}"
    text += ". This is a statement about the forces available at the campaign opening, not a claim that every inhabitant shares a single martial way of life."
    return text


def parse_panel(text: str) -> dict[str, str] | None:
    match = re.search(r"<!-- country-data:start -->(.*?)<!-- country-data:end -->", text, re.S)
    if not match:
        return None
    data = {}
    for key, value in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", match.group(1), re.S):
        data[html.unescape(re.sub(r"<[^>]+>", "", key)).strip()] = html.unescape(re.sub(r"<[^>]+>", "", value)).strip()
    required = {"Capital", "Government", "Primary Culture", "Faith", "Territory", "Levy Composition"}
    return data if required <= data.keys() else None


def editorial_block(title: str, data: dict[str, str]) -> str:
    count_match = re.search(r"\d+", data["Territory"])
    count = int(count_match.group()) if count_match else 0
    culture_label, culture_target = identity_links(data["Primary Culture"])
    faith_label, faith_target = faith_link(data["Faith"])
    block = f"""{START}
## Realm at a Glance

**{title}** enters the 1000 LC world from **{data['Capital']}**, with a **{data['Primary Culture']}** political core and **{data['Faith']}** as its recorded faith. Those labels connect the state to {link(culture_label, culture_target)} history and to {link(faith_label, faith_target)}; they describe the court and starting state, not a claim that every subject has the same ancestry, language, or belief.

### Rule and Scale

{government_sentence(data['Government'])}

{scale_sentence(count, data['Capital'])}

### People and Belief

Primary culture and state faith show which traditions possess official standing at the campaign opening. They also provide the safest canon-grounded starting point for understanding daily identity: **{data['Primary Culture']}** institutions shape the realm's public face, while **{data['Faith']}** supplies its formal religious vocabulary. Border communities, minorities, and local practice may be more varied than those state labels can show; see {link('Cultures', 'Cultures')} and {link('Races', 'Races')} for the distinction between culture and ancestry.

### Ways of War

{military_sentence(data['Levy Composition'])}

Together, the capital, territorial footprint, political form, and levy make {title} more than a colored patch on the atlas: they define the problems its rulers face and the resources with which its people meet them.

*See also: {link('Countries', 'Countries')}, {link('Timeline', 'Timeline')}, {link(culture_label, culture_target)}, and {link(faith_label, faith_target)}.*
{END}"""
    # Correct article agreement for generated government and culture labels.
    block = re.sub(r"\ba (\*\*[AEIOUaeiou])", r"an \1", block)
    block = re.sub(r"\ban (\*\*[B-DF-HJ-NP-TV-Zb-df-hj-np-tv-z])", r"a \1", block)
    if title.casefold() == "the kingdoms of rohenoa and rohevia":
        block = block.replace("The Kingdoms of Rohenoa and Rohevia** begins", "The Kingdoms of Rohenoa and Rohevia** begin")
    return block


def refine(path: Path) -> bool:
    text = path.read_text(encoding="utf-8-sig")
    # The evidence-rich campaign profile supersedes this older, shorter
    # editorial block.  Never append both profiles to the same article.
    if PROFILE_START in text and PROFILE_END in text:
        return False
    data = parse_panel(text)
    if not data:
        return False
    title_match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    if not title_match:
        return False
    block = editorial_block(title_match.group(1), data)
    if START in text and END in text:
        updated = re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S)
    elif "is an important starting country in Omniluxia" in text:
        prefix = text.split("## Overview", 1)[0].rstrip()
        updated = prefix + "\n\n" + block + "\n"
    else:
        updated = text.rstrip() + "\n\n" + block + "\n"
    if updated == text:
        return False
    path.write_text(updated, encoding="utf-8", newline="\n")
    return True


def main() -> None:
    changed = [path.name for path in sorted(ROOT.glob("*.md")) if refine(path)]
    print(f"refined {len(changed)} country articles")
    for name in changed:
        print(name)


if __name__ == "__main__":
    main()
