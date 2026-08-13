#!/usr/bin/env python3
"""Refresh the alphabetical register of fixed named characters."""
from __future__ import annotations

import html
import os
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MOD = Path(
    os.environ.get(
        "OMNILUXIA_MOD",
        Path.home()
        / "Documents"
        / "Paradox Interactive"
        / "Imperator"
        / "mod"
        / "Omniluxia",
    )
)
PAGE = ROOT / "Character-Roster.md"
INDEX_PAGE = ROOT / "Important-Characters.md"
START = "<!-- BEGIN GENERATED INTERESTING CHARACTERS -->"
END = "<!-- END GENERATED INTERESTING CHARACTERS -->"
ROSTER_RANGES = [
    ("A", "D", "Character-Roster-A-D"),
    ("E", "K", "Character-Roster-E-K"),
    ("L", "R", "Character-Roster-L-R"),
    ("S", "Z", "Character-Roster-S-Z"),
]

# These page names happen to match recorded character names but are country
# articles, not dedicated biographies. Do not count them as article coverage.
NON_CHARACTER_TARGETS = {"cymeva-atheus", "girm"}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def character_blocks(path: Path):
    text = read(path)
    country_match = re.search(r'^\s*"?([^"\s=]+)"?\s*=\s*\{', text, re.M)
    country = country_match.group(1) if country_match else path.stem.removeprefix("00_")
    for match in re.finditer(r"(?m)^\s*(\d+)\s*=\s*\{", text):
        depth = 1
        pos = match.end()
        in_quote = False
        while pos < len(text) and depth:
            char = text[pos]
            if char == '"' and (pos == 0 or text[pos - 1] != "\\"):
                in_quote = not in_quote
            elif not in_quote:
                if char == "{":
                    depth += 1
                elif char == "}":
                    depth -= 1
            pos += 1
        yield int(match.group(1)), country, text[match.end() : pos - 1]


def field(body: str, key: str) -> str:
    match = re.search(rf'(?m)^\s*{re.escape(key)}\s*=\s*"([^"]*)"', body)
    return match.group(1).strip() if match else ""


def family_name(body: str) -> str:
    explicit = field(body, "family_name")
    if explicit:
        return explicit
    match = re.search(r"(?m)^\s*family\s*=\s*[^\s#]*\.fam:([^\s#]+)", body)
    return match.group(1).strip('"') if match else ""


def localization() -> dict[str, str]:
    result: dict[str, str] = {}
    for path in (MOD / "localization" / "english").rglob("*.yml"):
        for match in re.finditer(r'^\s*([^\s:#]+):\d*\s+"((?:[^"\\]|\\.)*)"', read(path), re.M):
            result[match.group(1)] = match.group(2)
    return result


def display_value(value: str, loc: dict[str, str]) -> str:
    rendered = loc.get(value, value)
    if rendered == value and value.startswith("NICKNAME_"):
        rendered = "The " + value.removeprefix("NICKNAME_THE_").replace("_", " ").title()
    rendered = rendered.replace("\\\"", '"')
    rendered = re.sub(r"#[A-Za-z0-9_]+", "", rendered).replace("#!", "")
    rendered = re.sub(r"\[[^\]]+\]", "", rendered)
    return re.sub(r"\s+", " ", rendered).strip().strip('"')


def wiki_target(name: str) -> str:
    normalized = re.sub(r"[^\w\- ]", "", name, flags=re.UNICODE).strip().replace(" ", "-")
    candidates = {path.stem.casefold(): path.stem for path in ROOT.glob("*.md")}
    target = candidates.get(normalized.casefold(), "")
    return "" if target.casefold() in NON_CHARACTER_TARGETS else target


def roster_initial(name: str) -> str:
    match = re.search(r"[^\W\d_]", name, re.UNICODE)
    return match.group(0).upper() if match else "Z"


def source_slug(value: str) -> str:
    folded = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", folded.casefold()).strip("-") or "unknown"


def roster_records():
    loc = localization()
    records = []
    for path in sorted((MOD / "setup" / "characters").glob("*.txt")):
        if path.name.startswith("000_"):
            continue
        for character_id, country, body in character_blocks(path):
            first = display_value(field(body, "first_name"), loc) or "Unnamed"
            family = display_value(family_name(body), loc)
            nickname = display_value(field(body, "nickname"), loc)
            base_name = " ".join(part for part in (first, family) if part)
            if base_name == "Girm Zalthu":
                # Girm is the realm founded by the Hobgoblin unifier Balkar.
                base_name = "Balkar Zalthu"
            name = base_name
            if nickname:
                name = f"{name} {nickname}"
            target = wiki_target(first) or wiki_target(base_name) or wiki_target(name)
            country_name = display_value(country, loc)
            records.append((character_id, name, target, country_name, path.name))

    records.sort(key=lambda row: row[0])
    ids = [row[0] for row in records]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Duplicate character IDs found")
    if ids != list(range(min(ids), max(ids) + 1)):
        missing = sorted(set(range(min(ids), max(ids) + 1)) - set(ids))
        raise RuntimeError(f"Character ID gaps found: {missing}")
    return records


