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
        # Keep native GitHub-wiki links portable. Three historical filenames
        # used U+2010 even though nearly every link used an ASCII hyphen.
        text = text.replace("Blood‐Stained", "Blood-Stained")
        text = text.replace("Jarenam‐Invasion", "Jarenam-Invasion")
        text = text.replace("Ular‐Pria", "Ular-Pria")

        # Older generated country summaries are superseded by the richer
        # campaign profile (or by a bespoke country profile).
        if (
            "<!-- editorial-country:start -->" in text
            and (
                "<!-- campaign-profile:start -->" in text
                or "<!-- country-profile:start -->" in text
            )
        ):
            text = re.sub(
                r"\n?<!-- editorial-country:start -->.*?<!-- editorial-country:end -->\s*",
                "\n",
                text,
                flags=re.S,
            )

        # A page whose only section headings are H3s has skipped H2 entirely.
        # Promote those sections without disturbing legitimate H3 subsections.
        if re.search(r"(?m)^###\s+", text) and not re.search(r"(?m)^##\s+", text):
            text = re.sub(r"(?m)^###(\s+)", r"##\1", text)
        else:
            first_h2 = re.search(r"(?m)^##\s+", text)
            if first_h2:
                prefix = re.sub(r"(?m)^###(\s+)", r"##\1", text[: first_h2.start()])
                text = prefix + text[first_h2.start() :]
        if re.search(r"(?m)^####\s+", text) and not re.search(r"(?m)^###\s+", text):
            text = re.sub(r"(?m)^####(\s+)", r"###\1", text)

        # Dedicated geography pages now exist; retire older hub-anchor links.
        text = text.replace("[Arteon](Regions#arteon)", "[Arteon](Arteon)")
        text = text.replace("[Eptelon](Regions#eptelon)", "[Eptelon](Eptelon)")
        text = text.replace("[Horteon](Regions#horteon-and-polaria)", "[Horteon](Horteon)")
        text = text.replace("[Polaria](Regions#horteon-and-polaria)", "[Polaria](Polaria)")
        text = text.replace("[Austropetolia](Austropetolian)", "[Austropetolia](Austropetolia)")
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
        if path.name == "Important-Characters.md":
            text = text.replace("Bad-Furgorin", "Bad-Furqorin")
        if path.name == "Jaoz.md":
            text = text.replace("His moved tomb became", "The relocation of his tomb created")
        if path.name == "Timeline.md":
            text = text.replace("is born to as a slave to", "is born as a slave to")
        # Generated block removal must leave the conventional single newline
        # at EOF rather than accumulating blank terminal lines on each pass.
        text = re.sub(r"\n{2,}\Z", "\n", text)
        if text != original:
            path.write_text(text, encoding="utf-8", newline="\n")
            changed.append(path.name)

    print(f"cleaned {len(changed)} source pages")
    for name in changed:
        print(name.encode("ascii", "backslashreplace").decode("ascii"))


if __name__ == "__main__":
    main()
