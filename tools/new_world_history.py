"""The New World's part of the World Map's "Through the ages". Used by generate_world_history.py.

New-World-Chronicle.md tells the same story in words; change both together. What the mod's text says is marked [M].
Everything else was written for the wiki, with the author's approval, and is free to change:
  * Na'athran's empire outlives him and decays from 1 to 455 LC.
  * The Chimera King's slave empire stands from 560 to 710 LC and breaks because he has no heir.
  * The Hollowing, a plague of eighty years (917-997 LC), empties the country no crown holds in 1000 LC.
Stages are played in order of their first year, so the blocks below may be read, and edited, in any order.
"""
from __future__ import annotations

CROWNS = {
    "NAE": ["Empire of Na'athran", [206, 196, 150], "Naathran"],
    "FSK": ["Kingdom of the First Scale", [74, 122, 72], "Saurthi"],
    "RTC": ["Rootbound Concord", [136, 92, 150], "Mycelar"],
    "GRW": ["Commonwealth of the Open Caps", [168, 112, 140], "The-Hollowing"],
    "CSW": ["League of the Western Aeries", [120, 164, 200], "The-Hollowing"],
    "UHK": ["Underholds of Drommokh", [120, 116, 140], "Vothkin"],
    "THG": ["Thromgard", [150, 126, 110], "The-Hollowing"],
    "PYK": ["Pyre Kingdom", [196, 74, 40], "Khedrim"],
    "CND": ["Cindermark", [170, 98, 66], "The-Hollowing"],
    "VCD": ["Volcindra", [206, 120, 74], "The-Hollowing"],
    "DRE": ["Dragon Emperors", [214, 172, 62], "Tsaalan"],
    "HPK": ["Pack of the First Alpha", [112, 128, 168], "Ulvenar"],
    "JDT": ["Shadowed Throne", [48, 142, 104], "Tenmari"],
    "NNX": ["Princes of Nuunxil", [96, 152, 132], "The-Hollowing"],
    "TDC": ["Tide Compact", [60, 148, 166], "Selkanu"],
    "MRN": ["Marunai Shores", [84, 170, 176], "The-Hollowing"],
    "CHE": ["Empire of the Chimera King", [206, 150, 40], "Chimera-King"],
    "YAW": ["Eternal Empire of Yawurrung", [150, 62, 98], "Arame"],
}
PEOPLES = {
    "saurthi": ["Saurthi Clutches", "Saurthi"], "mainmycelar": ["Mycelar Groves", "Mycelar"], "tsaalan": ["Tsaalan Riders", "Tsaalan"],
    "vothkin": ["Vothkin Holds", "Vothkin"], "ulvenar": ["Ulvenar Packs", "Ulvenar"], "khedrim": ["Khedrim Hearths", "Khedrim"],
    "tenmari": ["Tenmari Courts", "Tenmari"], "aerie": ["Ayrith Aeries", "Ayrith"], "tidefolk": ["Selkanu and Maru Shores", "Selkanu"],
    "hollowed": ["Hollowed Country", "The-Hollowing"],
}
OF_GROUP = {"saurthi": "saurthi", "mycelar": "mainmycelar", "tsaalan": "tsaalan", "vothkin": "vothkin", "ulvenar": "ulvenar", "khedrim": "khedrim", "tenmari": "tenmari"}

MAINLAND = ("Bjornhald|Ulfmark|Stenvik|Grimwold|Caerthon|Cwmderi|Cassandre|Serenthia|Drasillon|Darroch|Glenmorven|Tynwyllt|Ormgard|Thurvod|Valdheim|"
            "Meridian|Palentor|Morvenlaith|Briannon|Dobrovia|Mirograd|Gorislav|Valentis|Aurelian")
ISLES = "Northern Dawostir|Southern Dawostir|Northern Gurin|Central Gurin|Southern Gurin|Ousri Nomas|Yugjigun|Wuruwijab|Wiishmshoo|Hebreaden Archipelago"
# Realms the plague erased: crown -> (region, the seat it is measured from)
LOST = {"GRW": ("Grimwold", 6443), "CSW": ("Cassandre", 1131), "NNX": ("Valentis", 1824), "CND": ("Ormgard", 6726), "VCD": ("Thurvod", 6431),
        "MRN": ("Gorislav", 1643), "THG": ("Tynwyllt", 6547)}
# When the Hollowing empties each country: first and last year.
HOLLOWING = {
    "Gorislav": (917, 950), "Palentor": (921, 944), "Mirograd": (921, 944), "Briannon": (924, 955), "Aurelian": (919, 958), "Valentis": (922, 968),
    "Meridian": (927, 955), "Morvenlaith": (928, 958), "Thurvod": (928, 972), "Dobrovia": (931, 962), "Glenmorven": (934, 972), "Tynwyllt": (936, 980),
    "Ormgard": (936, 983), "Valdheim": (940, 976), "Darroch": (943, 978), "Drasillon": (944, 980), "Serenthia": (947, 984), "Cassandre": (950, 992),
    "Stenvik": (956, 988), "Cwmderi": (953, 985), "Caerthon": (956, 990), "Grimwold": (959, 996), "Bjornhald": (964, 995), "Ulfmark": (968, 997),
    "Southern Gurin": (929, 960), "Central Gurin": (933, 966), "Northern Gurin": (937, 974), "Southern Dawostir": (935, 978), "Northern Dawostir": (946, 988),
    "Yugjigun": (941, 985), "Ousri Nomas": (948, 962), "Wuruwijab": (944, 976), "Hebreaden Archipelago": (939, 970), "Wiishmshoo": (940, 941),
}