def records_in_range(records, first: str, last: str):
    return sorted(
        (row for row in records if first <= roster_initial(row[1]) <= last),
        key=lambda row: (row[1].casefold(), row[0]),
    )


def build_roster(records=None) -> str:
    records = records or roster_records()
    ids = [row[0] for row in records]
    linked = sum(bool(row[2]) for row in records)

    lines = [
        "# Character Roster",
        "",
        "<!-- primary-category: characters -->",
        "",
        "This register gathers every named figure preserved in the fixed roster. It is divided alphabetically for browsing, while the original identifying numbers remain visible to distinguish people with similar names.",
        "",
        START,
        f"The register contains **{len(records)} named characters**. **{linked} characters** have dedicated historical articles.",
        "",
        "## Browse alphabetically",
        "",
        "| Names | Entries | Dedicated articles |",
        "| --- | ---: | ---: |",
    ]
    for first, last, stem in ROSTER_RANGES:
        subset = records_in_range(records, first, last)
        lines.append(
            f"| [{first}–{last}]({stem}) | {len(subset):,} | "
            f"{sum(bool(row[2]) for row in subset):,} |"
        )
    lines += [
        "",
        "## How to read the roster",
        "",
        "Each catalogue can be searched by name or identifying number and filtered by article coverage. Its source-group label is a filing aid only; it does **not necessarily identify the character's country, allegiance, or historical affiliation**.",
        "",
        END,
        "",
        "*See also: [Important Characters](Important-Characters), [Countries](Countries), and [Timeline](Timeline).*",
        "",
    ]
    return "\n".join(lines)


def build_roster_catalogues(records=None) -> dict[str, str]:
    records = records or roster_records()
    pages = {}
    for first, last, stem in ROSTER_RANGES:
        subset = records_in_range(records, first, last)
        linked = sum(bool(row[2]) for row in subset)
        lines = [
            f"# Character Roster: {first}–{last}",
            "",
            "<!-- primary-category: characters -->",
            "",
            f"This alphabetical catalogue contains **{len(subset):,} named figures** whose displayed names begin from {first} through {last}. **{linked}** have dedicated historical articles. Identifying numbers and source-group labels are retained as filing aids.",
            "",
            '<div class="data-list character-roster-list">',
        ]
        for character_id, name, target, source, _source_file in subset:
            shown_name = (
                f'<a href="{html.escape(target, quote=True)}">{html.escape(name)}</a>'
                if target else html.escape(name)
            )
            coverage = "article" if target else "roster"
            source_value = source_slug(source)
            lines.append(
                f'<article class="data-entry" data-entry-article="{coverage}" '
                f'data-entry-source="{html.escape(source_value, quote=True)}" '
                f'data-entry-source-label="{html.escape(source, quote=True)}"><div>'
                f"<h2>{shown_name}</h2>"
                f'<p class="data-key"><code>Register number {character_id}</code> &middot; '
                f"Source group: {html.escape(source)}</p>"
                "</div></article>"
            )
        other_ranges = [
            f"[{a}–{b}]({other_stem})"
            for a, b, other_stem in ROSTER_RANGES
            if other_stem != stem
        ]
        lines += [
            "</div>",
            "",
            f"*Catalogue path: [Character Roster](Character-Roster) → {first}–{last}.*",
            "",
            "*Other ranges: " + " · ".join(other_ranges) + ".*",
            "",
        ]
        pages[stem] = "\n".join(lines)
    return pages


def main() -> None:
    records = roster_records()
    PAGE.write_text(build_roster(records), encoding="utf-8", newline="\n")
    for stem, content in build_roster_catalogues(records).items():
        (ROOT / f"{stem}.md").write_text(content, encoding="utf-8", newline="\n")

    index = read(INDEX_PAGE)
    index = re.sub(
        rf"\n## In-game interesting characters.*?{re.escape(END)}\n?",
        "",
        index,
        flags=re.S,
    ).rstrip()
    index = re.sub(
        r"\n## Complete Game Roster\n.*?(?=\n## |\Z)",
        "",
        index,
        flags=re.S,
    ).rstrip()
    roster_link = (
        "\n\n## Complete Register\n\n"
        "For the full register of named figures, see the [Character Roster](Character-Roster). "
        "The alphabetical register is kept separate so this page remains a curated guide to people who shaped the world.\n"
    )
    if "## Complete Register" not in index:
        index += roster_link
    INDEX_PAGE.write_text(index, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
