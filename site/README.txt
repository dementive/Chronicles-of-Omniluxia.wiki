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
  build_art.py                   Grades the mod's .dds art into web images.
  assets/style.css               The entire visual design. No framework.
  preview/                       Build output. Open preview/index.html.
  publish-workflow.yml.reference A GitHub Actions workflow, kept for later.
                                 It does nothing here (see PUBLISHING below).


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

The artwork only needs regenerating when the mod's own art changes:

  python3 site/build_art.py --mod "C:/path/to/mod/Omniluxia"

That one needs the mod repository because the source images are .dds files in
the mod's gfx/ folder. It also reads OMNI_MOD from the environment, or you can
set OMNI_MOD or pass --mod to the script. Pillow is required for this step.


PUBLISHING  -- IMPORTANT
------------------------

This site CANNOT be published from this repository.

A GitHub wiki repo (.wiki.git) is a special kind of repo. GitHub Pages will not
serve from it and GitHub Actions will not run in it. Everything here therefore
works for local viewing only.

To put it on the web, this site/ folder needs to live in an ordinary repository.
Two options:

  1. A separate repo of its own, e.g. omniluxia-wiki-site. Its workflow checks
     out this wiki for the text and the mod repo for the art at build time.
     Nothing gets added to the mod repo. Publishes to
     <you>.github.io/omniluxia-wiki-site

  2. Inside the mod repository, with the workflow triggered by the "gollum"
     event, which GitHub fires whenever anyone edits the wiki. The site then
     rebuilds itself about a minute after any wiki edit, with no local step.
     Publishes to <owner>.github.io/Chronicles-of-Omniluxia

publish-workflow.yml.reference is written for option 2. Moving it to
.github/workflows/wiki-site.yml in an ordinary repo, and switching on
Settings -> Pages -> Source -> GitHub Actions, is all it needs.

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

  * Hero backgrounds are the fifteen loading screens, softened, desaturated and
    pushed through an obsidian/gold duotone. Ungraded they are obviously bright
    gameplay captures and text is illegible over them.

  * Each category draws its plates from a terrain-appropriate subset
    (CATEGORY_PLATES) so a category looks coherent without every page being
    identical.

  * A tiny progressive-enhancement script powers only search fields and the
    mobile navigation details element. Scroll reveals use animation-timeline:
    view() behind an @supports guard, so browsers without it simply show the
    content. prefers-reduced-motion is respected.

  * About 2.6 MB of art for the whole site, shared across every page.

  * One gotcha: url() inside a CSS custom property resolves relative to the
    stylesheet, not the HTML document. The generator emits
    --plate:url('img/...'), not 'assets/img/...'.


ADDING ART
----------

Every image on the site is currently the mod's own: the fifteen loading screens,
the main menu background and the wordmark. Seventeen source files, nothing
external. Keep it that way where you can.

Put new images in site/assets/img/ and reference them from a page or from
style.css. If you add anything, add a line to the Artwork section of
preview/credits.html describing what it is and where it came from. Credit only
what is actually on the site - a credits page listing sources that go unused is
worse than no credits page.

build_art.py only emits sizes the site loads: 1280 for desktop hero plates, 800
for narrow viewports and the social preview. If you add a new size, wire it up
in style.css, or don't generate it.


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

World-Atlas.md keeps a labeled geographic JPG fallback; Historical-Maps.md keeps
static SVG relationship diagrams. Both retain linked text for the GitHub wiki. The static-site generator embeds the five trusted
local SVGs so their region links work with keyboard and pointer input. No
JavaScript is needed for map links or the native expandable historical panels.

Regenerate historical diagrams after editing tools/generate_reader_maps.py:

  python tools/generate_reader_maps.py
  python site/build.py
  python tools/test_reader_maps.py
  python tools/check_site.py

Maps explicitly distinguish schematic relationships from surveyed borders.
Reading-the-Chronicles.md defines the shared lore-note labels. The visible
notes are ordinary HTML text, so their meaning survives without CSS. Original
social lore and newly composed voices are recorded separately in Sources.md.


GEOGRAPHIC WORLD ATLAS
----------------------

The world atlas now uses actual province geometry and height relief. Build it
with tools/generate_world_atlas.py --mod PATH. This generator requires numpy
and Pillow (both are available in the bundled workspace Python). It reads the
mod only; it does not modify game data. Run site/build.py afterwards.

Outputs include the terrain WebP, starting-ownership border overlay, traced
region SVG, labeled JPG fallback, and a JSON source manifest. Source positions
and aspect ratio are preserved. Two old Eptelon references (598, 897) paint
isolated impassable New World cells; they remain visible land but are excluded
from Eptelon’s hit region. The manifest documents this adjustment.

Zoom, pan, keyboard navigation, region selection, and the boundary toggle are
implemented locally in site.js. No online map service is required, and the
preview works from file://. Without JavaScript, region links still navigate
to articles and the text guide remains available.

The historical-diagram generator writes only its four historical SVGs; it
never replaces the geographic world atlas.
