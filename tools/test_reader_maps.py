"""Validate authored SVG destinations and their integration into the built wiki."""
from pathlib import Path
import json
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {"svg": "http://www.w3.org/2000/svg"}
PAGES = ["World-in-1000-LC", "World-Atlas", "Historical-Maps", "Everyday-Life",
         "Pilgrimage-and-Festivals", "Voices-of-the-Chronicles", "Reading-the-Chronicles"]


class ReaderMaps(unittest.TestCase):
    def test_svg_accessibility_and_destinations(self):
        maps = sorted((ROOT / "site/assets/maps/reader").glob("*.svg"))
        self.assertEqual(len(maps), 5)
        for path in maps:
            with self.subTest(map=path.name):
                svg = ET.fromstring(path.read_text(encoding="utf-8"))
                ids = {node.get("id") for node in svg.iter() if node.get("id")}
                self.assertTrue(svg.get("viewBox"))
                self.assertEqual(svg.get("role"), "group")
                for ident in svg.get("aria-labelledby", "").split():
                    self.assertIn(ident, ids)
                self.assertGreater(len(svg.findall(".//svg:a", NS)), 0)
                for link in svg.findall(".//svg:a", NS):
                    self.assertTrue(link.get("aria-label"))
                    self.assertTrue((ROOT / (link.get("href") + ".md")).exists())

    def test_maps_embedded_with_local_links(self):
        for slug, count in [("world-atlas", 1), ("historical-maps", 4)]:
            text = (ROOT / f"site/preview/{slug}.html").read_text(encoding="utf-8")
            self.assertEqual(text.count('class="reader-map"><svg'), count)
            self.assertNotIn("data-reader-map=", text)
            self.assertNotIn("raw.githubusercontent.com/wiki/", text)
            for href in re.findall(r'<a href="([^"]+)" class="map-link(?: [^"]*)?"', text):
                self.assertTrue((ROOT / "site/preview" / href).exists(), href)
            self.assertNotRegex(text, r'<a href="(?:Luxterra|Morrigon|Arteon)">')

    def test_github_wiki_image_fallback(self):
        for name in ["World-Atlas", "Historical-Maps"]:
            text = (ROOT / f"{name}.md").read_text(encoding="utf-8")
            self.assertIn("https://raw.githubusercontent.com/wiki/dementive/", text)

    def test_no_script_required_for_history_selection(self):
        text = (ROOT / "Historical-Maps.md").read_text(encoding="utf-8")
        self.assertEqual(text.count("<details"), 4)
        self.assertEqual(text.count("<summary>"), 4)
        self.assertEqual(text.count("<details open>"), 1)

    def test_guides_discoverable_and_indexed(self):
        home = (ROOT / "Home.md").read_text(encoding="utf-8")
        built_home = (ROOT / "site/preview/index.html").read_text(encoding="utf-8")
        archive = (ROOT / "site/preview/all.html").read_text(encoding="utf-8")
        for name in PAGES:
            slug = name.lower() + ".html"
            self.assertIn(f"]({name})", home)
            self.assertIn(f'href="{slug}"', built_home)
            self.assertIn(slug, archive)

    def test_reading_labels_and_provenance(self):
        for name in PAGES[:-1]:
            source = (ROOT / f"{name}.md").read_text(encoding="utf-8")
            self.assertIn('class="lore-note"', source)
            self.assertIn('href="Reading-the-Chronicles"', source)
        voices = (ROOT / "Voices-of-the-Chronicles.md").read_text(encoding="utf-8")
        self.assertIn("unnamed composite narrators", voices)
        self.assertEqual(voices.count("**Chronological anchor:**"), 3)

    def test_map_css_is_not_indexed_as_lore(self):
        archive = (ROOT / "site/preview/all.html").read_text(encoding="utf-8")
        data = re.search(r'<script type="application/json" id="full-search-data">(.*?)</script>',
                         archive, re.S)
        self.assertIsNotNone(data)
        rows = json.loads(data.group(1).replace(r"\/", "/"))
        atlas = next(row for row in rows if row["url"] == "world-atlas.html")
        self.assertIn("Marenica", atlas["text"])
        self.assertNotIn("stroke-width", atlas["text"])
        self.assertNotIn(".map-bg", atlas["text"])

    def test_world_atlas_uses_source_geography(self):
        directory = ROOT / "site/assets/maps/reader"
        data = json.loads((directory / "world-atlas-data.json").read_text(encoding="utf-8"))
        self.assertEqual(data["originalSize"], [8192, 4096])
        self.assertEqual(data["renderedSize"], [2400, 1200])
        regions = {r["key"]: r for r in data["regions"]}
        self.assertEqual(len(regions), 16)
        # These source-derived relations catch the original misplaced-box map.
        self.assertLess(regions["horteon"]["label"][1], regions["arteon"]["label"][1])
        self.assertLess(regions["arteon"]["label"][1], regions["morrigon"]["label"][1])
        self.assertLess(regions["morrigon"]["label"][0], regions["luxterra"]["label"][0])
        self.assertLess(regions["luxterra"]["label"][0], regions["new-world"]["label"][0])
        self.assertLess(regions["eptelon"]["bounds"][2], 150)
        self.assertIn("map_data/heightmap.png", data["sourceFiles"])
        self.assertIn("map_data/rivers.png", data["sourceFiles"])
        for digest in data["sourceFiles"].values():
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
        svg = ET.fromstring((directory / "world-atlas.svg").read_text(encoding="utf-8"))
        self.assertEqual(svg.get("data-geographic-map"), "true")
        paths = svg.findall('.//svg:path[@class="atlas-shape"]', NS)
        self.assertEqual(len(paths), 16)
        self.assertGreater(sum(len(p.get("d")) for p in paths), 20000)
        images = [node.get("href") for node in svg.findall("svg:image", NS)]
        self.assertIn("assets/maps/reader/world-relief.webp", images)
        self.assertIn("assets/maps/reader/world-realms.png", images)


if __name__ == "__main__":
    unittest.main()