def write(g: dict) -> None:
    """g is generate_world_history's own namespace: its territories, its layers, and its verbs."""
    ROWS, BY, TAGS, crowns, peoples = g["ROWS"], g["BY"], g["TAGS"], g["crowns"], g["peoples"]
    reg, group, held, at, put, near, far, closest, noise = (g[k] for k in ("reg", "group", "held", "at", "put", "near", "far", "closest", "noise"))
    take, free, settle = g["take"], g["free"], g["settle"]
    main, isles = reg(MAINLAND), reg(ISLES)
    new = main | isles
    tag_of = {p: TAGS[ROWS[p][3]] for p in new if ROWS[p][3] >= 0}
    empty = new - set(tag_of)
    capital = lambda t: g["REALMS"][t][5]
    queue: list = []

    for p in new:
        crowns[p] = [(1, None)]
    for p in main:  # who lived there from the first year
        who = {"angel_elves": "aerie", "sea_giants": "tidefolk"}.get(g["MAP"]["cultures"][ROWS[p][4]][1]) if ROWS[p][4] >= 0 else None
        if who:
            peoples[p] = [(1, who)]
    # the dates of the queue only settle which stage plays first
    def when(year, act):
        queue.append((year, len(queue), act))

    def T(first, last, key, lands, start=None):
        when(first, lambda: take(first, last, key, lands() if callable(lands) else lands, start))

    def F(first, last, lands, start=None, inward=False):
        when(first, lambda: free(first, last, lands(), start, inward))

    def swell(key, seat, among, *stages, spare=""):
        """Each stage (first, last, count) leaves the crown with the `count` territories of `among` nearest its seat."""
        def act(first, last, count):
            goal = closest(seat, count, among)
            now = held(key, first, new)
            free(first, last, now - goal, seat, True)
            keep = set(spare.split())
            take(first, last, key, {p for p in goal - now if at(crowns, p, first) not in keep}, seat)
        for first, last, count in stages:
            when(first, lambda a=first, b=last, c=count: act(a, b, c))

    def end(key, first, last, seat=None):
        when(first, lambda: free(first, last, held(key, first, new), seat, True))

    # ------------------------------------------------------------------ the empire without its emperor
    AYRITH, SERENTHIA = capital("Q06"), reg("Serenthia")
    T(1, 1, "NAE", reg("Serenthia|Cassandre|Drasillon|Valdheim|Darroch|Glenmorven|Meridian|Palentor|Morvenlaith|Briannon|Ormgard") | closest(AYRITH, 30, reg("Stenvik")))
    in_empire = lambda names, year: (lambda: held("NAE", year, reg(names)))
    F(12, 34, in_empire("Palentor|Briannon", 12), (3710, 1230))
    F(29, 52, in_empire("Stenvik", 29), (3540, 350))
    F(48, 88, in_empire("Morvenlaith|Meridian", 48), (3600, 1090))
    T(74, 90, "NAE", closest(capital("Q11"), 12, reg("Meridian")), (3600, 1000))       # one last expedition down the south road
    F(103, 131, in_empire("Meridian", 103), (3640, 1100))
    F(126, 171, in_empire("Ormgard", 126), 1838)
    F(182, 214, lambda: held("NAE", 182, reg("Darroch")) - closest(AYRITH, 34, reg("Darroch")), capital("Q13"))
    F(246, 297, in_empire("Cassandre", 246), (3330, 560))
    F(255, 262, in_empire("Darroch", 255), capital("Q13"))
    F(309, 344, lambda: held("NAE", 309, reg("Valdheim")) - closest(capital("X02"), 9, reg("Valdheim")), (3900, 770))
    T(402, 409, "Q14", lambda: held("NAE", 402, reg("Glenmorven")), capital("Q14"))      # [M] the Jade-Heart constructs refuse the vaults
    T(418, 420, "Q33", closest(capital("Q33"), 9, reg("Darroch|Glenmorven")), capital("Q33"))
    T(431, 438, "Q08", closest(capital("Q08"), 24, reg("Drasillon")), capital("Q08"))
    T(455, 455, "Q06", lambda: held("NAE", 455, SERENTHIA))
    T(455, 455, "X02", lambda: held("NAE", 455))

    # ------------------------------------------------------------------ the Ayrith after it
    sky, west_sky = reg("Serenthia|Cassandre|Drasillon"), reg("Cassandre")
    swell("Q07", capital("Q07"), west_sky, (318, 372, 22), (430, 468, 48), (505, 540, 27), (640, 676, 52), (735, 760, 34), (842, 866, 41), spare="Q06 NAE")
    swell("CSW", 1131, west_sky, (352, 401, 18), (470, 503, 40), (560, 600, 58), (668, 690, 38), (770, 812, 62), spare="Q07 Q06 NAE Q26")
    swell("Q06", AYRITH, sky, (470, 548, 88), (596, 640, 112), (690, 712, 66), (768, 806, 74), (870, 890, 58), spare="Q08 X02")
    swell("Q26", capital("Q26"), reg("Cassandre|Serenthia"), (702, 709, 20), (744, 760, 32), (815, 832, 22), spare="Q07")
    swell("Q08", capital("Q08"), reg("Drasillon|Valdheim|Serenthia"), (520, 545, 30), (612, 634, 21), (720, 748, 34), (830, 850, 27), spare="X02")
    swell("X02", capital("X02"), reg("Drasillon|Valdheim"), (478, 502, 24), (590, 622, 14), (705, 720, 19), (801, 826, 12), spare="Q08")

    # ------------------------------------------------------------------ the packs
    north = reg("Bjornhald|Ulfmark|Stenvik")
    swell("Q15", capital("Q15"), reg("Bjornhald"), (96, 160, 18), (240, 290, 33), (380, 410, 24), spare="Q16")
    swell("Q16", capital("Q16"), reg("Ulfmark|Bjornhald"), (131, 188, 20), (305, 348, 42), (420, 440, 30), spare="Q15")
    swell("Q39", capital("Q39"), reg("Stenvik|Cassandre"), (170, 226, 22), (301, 340, 46), (400, 430, 34), spare="Q07 CSW")
    # [M] one Alpha, one horn, and the peace did not outlive him by long: all of it has to fit inside a single life
    T(508, 519, "HPK", reg("Bjornhald"), capital("Q15"))
    T(522, 537, "HPK", reg("Ulfmark"), capital("Q15"))
    T(541, 556, "HPK", reg("Stenvik"), capital("Q39"))
    T(557, 566, "HPK", near((3080, 480), 88, reg("Grimwold")) | closest(capital("Q39"), 26, west_sky), capital("Q15"))
    F(569, 575, lambda: held("HPK", 569, reg("Grimwold|Cassandre")), capital("Q15"), True)
    T(577, 584, "Q39", lambda: held("HPK", 577, reg("Stenvik")), capital("Q39"))
    T(579, 588, "Q16", lambda: held("HPK", 579, reg("Ulfmark")), capital("Q16"))
    T(588, 590, "Q15", lambda: held("HPK", 588, reg("Bjornhald")), capital("Q15"))
    swell("Q15", capital("Q15"), reg("Bjornhald|Ulfmark"), (640, 662, 58), (715, 738, 40), (826, 851, 53), spare="")
    swell("Q16", capital("Q16"), reg("Ulfmark|Bjornhald"), (672, 700, 60), (752, 790, 47), (862, 880, 56), spare="")
    swell("K06", capital("K06"), reg("Stenvik"), (694, 712, 16), (780, 801, 27), (852, 866, 20), spare="")
    swell("Q39", capital("Q39"), reg("Stenvik|Cassandre"), (722, 744, 38), (812, 838, 47), spare="K06")

    # ------------------------------------------------------------------ the Mycelar of the west
    groves = reg("Caerthon|Cwmderi|Grimwold")
    swell("RTC", capital("Q09"), groves, (88, 140, 46), (152, 214, 104), (225, 262, 156))
    F(284, 318, lambda: held("RTC", 284, reg("Grimwold")), capital("Q09"), True)
    F(371, 402, lambda: held("RTC", 371, reg("Cwmderi")), capital("Q09"), True)
    T(439, 446, "Q24", closest(capital("Q24"), 30, reg("Caerthon")), capital("Q24"))
    T(505, 505, "Q09", lambda: held("RTC", 505))
    swell("Q10", capital("Q10"), reg("Grimwold"), (322, 360, 22), (452, 480, 38), (610, 648, 29), (728, 760, 42), (838, 860, 31), spare="HPK")
    swell("GRW", 6443, reg("Grimwold"), (418, 470, 26), (581, 632, 54), (690, 718, 36), (775, 820, 58), spare="Q10 HPK")
    swell("X01", capital("X01"), reg("Cwmderi|Cassandre"), (466, 512, 20), (603, 640, 40), (741, 766, 30), (846, 870, 37), spare="CSW Q07 Q26 Q06")
    swell("X03", capital("X03"), reg("Caerthon"), (521, 530, 9), (650, 672, 24), (757, 763, 15), spare="Q24")
    swell("Q09", capital("Q09"), reg("Caerthon|Cwmderi"), (560, 590, 44), (680, 716, 58), (790, 822, 46), spare="Q24 X03 X01")
    swell("Q24", capital("Q24"), reg("Caerthon"), (540, 566, 20), (633, 659, 34), (725, 740, 25), (851, 874, 31), spare="X03")

    # ------------------------------------------------------------------ the holds, and the constructs
    deep = reg("Darroch|Tynwyllt|Glenmorven")
    swell("UHK", capital("Q13"), reg("Darroch"), (120, 180, 30), (215, 262, 72), (330, 361, 100), spare="NAE Q33")
    T(384, 431, "UHK", closest(capital("Q32"), 40, reg("Tynwyllt")), (3440, 830))
    swell("THG", 6547, reg("Tynwyllt"), (300, 338, 14), (465, 500, 30), (668, 690, 38), (760, 790, 27), (850, 868, 33), spare="CHE Q02 Q32")
    T(496, 512, "Q32", lambda: held("UHK", 496, reg("Tynwyllt")), capital("Q32"))
    T(641, 645, "Q35", closest(capital("Q35"), 38, reg("Darroch")), capital("Q35"))
    T(645, 645, "Q13", lambda: held("UHK", 645))
    swell("Q35", capital("Q35"), reg("Darroch|Tynwyllt"), (701, 725, 46), (788, 810, 36), (861, 878, 42), spare="Q13 Q32 THG")
    swell("Q13", capital("Q13"), reg("Darroch|Glenmorven"), (742, 770, 62), (840, 859, 55), spare="Q35 Q33 Q14")
    swell("Q14", capital("Q14"), reg("Glenmorven|Ormgard"), (470, 494, 52), (565, 592, 40), (742, 768, 47), (830, 846, 36), spare="Q33 Q13 CHE K03 K01")
    swell("Q33", capital("Q33"), reg("Darroch|Glenmorven"), (536, 550, 16), (780, 794, 11), spare="Q13 UHK")

    # ------------------------------------------------------------------ the pyre-kings
    fire = reg("Ormgard|Thurvod|Valdheim")
    swell("PYK", 1838, fire, (171, 228, 48), (270, 324, 88), (362, 410, 140), (433, 470, 176), spare="NAE X02 DRE")
    T(588, 594, "K04", closest(capital("K04"), 30, reg("Valdheim")), capital("K04"))
    T(604, 606, "K03", closest(capital("K03"), 26, reg("Ormgard")), 1838)                   # [M] the hearthwards of Oznar hold the mountain
    T(648, 655, "K02", lambda: held("PYK", 648, reg("Thurvod")), capital("K02"))
    T(655, 655, "K01", lambda: held("PYK", 655))
    swell("CND", 6726, reg("Ormgard|Valdheim"), (671, 702, 30), (755, 786, 46), (841, 860, 37), spare="K03 K04 X02")
    swell("VCD", 6431, reg("Thurvod"), (688, 717, 26), (773, 802, 42), (846, 870, 34), spare="CHE")
    swell("K01", capital("K01"), reg("Ormgard|Thurvod|Glenmorven"), (706, 730, 38), (802, 818, 27), (858, 872, 33), spare="K03 Q14 Q33 CND")
    swell("K03", capital("K03"), reg("Ormgard"), (718, 742, 33), (821, 840, 28), spare="K01")
    swell("K02", capital("K02"), reg("Thurvod|Ormgard"), (724, 750, 58), (806, 830, 44), (874, 892, 52), spare="K01 VCD")
    swell("K04", capital("K04"), reg("Valdheim|Drasillon"), (690, 716, 38), (790, 812, 31), spare="X02 Q08")

    # ------------------------------------------------------------------ the First Scale's heirs, and the Dragon Emperors
    marsh = reg("Dobrovia|Mirograd")
    POOL = 1540
    T(1, 1, "FSK", marsh | near((3700, 1330), 95, reg("Gorislav")))
    F(41, 118, lambda: held("FSK", 41, reg("Gorislav")), (3860, 1370))
    F(86, 155, lambda: held("FSK", 86, reg("Dobrovia")) - closest(capital("Q01"), 26, marsh), (3250, 1010))
    T(205, 208, "Q01", lambda: held("FSK", 205, reg("Dobrovia")), capital("Q01"))
    T(230, 233, "Q00", lambda: held("FSK", 230), POOL)
    swell("Q02", capital("Q02"), reg("Tynwyllt|Dobrovia"), (243, 281, 13), (402, 440, 25), (547, 570, 17), (741, 760, 23), (836, 850, 16), spare="Q01 CHE THG")
    swell("X00", capital("X00"), reg("Dobrovia"), (318, 344, 14), (470, 498, 22), (655, 672, 11), (764, 789, 19), spare="CHE Q01")
    swell("Q01", capital("Q01"), reg("Dobrovia"), (300, 330, 36), (430, 452, 27), (548, 566, 33), spare="X00 Q02")
    swell("Q38", capital("Q38"), reg("Gorislav"), (505, 525, 8), (610, 640, 17), (748, 768, 10), (842, 858, 14), spare="TDC X17 MRN")
    TSAALAN = capital("Q11")
    T(171, 190, "Q11", closest(TSAALAN, 16, reg("Meridian")), TSAALAN)
    T(214, 214, "DRE", lambda: held("Q11", 214))
    T(214, 232, "DRE", reg("Meridian|Morvenlaith"), TSAALAN)
    T(238, 266, "DRE", reg("Briannon|Palentor"), TSAALAN)
    T(271, 309, "DRE", closest(TSAALAN, 34, reg("Thurvod")) | closest(TSAALAN, 22, reg("Glenmorven")) | closest(TSAALAN, 14, reg("Tynwyllt")), TSAALAN)
    T(312, 326, "DRE", closest(TSAALAN, 20, reg("Aurelian|Valentis")) | reg("Mirograd") - closest(POOL, 5, reg("Mirograd")), TSAALAN)
    F(338, 361, lambda: held("DRE", 338, reg("Aurelian|Valentis|Thurvod")), TSAALAN, True)
    F(366, 398, lambda: held("DRE", 366, reg("Glenmorven|Tynwyllt")) | held("DRE", 366, reg("Mirograd")), TSAALAN, True)
    F(398, 403, lambda: held("DRE", 398, reg("Morvenlaith")), capital("Q03"))
    T(398, 398, "Q11", lambda: held("DRE", 398, reg("Meridian")))
    F(399, 426, lambda: held("DRE", 399, reg("Briannon|Palentor")), TSAALAN, True)
    swell("Q12", capital("Q12"), reg("Palentor|Mirograd"), (435, 458, 13), (520, 541, 20), spare="Q00")
    swell("Q37", capital("Q37"), reg("Palentor|Meridian"), (470, 474, 5), spare="Q12")
    swell("X19", capital("X19"), reg("Briannon|Thurvod"), (446, 452, 9), (530, 541, 6), spare="K02 PYK Q04")
    swell("Q11", TSAALAN, reg("Meridian|Thurvod|Briannon"), (485, 506, 36), (540, 556, 26), spare="PYK X19 Q04 Q37")
    swell("Q00", POOL, reg("Mirograd|Gorislav|Palentor"), (446, 470, 14), (559, 571, 10), spare="Q12 TDC")

    # ------------------------------------------------------------------ the hives, and the Chimera King
    HIVE, WALLS, jade = capital("Q03"), capital("Q17"), reg("Aurelian")
    swell("Q03", HIVE, reg("Morvenlaith"), (421, 440, 8), (478, 500, 15), (528, 540, 12), spare="Q05")
    swell("Q05", capital("Q05"), reg("Morvenlaith|Meridian"), (444, 450, 5), spare="Q03 Q11")
    fields = lambda count, names: closest(HIVE, count, reg(names))
    T(560, 560, "CHE", lambda: held("Q03", 560))
    T(560, 563, "CHE", reg("Morvenlaith"), HIVE)
    T(566, 582, "CHE", reg("Meridian") | {capital("Q37")}, HIVE)                              # Tsaalan's wells
    T(585, 602, "CHE", lambda: reg("Briannon") - held("X19", 585), TSAALAN)                   # [M] his guard builds the fortress-hives of Mantheen; the swarm breaks on Talasara
    T(604, 620, "CHE", reg("Palentor") - {capital("Q12")}, capital("Q37"))
    T(621, 621, "CHE", closest(capital("Q12"), 3, reg("Mirograd|Palentor")))                 # Qadiir opens its gates
    T(613, 617, "CHE", reg("Mirograd") - closest(POOL, 6, reg("Mirograd")), capital("Q37"))   # the siege in the reeds...
    T(618, 619, "Q00", lambda: held("CHE", 618, reg("Mirograd")) - {6554}, POOL)  # ...and what the fog did to it
    T(626, 644, "CHE", fields(36, "Dobrovia") - closest(capital("Q01"), 3, reg("Dobrovia")), HIVE)
    T(645, 645, "CHE", closest(capital("Q01"), 3, reg("Dobrovia")))
    T(648, 662, "CHE", fields(34, "Tynwyllt") - closest(capital("Q32"), 6, reg("Tynwyllt")), HIVE)
    T(652, 668, "CHE", fields(24, "Glenmorven") | fields(8, "Thurvod"), HIVE)
    T(656, 667, "CHE", {p for p in jade if far(p, WALLS) > 14 and far(p, WALLS) + far(p, capital("Q04")) < 1.12 * far(WALLS, capital("Q04"))}, capital("Q04"))  # [M] to the walls of Tenmari
    T(675, 688, "Q17", lambda: held("CHE", 675, jade), WALLS)
    F(676, 684, lambda: held("CHE", 676, reg("Thurvod")), HIVE, True)                         # the year without a harvest, and what followed
    T(689, 693, "Q32", lambda: held("CHE", 689, reg("Tynwyllt")) - fields(20, "Tynwyllt"), capital("Q32"))
    T(696, 699, "CHE", lambda: held("Q32", 696) & fields(27, "Tynwyllt"), HIVE)
    # 710: the King dies. The five broods divide the empire within the year.
    T(710, 711, "Q04", lambda: held("CHE", 710, reg("Briannon|Palentor")), capital("Q04"))
    T(710, 711, "Q31", lambda: held("CHE", 710, reg("Dobrovia")), capital("Q31"))
    T(710, 711, "Q05", closest(capital("Q05"), 16, reg("Morvenlaith|Meridian")), capital("Q05"))
    T(711, 712, "Q25", lambda: held("CHE Q04", 711, reg("Palentor")), capital("Q25"))
    T(712, 712, "Q03", lambda: held("CHE", 712))
    # and then piece by piece
    T(716, 731, "Q32", lambda: held("Q03", 716, reg("Tynwyllt")), capital("Q32"))
    T(719, 733, "Q14", lambda: held("Q03", 719, reg("Glenmorven")) - fields(6, "Glenmorven"), capital("Q14"))
    T(722, 741, "Q11", lambda: held("Q03 Q05", 722, reg("Meridian")), TSAALAN)               # the wells come home
    T(727, 746, "Q01", lambda: held("Q31", 727) - closest(capital("Q31"), 12, reg("Dobrovia")), capital("Q01"))
    T(738, 742, "Q12", lambda: held("Q25", 738) - closest(capital("Q25"), 9, reg("Palentor|Gorislav|Briannon")), capital("Q12"))   # the free cities buy themselves
    T(744, 745, "Q37", closest(capital("Q37"), 5, reg("Palentor")), capital("Q37"))
    T(751, 760, "X19", closest(capital("X19"), 8, reg("Briannon")), capital("X19"))
    T(771, 788, "Q03", lambda: held("Q31 Q05", 771) - closest(capital("Q31"), 7, reg("Dobrovia")) - closest(capital("Q05"), 5, reg("Morvenlaith")), HIVE)
    T(779, 792, "Q01", closest(capital("Q01"), 40, reg("Dobrovia")) - closest(capital("X00"), 13, reg("Dobrovia")) - closest(capital("Q31"), 7, reg("Dobrovia")), capital("Q01"))
    swell("Q11", TSAALAN, reg("Meridian|Morvenlaith|Thurvod"), (796, 815, 39), (868, 886, 31), spare="Q03 Q05 K02 VCD Q37")
    swell("Q04", capital("Q04"), reg("Briannon|Aurelian"), (766, 790, 25), (822, 841, 32), spare="X19 JDT Q17 Q25")
    swell("Q12", capital("Q12"), reg("Palentor|Mirograd"), (803, 822, 24), (879, 892, 19), spare="Q37 Q25 Q00")
    F(856, 881, lambda: held("Q03", 856, reg("Glenmorven|Tynwyllt")), HIVE, True)
    T(861, 873, "Q02", closest(capital("Q02"), 19, reg("Tynwyllt")), capital("Q02"))
    swell("Q00", POOL, reg("Mirograd|Gorislav"), (752, 774, 21), (858, 880, 12), spare="Q12 Q38 MRN")

    # ------------------------------------------------------------------ jade
    jade, dusk = reg("Aurelian"), reg("Valentis")
    VAULT, LAKE = 6314, capital("Q29")
    T(1, 1, "JDT", closest(VAULT, 30, jade))
    swell("JDT", VAULT, jade | dusk, (22, 74, 52), (118, 176, 96), (204, 268, 168), (300, 316, 140), spare="DRE")
    F(341, 372, lambda: held("JDT", 341, dusk), VAULT, True)
    T(355, 360, "Q29", closest(LAKE, 18, dusk), LAKE)
    T(420, 420, "Q17", lambda: held("JDT", 420))
    swell("Q29", LAKE, dusk, (430, 462, 40), (541, 580, 72), (660, 688, 50), (762, 800, 66), (870, 889, 58), spare="Q17")
    swell("Q17", VAULT, jade | dusk, (446, 472, 60), (508, 536, 92), (596, 640, 116), (703, 736, 74), (811, 838, 98), spare="Q29 Q04 X10")
    swell("NNX", 1824, dusk, (610, 640, 22), (721, 748, 41), (838, 862, 33), spare="Q29 Q17 X10")
    T(908, 911, "X10", closest(capital("X10"), 18, jade | dusk), capital("X10"))

    # ------------------------------------------------------------------ the tide-folk
    shore = reg("Gorislav") | closest(capital("K05"), 10, jade)
    swell("TDC", capital("X17"), shore, (124, 180, 34), (222, 270, 62), (350, 381, 48), (441, 470, 70), spare="JDT Q17 FSK")
    T(560, 566, "MRN", closest(1643, 26, reg("Gorislav")), 1643)
    T(640, 640, "X17", lambda: held("TDC", 640))
    T(702, 706, "K05", closest(capital("K05"), 17, shore), capital("K05"))
    swell("MRN", 1643, reg("Gorislav"), (668, 690, 40), (755, 780, 30), (833, 856, 38), spare="K05 Q38")
    swell("X17", capital("X17"), reg("Gorislav"), (716, 740, 22), (800, 820, 31), (878, 893, 24), spare="K05 Q38")
    swell("K05", capital("K05"), shore, (788, 806, 24), (864, 880, 19), spare="Q17 X17")

    # ------------------------------------------------------------------ the islands [M] for who and what, our own dates
    dawn, gurin, ousri = reg("Northern Dawostir"), reg("Northern Gurin|Central Gurin|Southern Gurin"), reg("Ousri Nomas")
    dream = reg("Wuruwijab|Yugjigun")
    T(1, 1, "AS1", dawn)
    T(1, 1, "AS3", ousri)
    T(1, 1, "AS2", closest(capital("AS2"), 5, gurin))
    T(1, 1, "SAA", closest(capital("SAA"), 6, reg("Wuruwijab")))
    F(90, 160, lambda: held("AS2", 90) - {capital("AS2")}, capital("AS2"), True)                # [M] the armies abandon Gurin
    F(120, 190, lambda: held("AS1", 120) - closest(capital("AS1"), 16, dawn), (3324, 1125), True)
    T(150, 150, "YAW", lambda: held("SAA", 150))
    T(150, 330, "YAW", dream, capital("SAA"))
    T(402, 470, "YAW", closest(capital("SAA"), 20, ousri), capital("SAA"))
    T(505, 507, "AS3", lambda: held("YAW", 505, ousri), capital("AS3"))                       # [M] Caosrathia
    T(509, 512, "SG4", closest(capital("SG4"), 8, ousri), capital("SG4"))                     # [M] the Aelwatain Decree
    T(612, 620, "SG5", closest(capital("SG5"), 10, ousri), capital("SG5"))                    # [M] the Manu rise
    F(840, 888, lambda: held("YAW", 840) - closest(capital("SAA"), 13, reg("Wuruwijab")), capital("SAA"), True)
    T(888, 888, "SAA", lambda: held("YAW", 888))
    swell("MUI", capital("MUI"), reg("Wiishmshoo"), (690, 698, 5), (704, 744, 13), (771, 806, 21), (840, 871, 28), (902, 926, 33))
    T(761, 830, "MU2", tag_lands(BY, "MU2"), capital("MU2"))
    T(801, 862, "MU3", tag_lands(BY, "MU3"), capital("MU3"))
    T(846, 885, "MU4", tag_lands(BY, "MU4"), capital("MU4"))
    T(872, 900, "MU5", tag_lands(BY, "MU5"), capital("MU5"))
    T(927, 929, "MU1", tag_lands(BY, "MU1"), capital("MU1"))
    small = sorted({t for p, t in tag_of.items() if p in isles} - {"AS1", "AS2", "AS3", "SAA", "SG4", "SG5", "MUI", "MU1", "MU2", "MU3", "MU4", "MU5"})
    for t in small:  # the small island realms rise, quarrel, and shrink at their own pace, and once held far more than they do now
        first = 210 + int(noise("isle", t) * 300)
        home = {ROWS[q][11] for q in BY["tag"][t]}
        lands = {p for p in near(capital(t), 70, isles) if ROWS[p][11] in home}
        beat = [int(12 * noise("beat", t, i)) for i in range(6)]
        swell(t, capital(t), lands, (first, first + 26, 4), (first + 74 + beat[0], first + 112, 9), (first + 150 + beat[1], first + 178, 5),
              (first + 212 + beat[2], first + 248, 12), (first + 288 + beat[3], first + 320, 7), (first + 352 + beat[4], first + 385, 11),
              spare="AS1 AS2 AS3 YAW SAA SG4 SG5 MUI MU1 MU2 MU3 MU4 MU5")
    swell("AS1", capital("AS1"), dawn | reg("Southern Dawostir"), (268, 300, 22), (415, 441, 15), (572, 600, 19), (733, 760, 9))
    swell("AS3", capital("AS3"), ousri, (640, 668, 13), (729, 751, 19), (838, 860, 14), spare="SG4 SG5")
    swell("SG5", capital("SG5"), ousri, (690, 712, 14), (780, 803, 8), (866, 890, 11), spare="SG4 AS3")
    swell("YAW", capital("SAA"), dream, (352, 380, 44), (596, 640, 36), (688, 715, 45), (770, 800, 27))

    for _, _, act in sorted(queue, key=lambda q: q[:2]):
        act()

    # ------------------------------------------------------------------ 880-916: the full country, the last borders before the plague
    region = {p: g["MAP"]["regions"][ROWS[p][11]] for p in new}
    seats = {t: capital(t) for t in set(tag_of.values())}
    final = dict(tag_of)
    lost_of = {r: k for k, (r, _) in LOST.items()}
    for p in empty:
        crown, reach = min(((t, far(p, q)) for q, t in tag_of.items() if region[q] == region[p]), key=lambda e: (e[1], e[0]), default=(None, 999))
        if region[p] in lost_of and reach > 17:
            crown = lost_of[region[p]]
        final[p] = crown or at(crowns, p, 880)
    for p, t in final.items():
        if t in ("MU1", "MUI") or (t and at(crowns, p, 916) == t):
            continue
        start = 884 + int(28 * min(1, far(p, seats.get(t) or LOST[t][1]) / 130) * (0.7 + 0.3 * noise("late", p)))
        put(crowns, p, max(start, 908) if t == "X10" else start, t)       # [M] Cozcoz left "in the time of our grandparents"
    # a few quarrels the plague did not stop: the borders that were settled only by exhaustion
    for t, taken_from, year in (("Q12", "Q00", 941), ("X10", "Q17", 933), ("Q16", "Q15", 951), ("K01", "K03", 946), ("Q35", "Q32", 958), ("Q02", "Q01", 938), ("Q08", "X02", 962), ("K06", "Q39", 971)):
        theirs = [p for p, k in final.items() if k == taken_from and p in tag_of]
        for p in sorted(p for p, k in tag_of.items() if k == t and p in main):
            if p != seats[t] and min((far(p, q) for q in theirs), default=999) < 13 and crowns[p][-1][0] < year:
                put(crowns, p, 905, taken_from)
                put(crowns, p, year + int(noise("quarrel", p) * 7), t)
    # ------------------------------------------------------------------ 917-997: the Hollowing
    for name, (first, last) in HOLLOWING.items():
        lands = [p for p in empty if region[p] == name]
        crowded = {p: min((far(p, q) for q, t in tag_of.items() if region[q] == name), default=0) for p in lands}
        order = sorted(lands, key=lambda p: -crowded[p] * (0.6 + 0.8 * noise("fever", p)))      # the outlying country first
        for i, p in enumerate(order):
            year = first + round((last - first) * i / max(1, len(order) - 1))
            put(crowns, p, year, None)
            put(peoples, p, year, "hollowed")
    for p, t in tag_of.items():  # whatever happened, 1000 LC is as the setup has it
        if at(crowns, p, 999) != t:
            put(crowns, p, max(crowns[p][-1][0] + 1, 960 + int(noise("last", p) * 34)), t)
    return None


