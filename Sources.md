# Sources

This page records external and development material used to develop and cross-check the lore of the Chronicles of Omniluxia Wiki. External sources and mod files are evidence for the setting, but the wiki's pages remain the clearest statement of current canon when details have changed during development.

## Visual History of the Zani Empire, 619-1001 LC

* **Video:** [Chronicles of Omniluxia - Visual History of the Zani Empire 619-1001 LC](https://www.youtube.com/watch?v=IlOfHsAzH1U)
* **Creator:** PEliaz

The video is a compact visual reference for the Zani Empire's late history. It is especially useful alongside the [Timeline](Timeline), [Zani Empire](Zani-Empire), [Great Northern War](Great-Northern-War), and [Great Collapse](Great-Collapse) pages. The video has no captions, so individual map labels and transitions should be checked against the written timeline before being treated as definitive.

### Lore Covered by the Video

* **619-621 LC:** the Zani campaigns against Saptarum and Srrorum, the sack of Saptabi, the Saptan feudatory settlement, the end of the Pax Zanica, and the Zani defeat at Hlivikkabi.
* **626-651 LC:** the spread of independence movements, the rise of steppe pressure, and the approach of the Great Northern War.
* **652-670 LC:** Zani conquest of the United Northern Empire's capitals, the siege of Petramonis, and the Incident that destroyed the old imperial order.
* **671-690 LC:** the oceanic separation of the empire, competing emperors, regional revolts and invasions, the restoration campaigns of O-Punnzen, and the final division into the Razani and Nazani empires.
* **697-1001 LC:** the changing borders of the successor states, the rise of Zainudianism and Helluvianism, the growth of the Soventeir and Zakara powers, and the crises that precede the modern setting.

## Original Wiki History Additions

The **Omostthanat of the Veiled Lamps (746–748 LC)** and **Omostthanat of the Open Harbors (898–902 LC)** were written as original historical lore on October 25, 2026. They connect the existing accounts of O-Peliaz's martyrdom, Kainaxari persecution, the Second Great Helluvian Revolt, and Central Intermarenica's liberation. Their names, expedition narratives, and settlements are wiki additions, not claims extracted from the mod snapshot below. See the [Timeline](Timeline#historical-omostthanats) and [Post-Zanic Age](Post-Zanic-Age).

## Reader Guides and Original Social Lore

The October 25, 2026 reader expansion adds [World in 1000 LC](World-in-1000-LC), [World Atlas](World-Atlas), [Historical Maps](Historical-Maps), and [Reading the Chronicles](Reading-the-Chronicles) as syntheses and navigation aids grounded in existing wiki articles. The four historical diagrams are editorial schematics, not exports of historical province data. The World Atlas now uses the actual game province grid, height field, river map, and area definitions, with an optional starting-ownership boundary overlay. Its source hashes are recorded in `site/assets/maps/reader/world-atlas-data.json`.

[Everyday Life](Everyday-Life) adds original regional customs for households, meals, work, marriage, mourning, and local magical instruction. [Pilgrimage and Festivals](Pilgrimage-and-Festivals) uses the sacred places already recorded in Historical Sites and the calendar associations recorded in Luxterran Calendar; the traveler’s bowl, Keeping of the Veiled Lamps, Harbor Bells, and their local practices are new wiki lore. They have no claimed mod-localization provenance or universal observance date.

[Voices of the Chronicles](Voices-of-the-Chronicles) consists of newly composed in-world vignettes voiced by unnamed composite narrators. These are neither recovered source quotations nor words assigned to existing named characters. Their judgments are distinguished from the chronological anchors accompanying them.

Reading labels now appear on the new guides and selected existing articles where faith, narrator bias, disputed chronology, or campaign outcomes could otherwise be mistaken for a single authoritative account. The labels describe the kind of claim, not a hierarchy of cultures or religions.

## Omniluxia Mod Files

The wiki also cross-checks lore against the Imperator: Rome mod files and named development snapshots. These files are useful for short canonical notes that may not yet have full prose pages.

### Current Development Snapshot

The October 25, 2026 review compares the previous August 13 snapshot (`2bcb170e`) with the public [development branch](https://github.com/dementive/Chronicles-of-Omniluxia/tree/3a042afacdefefa4d51d0c4121ae88b1adb96d59), commit `3a042afacdefefa4d51d0c4121ae88b1adb96d59`, dated October 24, 2026. At the time of review, `main` points to `b7b47fecbac7a025a39557493ea52e55f9013ecc`; the source for this pass is `dev`.

The [commit comparison](https://github.com/dementive/Chronicles-of-Omniluxia/compare/2bcb170e...3a042afacdefefa4d51d0c4121ae88b1adb96d59) contains 40 development commits. This pass incorporates the new Helluvian expedition and refugee accounts, local folk instruction and Kinweaving, the revised Razani succession premise, the Three Crowns formation name, Elemenic terminology, Razani institutions, the Velkopic prophet Nenataulong, golems, and the possible Sea Elven colony at Ashkarun. Formatting changes, file moves, balance tweaks, and implementation fixes are not treated as new historical events. Existing generated equipment, territorial statistics, and character rosters have not been bulk-regenerated from this snapshot.

Principal October sources under `localization/english/`:

* `Omniluxia/omni_shannah_crusade_l_english.yml` for [Omostthanat](Omostthanat), the Shannah's office, and religious expedition accounts.
* `event_chains/choo_ularianexplorer_l_english.yml` for the [Ularian explorer](Ularian-Explorer), refugee settlements, Etenazun, and the explorer's Ullas.
* `mechanics/omni_folk_discovery_l_english.yml`, `mechanics/omni_folk_practitioner_l_english.yml`, and `mechanics/omni_kinweaving_l_english.yml` for the expanded [Folk Magic](Folk-Magic) traditions.
* `Omniluxia/choo_lorestart_l_english.yml`, event `lorestart.1.desc`, for the revised [Razani](Razani-Empire) succession account. The old adopted, non-Zani claimant premise is superseded by the emperor's son and the council's objection to his lack of military experience.
* `nation_formation_l_english.yml`, `form_atheusian_empire_desc` and `ATU`, for the [High Elven](High-Elf) Rhoi-Kuonsvrie Imperium.
* `religions_l_english.yml`, `desc_the_old_pantheon`, for the [Elemenic Faith](Old-Pantheon) and man'a.

Additional October sources are `eventsrazanicivil_l_english.yml` for the Council, Theon System, and Amsinenne; `deities/deities_shamanist_beliefs_l_english.yml` for Nenataulong and Velkopic interpretation; `traits_royalblood_l_english.yml` for [Golems](Golem); and `Omniluxia/omniluxia_zorgo_l_english.yml`, event `me_zorgoomni.109_desc`, for the possible [Sea Elven](Sea-Elf) Ashkarun settlement.

Branching campaign stories describe possible outcomes rather than additions to the fixed chronology. Mechanical costs and durations are labeled as current campaign rules.

The August pass remains the source for the ten New World peoples, culture groups, regional faiths, and formation ladder, drawing on `Omniluxia/nw_lorestart_l_english.yml`, `common/cultures/00_new_world_races.txt`, related culture definitions, `common/religions/00_default.txt`, deity localization, and `nation_formation_l_english.yml`.

### Zanis and the Early Empire

* **Timeline:** `Timeline.md`, especially 41-97 LC, records Zanis's return, coup, conquests, calendar reform, retirement, death, and religious ascent tradition.
* **Load tips:** `localization\load_tips\load_tips_l_english.yml` preserves compact lore about Zanis, Cyrogelos, the Luxterran Calendar reform, the Betrayal at Ruzel, the Pomegranate Throne, the missing body of Zanis, Wishtheon's invitation, and the later memory of the Cult of Zanis.
* **Zanisite deities:** `common\deities\00_zanism.txt` identifies Zanis as the First Emperor and places Cyrogelos/Sol, Lupegen/Mercurio, Mina/Minerva, Wishtheon/Ceresia, Sumun, and others within the Cult of Zanis.
* **Treasures:** `setup\main\02_treasures.txt` includes the Imperial Zani Regalia, Ashes of Zanis, and Tales from the Zanic Age as surviving relics or records associated with the Zanic world.
