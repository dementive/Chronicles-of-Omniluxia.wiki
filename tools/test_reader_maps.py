"""Validate authored SVG destinations and their integration into the built wiki."""
from pathlib import Path
import json
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {"svg": "http://www.w3.org/2000/svg"}
PAGES = ["World-in-1000-LC", "Historical-Maps", "Everyday-Life",
         "Pilgrimage-and-Festivals", "Voices-of-the-Chronicles", "Reading-the-Chronicles"]


class ReaderMaps(unittest.TestCase):
    def test_svg_accessibility_and_destinations(self):
        maps = sorted((ROOT / "site/assets/maps/reader").glob("*.svg"))
        self.assertEqual(len(maps), 4)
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
        for slug, count in [("historical-maps", 4)]:
            text = (ROOT / f"site/preview/{slug}.html").read_text(encoding="utf-8")
            self.assertEqual(text.count('class="reader-map"><svg'), count)
            self.assertNotIn("data-reader-map=", text)
            self.assertNotIn("raw.githubusercontent.com/wiki/", text)
            for href in re.findall(r'<a href="([^"]+)" class="map-link(?: [^"]*)?"', text):
                self.assertTrue((ROOT / "site/preview" / href).exists(), href)
            self.assertNotRegex(text, r'<a href="(?:Luxterra|Morrigon|Arteon)">')

    def test_github_wiki_image_fallback(self):
        for name in ["Historical-Maps"]:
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
            self.assertRegex(source, r'href="Reading-the-Chronicles"|\]\(Reading-the-Chronicles\)')
        voices = (ROOT / "Voices-of-the-Chronicles.md").read_text(encoding="utf-8")
        self.assertIn("loyalties and judgments of their speakers", voices)
        self.assertEqual(voices.count("**Chronological anchor:**"), 3)

    def test_live_atlas_removed(self):
        self.assertFalse((ROOT / "World-Atlas.md").exists())
        self.assertFalse((ROOT / "site/preview/world-atlas.html").exists())
        source = (ROOT / "site/assets/site.js").read_text(encoding="utf-8")
        self.assertNotIn("wireGeographicAtlas", source)


if __name__ == "__main__":
    unittest.main()
