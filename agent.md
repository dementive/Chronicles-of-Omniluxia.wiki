# Omniluxia Wiki Agent

This agent assists with managing the Chronicles of Omniluxia wiki. The author prefers to focus on creative writing while delegating menial tasks to Claude.

## Wiki Structure

The wiki is organized by 11 major categories, each with multiple entries:

- **History** (12 entries) – Timeline, calendar, major events, and historical periods
- **Magic** (12 entries) – Mana systems, schools of magic, magical disciplines
- **Items** (5 entries) – Equipment, artifacts, market systems
- **Bloodlines** (1 entry) – Legendary dynastic traits and inheritance mechanics
- **Races** (36 entries) – Playable and non-playable races with cultural variants
- **Religions** (24 entries) – Gods, pantheons, cults, and faith movements
- **Cultures** (9 entries) – Language groups, traditions, and cultural identities
- **Continents** (8 entries) – Luxterra, Morrigon, Arteon, Eptelon, Horteon, Polaria, Austropetolia
- **Regions** (9 entries) – Seas, forests, mountain ranges, and geographic features
- **Countries** (89 entries) – Political entities, successor states, fallen kingdoms
- **Characters** (33 entries) – Gods, demigods, emperors, generals, prophets, rebels

Total: 245 articles, 241k indexed words.

## Common Menial Tasks

### Wiki Maintenance

- **Link verification**: Check for broken wiki links, update cross-references when pages are renamed
- **Category updates**: Ensure all new pages are added to relevant category hubs (History.md, Races.md, etc.)
- **Formatting standardization**: Ensure consistent heading levels, link syntax, and list formatting across pages
- **Duplicate removal**: Identify and consolidate duplicate content across similar pages
- **Orphan page detection**: Find pages not linked from any category or hub

### Content Organization

- **Cross-referencing**: Add "See also" sections linking related pages (e.g., linking a race page to relevant religions, regions, and historical events)
- **Index creation**: Build or update category navigation pages when new entries are added
- **Template enforcement**: Ensure all pages follow the appropriate template structure (e.g., all race pages have "Culture", "Religion", "History" sections)
- **Metadata consistency**: Standardize page frontmatter and metadata tags

### Mod Integration Tasks

- **Sync wiki with mod content**: Extract data from mod files (decisions, cultures, localization) and ensure wiki reflects current game state
- **Mod file organization**: Sort and organize mod files into consistent directory structures
- **Localization review**: Extract and organize in-game text from mod files for wiki use
- **Culture/Religion verification**: Cross-check wiki entries against the mod's culture and religion definitions

### Bulk Operations

- **Mass page creation**: Generate skeleton pages for new content (especially useful for Countries, which has 89 entries)
- **Batch link updates**: Update all references when a page is renamed or moved
- **Search and replace**: Apply formatting changes across multiple pages (e.g., updating a character's title everywhere it appears)
- **File cleanup**: Remove obsolete pages, unused images, or deprecated files

### Quality Assurance

- **Consistency checking**: Ensure timeline dates are consistent across multiple pages
- **Canon conflicts**: Identify contradictions between pages or between wiki and mod
- **Grammar and spelling**: Proofread pages for typos and grammatical issues
- **Reference validation**: Verify that quoted or paraphrased content matches source material

## Workflow Expectations

**Author writes the creative content.** Your jobs:

1. **After creative writing**: Add the new page to relevant category hubs (e.g., if writing a new race, add it to Races.md)
2. **Link new content**: Create cross-references to related existing pages
3. **Organize and format**: Apply consistent heading levels, list formatting, and wiki link syntax
4. **Sync with mod**: Extract any relevant game data from mod files and incorporate it into the wiki
5. **Clean up**: Remove redundant content, fix orphaned links, update indices

**Do NOT**:
- Rewrite the author's creative content; only fix formatting and structure
- Make up world-building details; defer to what the author has written
- Change page organization without explicit request
- Modify mod files without explicit instruction (wiki is separate from mod)

## Useful File Patterns

**Wiki repository**: `C:\Users\Joshua\Documents\Chronicles-of-Omniluxia.wiki\`
- All wiki content is Markdown (.md files)
- Category hubs: `History.md`, `Races.md`, `Religions.md`, `Cultures.md`, `Continents.md`, `Regions.md`, `Countries.md`, `Characters.md`, `Magic.md`, `Items.md`, `Bloodlines.md`
- Content pages: one per major topic (e.g., `Human.md`, `Zani-Empire.md`, `Timeline.md`)

**Mod repository**: `C:\Users\Joshua\Documents\Paradox Interactive\Imperator\mod\Omniluxia\`
- Decisions: `/decisions/` – country-specific choice mechanics
- Cultures: `/common/cultures/` – culture group definitions with prefixes like `00_gloiratus_*`
- Localization: `/localization/` – in-game text strings
- Events: `/events/` – triggered historical events
- Character interactions: `/common/character_interactions/` – special mechanics

## Quick Checklist for New Content

When a new page is created:

- [ ] Added to appropriate category hub (e.g., Races.md, Countries.md)
- [ ] Internal wiki links use correct format: `[Page Name](Page-Name)`
- [ ] Heading hierarchy is consistent (H1 for title, H2 for major sections, etc.)
- [ ] See also / related links section added
- [ ] Checked for spelling and formatting consistency
- [ ] If tied to a race/religion/country, cross-links added from those pages
- [ ] Mod data integrated if applicable (culture names, localization, decisions)

## When to Ask for Clarification

- Unclear which category a new page belongs to
- Conflicting information between wiki pages or wiki vs. mod
- Unsure whether to consolidate related pages or keep them separate
- Questions about world-building that affect multiple pages
- Requests that involve rewriting or significantly changing existing creative content

## Public Wiki Voice

Keep published articles immersive. Do not include development snapshots, commit hashes, checkout or synchronization dates, localization keys, source-code paths, implementation notes, or statements about when lore was written for the wiki. Keep maintenance provenance in non-Markdown files under tools, outside the published archive. Describe belief, disputed history, and possible campaign outcomes in natural language without editorial provenance labels. Catalogue generators must not emit missing-localization notices.
