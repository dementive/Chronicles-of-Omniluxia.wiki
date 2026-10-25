"""Rebuild schematic reader maps from the wiki's established regional chronology.

These diagrams deliberately do not invent surveyed coastlines or political borders.
Run: python tools/generate_reader_maps.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site" / "assets" / "maps" / "reader"


def shell(key, title, desc, content, height=640):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {height}" role="group" aria-labelledby="{key}-title {key}-desc">
<title id="{key}-title">{escape(title)}</title>
<desc id="{key}-desc">{escape(desc)}</desc>
<style>
 .map-bg {{fill:#11191d}} .map-grid {{stroke:#243039;stroke-width:1}}
 .map-land {{fill:#263930;stroke:#87a78c;stroke-width:2}}
 .map-east {{fill:#3c3324;stroke:#d2b57d;stroke-width:2}}
 .map-island {{fill:#27353f;stroke:#8aadb8;stroke-width:2}}
 .map-caption {{font:16px Georgia,serif;fill:#d5cbbb}}
 .map-title {{font:bold 25px Georgia,serif;fill:#f0d49d}}
 .map-label {{font:bold 20px Georgia,serif;fill:#f0dfbb}}
 .map-small {{font:15px Georgia,serif;fill:#d5cbbb}}
 .map-link:hover rect,.map-link:focus rect {{stroke:#fff4d5;stroke-width:4;fill:#435044}}
 .map-route {{fill:none;stroke:#97b6c0;stroke-width:2;stroke-dasharray:7 7}}
 a:focus {{outline:3px solid #fff4d5}}
</style>
<rect class="map-bg" width="1000" height="{height}" rx="16"/>
<path class="map-grid" d="M0 160H1000M0 320H1000M0 480H1000M200 0V{height}M400 0V{height}M600 0V{height}M800 0V{height}"/>
<text x="35" y="45" class="map-title">{escape(title)}</text>
{content}
<text x="35" y="{height-25}" class="map-small">Schematic • no scale • positions and areas do not establish borders or distances</text>
</svg>'''


def tile(name, target, x, y, w, lines, kind="map-island"):
    height = 58 + 24 * len(lines)
    text = ''.join(f'<text x="{x+18}" y="{y+62+i*24}" class="map-small">{escape(line)}</text>'
                   for i, line in enumerate(lines))
    return f'''<a href="{target}" class="map-link" aria-label="Explore {escape(name, quote=True)}">
<title>Explore {escape(name)}</title><rect x="{x}" y="{y}" width="{w}" height="{height}" rx="22" class="{kind}"/>
<text x="{x+18}" y="{y+31}" class="map-label">{escape(name)}</text>{text}</a>'''


SNAPSHOTS = {
    "669": ("669 LC · the eve of the Collapse", [
        ("The Zani world", "Zani-Empire", 60, 125, 880,
         ["Western imperial lands and eastern core remain parts of one continental inheritance.",
          "The Great Northern War reaches Petramonis; the Incident has not yet occurred."], "map-east"),
        ("Petramonis", "Great-Northern-War", 60, 310, 390,
         ["Final northern capital under siege.", "Military victory appears near."], "map-island"),
        ("The wider world", "High-Elven-Civil-War", 490, 310, 450,
         ["High Elven rivalry and overseas colonies.", "Ular-Pria before the devastation."], "map-island")],
        "The connected block indicates the pre-Collapse landmass, not the extent of Zani rule."),
    "690": ("690 LC · the divided inheritance", [
        ("Nazani west", "Nazani-Empire", 60, 125, 390,
         ["Obsrubtu declares the western succession.", "Imperial recovery follows goblin devastation."], "map-land"),
        ("Razani east", "Razani-Empire", 550, 125, 390,
         ["Rozunse purges the Imperial Council.", "Eastern dynastic rule is established."], "map-east"),
        ("An ocean between", "Great-Collapse", 290, 315, 420,
         ["The rupture prevents the old imperial response.", "Climate and coastlines are still recovering."], "map-island")],
        "Competing claims to one empire; neither block implies complete control of its continent."),
    "902": ("902 LC · sacred fleets and successor states", [
        ("Southern Morrigon", "Soventeir-Empire", 60, 125, 390,
         ["Uttarasmake dies after conversion and reform.", "A Helluvian Dragkhan empire endures."], "map-land"),
        ("Razani east", "Razani-Empire", 550, 125, 390,
         ["The imperial army defeats the nomads.", "Central Intermarenica is lost."], "map-east"),
        ("Central Intermarenica", "Omostthanat", 290, 315, 420,
         ["Open Harbors helps secure the liberated ports.", "Port councils retain their civic governments."], "map-island")],
        "Western Intermarenica remains under imperial rule until its independence in 912 LC."),
    "1000": ("1000 LC · a world of rival inheritances", [
        ("Morrigon", "Morrigon", 60, 125, 390,
         ["Nazani reconquest ambitions and court rivalry.", "Soventeir unrest; a united Hobgoblin threat."], "map-land"),
        ("Luxterra", "Luxterra", 550, 125, 390,
         ["Razani succession; Jarenamid fragmentation.", "Baetep, Dune, and the divided Zainudian world."], "map-east"),
        ("Sea and island worlds", "World-Atlas", 290, 315, 420,
         ["Illorian ports, High Elven colonies, Snake Isles.", "Follow the atlas for peoples and beliefs."], "map-island")],
        "This is the campaign threshold. Later invasions are not depicted as completed events."),
}


def historical(year):
    title, tiles, note = SNAPSHOTS[year]
    content = '<text x="35" y="80" class="map-caption">Political relationships at a selected date • click a panel to read its history</text>'
    content += ''.join(tile(*entry) for entry in tiles)
    # Short lines avoid squeezing the explanatory legend into the map panels.
    words, lines, line = note.split(), [], ""
    for word in words:
        if len(line) + len(word) > 95:
            lines.append(line); line = ""
        line += (" " if line else "") + word
    lines.append(line)
    content += ''.join(f'<text x="35" y="{500+i*23}" class="map-caption">{escape(line)}</text>' for i, line in enumerate(lines))
    return shell(f"atlas-{year}", title, note + " Schematic relationship map; no surveyed historical borders.", content, 590)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    # The geographic world atlas is built separately from actual mod sources.
    # Never replace it with the historical relationship diagrams here.
    for year in SNAPSHOTS:
        (OUT / f"history-{year}.svg").write_text(historical(year), encoding="utf-8")
    print("Wrote four historical relationship diagrams; geographic atlas preserved.")


if __name__ == "__main__":
    main()
