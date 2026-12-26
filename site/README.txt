CHRONICLES OF OMNILUXIA - WIKI SITE
===================================

A designed static site generated from this wiki's markdown.

This file is deliberately a .txt and not a .md. GitHub turns markdown files in a
wiki repository into wiki pages, and a stray "README" page in the sidebar next
to the 245 public article pages would be noise. Nothing in this folder uses a markup
extension, so none of it appears in the wiki itself.


WHAT'S HERE
-----------

  build.py                       The generator: markdown in, designed HTML out.
  art.json                       The list of paintings allowed on the wiki, which
                                 article each belongs to, and how it is known to
                                 be ours.
  build_art.py                   Turns the art on that list into web images.
  rumors.txt                     The front page's rumors, one a line.
  hidden/                        Pages no index mentions, and trail.json, which
                                 says where the marks leading to them appear.
  assets/style.css               The entire visual design. No framework.
  assets/site.js                 Search, rival tellings, the daily front page.
  assets/map.js                  The World Map and Journeys.
  assets/quiz.js, spellbook.js   Find Your Realm and the Spellbook planner.
  assets/data/                   Generated data for the map and the planner.
  preview/                       Build output. Open preview/index.html.
  publish-workflow.yml.reference The workflow that publishes the site, ready to
                                 paste (see PUBLISHING below).


VIEWING IT
----------

Open this file in a browser:

  site/preview/index.html

Just double-click it. The site is static and all links are
relative, so file:// renders it exactly as a web server would. The only
difference is that the three fonts load from Google Fonts, so offline you get
fallback serifs and it looks plainer than it should.

For a closer-to-real preview:

  python -m http.server -d site/preview 8000

then visit http://localhost:8000


REBUILDING AFTER EDITING THE WIKI
---------------------------------

Requires Python 3.9+ and the markdown package (pip install markdown).

  git pull                 # get the latest wiki text
  python3 site/build.py    # regenerate

build.py defaults to reading the markdown in its own parent directory, which is
this repo, so it needs no arguments when run from the repo root.

The artwork only needs regenerating when art.json changes:

  python3 site/build_art.py --mod "C:/path/to/mod/Omniluxia"
  python3 tools/place_paintings.py

The first needs the mod repository, because that is where the originals are (it
also reads OMNI_MOD). The second puts each painting on its article.

When the mod's map, realms, faiths, or spells change:

  python3 tools/generate_new_world.py       the World Map, Journeys, world.jpg, and the New World realm maps
                                            (it runs generate_living_map.py; do not run that one alone)
  python3 tools/generate_world_history.py   the map's "Through the ages"; run it after the line above
  python3 tools/generate_spellbook.py       the Spellbook planner

When a dated entry in the chronologies changes, or a border in the past should move:

  Edit tools/generate_world_history.py (who held what, and when) or
  tools/world_history_places.py (where each entry happened, so the map can fly
  there), then run tools/generate_world_history.py. Each block says whether its
  dates come from the chronicle, from the mod's text, or are a reconstruction.
  The New World has files of its own: tools/new_world_history.py and New-World-Chronicle.md.
  The script checks key cities against the chronicle and stops if a new entry
  has no place.

When the stops in the Journeys pages change:

  python3 tools/generate_journey_routes.py  the roads drawn beside them. Each stop is
                                 <span data-stop="TERRITORY" data-by="sea">, where
                                 data-by is sea, land, lost (land drowned in 670),
                                 or wave (a shock spreading from the first stop).


PUBLISHING  -- IMPORTANT
------------------------

A GitHub wiki repo (.wiki.git) cannot serve GitHub Pages or run GitHub Actions,
so the public site is built by a workflow in the mod repository, on its main
branch: .github/workflows/wiki-site.yml.

ONE-TIME STEP. The workflow there now uses an older copy of this folder, kept in
the mod repository's tools/wiki_site. Replace its contents with
publish-workflow.yml.reference, on main. From then on everything is built from
the wiki repository, and editing a page republishes the site in a minute or two.
A push that changes only code or images does not trigger it: open Actions ->
Build wiki site -> Run workflow for those.

Note that publishing does not change the wiki. github.com/.../wiki keeps its
standard grey GitHub theme no matter what; wikis accept no custom CSS. The
generated site is a second, parallel front door onto the same text. Link to it
from the wiki's Home page so people can find it.


HOW PAGES ARE CATEGORISED
-------------------------

Every page is filed under the displayed subject categories plus a "Lore" catch-all,
worked out from the hub pages: if Races.md links to Drow.md, Drow is a race.

Hubs are consulted in the order set by CLASSIFY_PRIORITY in build.py, which is
not the order they appear in the navigation. Curated list hubs (Races,
Religions) claim their pages before essay-style hubs (Magic, History) - those
mention half the wiki in passing and would otherwise hoover up everything.

To fix a miscategorised page, either link it from the correct hub page (better,
because it improves the wiki too) or add it to CATEGORY_OVERRIDES in build.py.
A new page appearing under "Lore" means no hub links to it.