def tag_lands(BY, tag):
    return set(BY["tag"][tag])


# Where each entry of New-World-Chronicle.md happened: (year, words found in it) -> places, as in world_history_places.py.
PLACES = {
    (1, "reigns nowhere"): [1700, "k:NAE"], (34, "last garrison in Palentor"): ["r:Palentor|Briannon"], (52, "watchtowers"): ["r:Stenvik"],
    (74, "something to prove"): [6748, "r:Meridian"], (88, "Rootbound"): [864, "r:Caerthon"], (118, "First Scale"): [1540, "r:Gorislav"],
    (131, "Garruk"): [1476, 6748], (171, "pyre-king"): [1838, "r:Ormgard"], (180, "Tide Compact"): [6543, "k:TDC"],
    (205, "Volssk"): [6210, "r:Dobrovia"], (214, "Dragon Emperor"): [6748, "r:Meridian"], (230, "Spawning Pool"): [1540],
    (255, "Underholds"): [1390, "r:Darroch"], (266, "Dragon Emperors"): ["r:Briannon|Palentor"], (284, "Rootbound"): [864, "r:Grimwold|Caerthon"],
    (297, "Cassandre"): ["r:Cassandre"], (326, "Dragon Emperors"): [6748, "k:DRE"], (355, "Temraja"): [6724], (398, "Morxiln"): [3322, 6531],
    (402, "Jade-Heart"): [1496, "r:Glenmorven"], (418, "Ice-Heart"): [6634], (431, "Condar"): [6284], (455, "last regent"): [1700, 6802],
    (470, "Pyre Kingdom"): [1838, "k:PYK"], (519, "First Alpha"): [3335, "r:Bjornhald|Ulfmark|Stenvik"], (505, "Wuvujen"): [5454, 5362],
    (512, "Kordurn"): [6488], (526, "Tzikkra"): [6531, "r:Morvenlaith"], (528, "Krrael"): [6531], (560, "Krrael"): [6531, "r:Morvenlaith|Meridian"],
    (582, "Meridian"): [6748, 6531, "k:CHE"], (584, "First Alpha"): [3335, 1476, 2545], (588, "four claimants"): [1838, "k:PYK"], (602, "Mantheen"): [6148, 6355], (604, "Oznar"): [3655, 1838],
    (612, "Manu"): [4992], (618, "Spawning Pool"): [1540, "r:Mirograd"], (629, "marsh-chief"): [1540], (621, "Qadiir"): [6805, 4390], (645, "Volssk"): [6210, 1390, 649],
    (655, "Pyrran"): [934, 6626], (667, "walls of Tenmari"): [50, 6148], (668, "Chimera King"): [6531, "k:CHE"], (670, "sun turns red"): [6531, "r:Morvenlaith|Gorislav|Aurelian"],
    (690, "Yokoshkyo"): [4673], (693, "Kordurn"): [6488], (698, "Komshike"): [4673], (702, "Ayrneth"): [6566, 6318], (710, "Krrael"): [6531, "k:CHE"],
    (711, "bell"): [6531, 6148, 508, 6361, 6788], (712, "Law of Daughters"): [6531], (731, "Kordurn"): [6488], (741, "Tsaalan"): [6748],
    (742, "Qadiir"): [6805, 6788], (746, "Volssk"): [6210], (757, "Glaenis"): [6490, 864], (788, "queens of Tzzkrix"): [6531], (801, "Monyo"): [3476, 4733],
    (881, "salt flats"): [6531], (908, "Cozcoz"): [1834], (888, "Yawurrung"): [5292], (910, "Garruk"): [1476, 3335],
    (915, "unclaimed valley"): ["r:Gorislav|Ulfmark|Caerthon|Valentis"], (917, "pearl-boat"): [1643, "r:Gorislav"], (922, "jade roads"): [50, 6724, "r:Aurelian|Valentis"],
    (926, "Hyoshin"): [4673, 4127], (931, "hives"): [6531, "r:Morvenlaith|Dobrovia|Meridian"], (940, "Purple Emperor"): [4673, "r:Wiishmshoo"],
    (950, "Marunai"): [1643, "r:Gorislav"], (956, "Skolvar"): [2876, "r:Stenvik"], (968, "Nuunxil"): [1824, 6724], (972, "Volcindra"): [6431, "r:Thurvod"],
    (980, "Thromgard"): [6547, "r:Tynwyllt"], (983, "Cindermark"): [6726, 1496], (992, "Western Aeries"): [1131, 2093, "r:Cassandre"],
    (996, "Open Caps"): [6443, "r:Grimwold"], (997, "Ulfmark"): [1476, "r:Ulfmark"], (999, "count each other"): ["r:Gorislav|Ulfmark|Caerthon|Valentis"],
}
