#!/usr/bin/env python3
"""Refresh the ID-driven character roster from the mod setup."""
from __future__ import annotations

import os
import re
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
    return candidates.get(normalized.casefold(), "")


def build_roster() -> str:
    loc = localization()
    records = []
    for path in sorted((MOD / "setup" / "characters").glob("*.txt")):
        if path.name.startswith("000_"):
            continue
        for character_id, country, body in character_blocks(path):
            first = display_value(field(body, "first_name"), loc) or "Unnamed"
            family = display_value(family_name(body), loc)
            nickname = display_value(field(body, "nickname"), loc)
            name = " ".join(part for part in (first, family) if part)
            if nickname:
                name = f"{name} {nickname}"
            target = wiki_target(first) or wiki_target(name)
            shown_name = f"[{name}]({target})" if target else name
            country_name = display_value(country, loc)
            records.append((character_id, shown_name, country_name, path.name))

    records.sort(key=lambda row: row[0])
    ids = [row[0] for row in records]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Duplicate character IDs found")
    if ids != list(range(min(ids), max(ids) + 1)):
        missing = sorted(set(range(min(ids), max(ids) + 1)) - set(ids))
        raise RuntimeError(f"Character ID gaps found: {missing}")

    lines = [
        "# Character Roster",
        "",
        "<!-- primary-category: characters -->",
        "",
        "This generated reference lists every fixed character ID in the current game setup. The source setup block is retained for traceability; it is **not necessarily the character's current country, allegiance, or historical affiliation**.",
        "",
        START,
        f"The current game setup defines **{len(records)} named characters**, using every ID from **{ids[0]} through {ids[-1]}**. The next available ID declared by the mod is **{ids[-1] + 1}**. Linked names have fuller wiki articles.",
        "",
        "| ID | Character | Source setup block |",
        "|---:|---|---|",
    ]
    for character_id, name, country, _source in records:
        lines.append(f"| {character_id} | {name} | {country} |")
    lines.extend((END, "", "*See also: [Important Characters](Important-Characters), [Countries](Countries), and [Timeline](Timeline).*", ""))
    return "\n".join(lines)


def main() -> None:
    PAGE.write_text(build_roster(), encoding="utf-8", newline="\n")

    index = read(INDEX_PAGE)
    index = re.sub(
        rf"\n## In-game interesting characters.*?{re.escape(END)}\n?",
        "",
        index,
        flags=re.S,
    ).rstrip()
    roster_link = (
        "\n\n## Complete Game Roster\n\n"
        "For every fixed character ID and its source setup block, see the "
        "[Character Roster](Character-Roster). The roster is kept separate so this page remains a curated guide to figures who matter to the setting.\n"
    )
    if "## Complete Game Roster" not in index:
        index += roster_link
    INDEX_PAGE.write_text(index, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
