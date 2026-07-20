#!/usr/bin/env python3
"""Small, deterministic cleanup for generated wiki prose before publication."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def update(path: Path, replacements: list[tuple[str, str]]) -> bool:
    text = path.read_text(encoding="utf-8-sig")
    original = text
    for old, new in replacements:
        text = text.replace(old, new)
    if text == original:
        return False
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


def main() -> None:
    changed = []

    # The culture parser's name buckets are not cultural peers. Remove only
    # those known generated fragments, leaving the underlying game names alone.
    for path in ROOT.glob("*.md"):
        text = path.read_text(encoding="utf-8-sig")
        original = text
        text = re.sub(
            r",\s*Male Names,\s*Female Names(?:,\s*and)?\s*(?:Family and Relationships|Dotgardi)?",
            "",
            text,
        )
        if path.name == "Items.md":
            text = text.replace("archers formations", "archer formations")
            text = text.replace("horse archers formations", "horse archer formations")
            text = text.replace("archers attacks", "archer attacks")
            text = text.replace("horse archers attacks", "horse archer attacks")
        text = re.sub(r"as a (\*\*[AEIOUaeiou])", r"as an \1", text)
        text = re.sub(r"as an (\*\*[B-DF-HJ-NP-TV-Zb-df-hj-np-tv-z])", r"as a \1", text)
        text = text.replace(
            "**The Kingdoms of Rohenoa and Rohevia** begins",
            "**The Kingdoms of Rohenoa and Rohevia** begin",
        )
        if path.name == "Artifacts-and-Holy-Site-Items.md":
            text = text.replace(
                "No long description found in localization.",
                "No long description is currently localized; the listed mechanics are the available game-data record.",
            )
            text = text.replace("<h2>czarnopani tear</h2>", "<h2>Czarnopani Tear</h2>")
            text = text.replace("<h2>witomir greeting</h2>", "<h2>Witomir Greeting</h2>")
            text = re.sub(r"\s+,", ",", text)
        if path.name == "Bloodlines.md":
            text = text.replace(
                "No description found in localization.",
                "No narrative description is currently localized; the mechanical effects are recorded below.",
            )
            text = text.replace("Agressive", "Aggressive")
        if path.name == "Great-Wonders.md":
            text = text.replace("Agressive", "Aggressive").replace("Happyness", "Happiness")
        if path.name == "S-asamenn.md":
            text = text.replace("monothestic", "monotheistic")
        if path.name == "Srrohebrikk.md":
            text = text.replace("assualt", "assault")
        if text != original:
            path.write_text(text, encoding="utf-8", newline="\n")
            changed.append(path.name)

    print(f"cleaned {len(changed)} source pages")
    for name in changed:
        print(name)


if __name__ == "__main__":
    main()