CONVENTIONS IT UNDERSTANDS
--------------------------

The generator adapts to how this wiki is actually written:

  * Links in all three styles in use here - full github.com/.../wiki/Page URLs,
    bare [text](Page-Name), and raw <a href="Page"> - are rewritten to local
    pages, with anchors preserved.

  * The market-item generator writes Items.md as a compact loadout-slot hub and
    divides the underlying designs into slot-and-rarity catalogue pages. The
    site adds data-backed effect-focus controls to those catalogues. Run
    tools/generate_market_items_guides.py --items-only for an intentional data
    refresh from the configured mod folder.

  * The artifact generator applies the same hub-and-catalogue pattern to the
    distinct character-artifact and holy-site-treasure datasets. Bloodlines and
    Great Wonders remain single catalogues at their smaller scale, with facets
    for localization status and construction type respectively.

  * The fixed-character generator writes Character-Roster.md as an alphabetical
    hub and divides its 332 IDs into four balanced catalogues. Those pages can
    be cross-filtered by dedicated-wiki-article coverage and literal source
    setup block; the latter is traceability metadata, not inferred allegiance.

  * Unicode hyphens in legacy or incoming links are folded to ASCII hyphens,
    so older links continue to resolve after filename normalization.

  * A leading blockquote becomes the epigraph in the page header.

  * Blockquotes nested inside list items (* 51,142 / > what happened) are the
    wiki's dominant annotation pattern and are styled as a definition list.

  * The Timeline's ad-hoc section markers, -Zanic Age- and ==SERPENTINE GOLDEN
    AGE==, are promoted to real headings so the page gets structure and a
    contents sidebar. Lines containing links are skipped, which is what leaves
    the -[Level 3](...) Ranking- lines in the race pages alone.

  * Colliding titles fall back to the filename. Magic-Styles.md is headed
    "# Magic", the same as Magic.md.


DESIGN NOTES
------------

  * The palette is sampled from the mod's own main_menu_background.dds - gold
    sigils on near-black.

  * An article with a painting wears it as its header. The rest use one of fifteen
    paintings from art.json's "plates" list, dimmed so text stays legible.

  * Each category draws its plates from a terrain-appropriate subset
    (CATEGORY_PLATES) so a category looks coherent without every page being
    identical.

  * Every page reads without scripts. The interactive pages keep a still image or
    plain text inside their <div data-omni-app="..."> for GitHub and for readers
    without WebGL. prefers-reduced-motion is respected throughout.

  * One gotcha: url() inside a CSS custom property resolves relative to the
    stylesheet, not the HTML document. The generator emits
    --plate:url('img/...'), not 'assets/img/...'.


ADDING ART
----------

ONLY ART MADE FOR OMNILUXIA. No Paradox art, and none borrowed from Invictus or
any other mod. This is the author's rule, and it has no exceptions.

To add a painting, add an entry to art.json with its source file, its proof
("record": a saved prompt or generation record in the mod's
assets/portrait_backgrounds; "signature": the original file carries its
generator's embedded signature), its page, and a caption. Then run the two
commands above. build_art.py refuses an entry without proof.

Flags the game assembles from parts are redrawn by COMPOSED_FLAGS in
tools/generate_country_atlas.py, because many of the parts are Paradox's or
Invictus's. BORROWED_ICONS in tools/generate_bloodlines_artifacts.py keeps
borrowed icons off the Bloodlines page.


REMOVING THE WORLD MAP
----------------------

Delete World-Map.md and the Journeys pages, site/assets/map.js, world-map.js,
world-relief.js, and journeys.js in site/assets/data, site/assets/maps/world.jpg, tools/generate_living_map.py, and
the "map", "journey", and "roads" lines in build.py's APPS. The rest of the site carries on
without them; tools/check_site.py lists the pages that still link to them.


ARCHIVE SEARCH
--------------

Every generated page has a Search lore field leading to all.html?q=WORDS.
The All Pages archive searches article titles and full text, ranks title hits,
shows matching excerpts, and filters by subject. Query and subject selections
are kept in the URL so searches can be bookmarked and shared. The embedded
index works with both local file previews and hosted copies; no search service
is needed. JavaScript is required for full-text results. Without it, All Pages
still lists every article. GitHub's own wiki uses its native wiki search link
on Home; it does not execute this site's JavaScript.


READER GUIDES AND SCHEMATIC MAPS
------------------------------

Historical-Maps.md keeps four static SVG relationship diagrams and linked text
for the GitHub wiki. No JavaScript is needed for map links or the native
expandable historical panels. The live world atlas has been removed.

Regenerate historical diagrams after editing tools/generate_reader_maps.py:

  python tools/generate_reader_maps.py
  python site/build.py
  python tools/test_reader_maps.py
  python tools/check_site.py

Maps explicitly distinguish schematic relationships from surveyed borders.
Reading-the-Chronicles.md defines the shared lore-note labels. The visible
notes are ordinary HTML text, so their meaning survives without CSS. Original
social lore and newly composed voices are recorded separately in Sources.md.
