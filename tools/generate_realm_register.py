#!/usr/bin/env python3
"""Build the filterable realm register from the country atlas pages."""
from __future__ import annotations

import html
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Realm-Register.md"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def slug(value: str) -> str:
    folded = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", folded.casefold()).strip("-") or "unknown"


def atlas_pages() -> list[tuple[str, str]]:
    pages = []
    for path in ROOT.glob("*.md"):
        source = read(path)
        if "<!-- country-data:start -->" not in source:
            continue
        heading = re.search(r"^#\s+(.+?)\s*$", source, re.M)
        if heading:
            pages.append((heading.group(1), path.stem))
    return pages


def field(source: str, label: str) -> str:
    match = re.search(
        rf"<dt>{re.escape(label)}</dt>\s*<dd>(.*?)</dd>", source, re.S | re.I
    )
    return html.unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip() if match else "Unknown"


def territory_count(source: str) -> int:
    match = re.search(r"<dt>(?:Realm in 1000 LC|Territory)</dt>\s*<dd>(\d[\d,]*)", source, re.I)
    return int(match.group(1).replace(",", "")) if match else 0


def scale(count: int) -> tuple[str, str]:
    if count >= 75:
        return "great", "Great power"
    if count >= 30:
        return "major", "Major power"
    if count >= 10:
        return "regional", "Regional realm"
    return "small", "Small realm"


def main() -> None:
    rows = []
    for title, stem in atlas_pages():
        page = ROOT / f"{stem}.md"
        if not page.exists():
            raise FileNotFoundError(page)
        source = read(page)
        government = field(source, "Government")
        capital = field(source, "Capital")
        culture = field(source, "Primary Culture")
        faith = field(source, "Faith")
        territories = territory_count(source)
        scale_key, scale_label = scale(territories)
        rows.append(
            (title, stem, capital, government, culture, faith, territories, scale_key, scale_label)
        )

    rows.sort(key=lambda row: row[0].casefold())
    lines = [
        "# Realm Register",
        "",
        "<!-- primary-category: countries -->",
        "",
        f"This register gathers **{len(rows)} mapped realms** recorded in 1000 LC. Search by realm, capital, people, faith, or government; the filters distinguish political form and territorial scale without replacing the fuller national histories.",
        "",
        '<div class="data-list realm-register-list">',
    ]
    for title, stem, capital, government, culture, faith, territories, scale_key, scale_label in rows:
        lines.append(
            f'<article class="data-entry" data-entry-government="{html.escape(slug(government), quote=True)}" '
            f'data-entry-government-label="{html.escape(government, quote=True)}" '
            f'data-entry-scale="{scale_key}"><div>'
            f'<h2><a href="{html.escape(stem, quote=True)}">{html.escape(title)}</a></h2>'
            f'<p class="data-key">{html.escape(capital)} &middot; {html.escape(government)}</p>'
            f'<p><strong>{html.escape(culture)}</strong> &middot; {html.escape(faith)}<br>'
            f'{territories:,} recorded territories &middot; {scale_label}</p>'
            '</div></article>'
        )
    lines += [
        "</div>",
        "",
        "*See also: [Countries](Countries), [Continents](Continents), [Regions](Regions), [Cultures](Cultures), and [Religions](Religions).*",
        "",
    ]
    OUTPUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
