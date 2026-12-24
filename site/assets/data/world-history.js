/* Historical border reconstructions for World-Map "Through the ages" (1-999 LC).
 * Grounded in the Chronicles of Omniluxia Timeline (Zanic Age, Post-Zanic Age, Middle Age).
 * Every region shifts dynamically across the millennium before settling smoothly into
 * the canonical 1000 LC game-start borders.
 */
window.OMNI_HISTORY = {
  realms: {
    EAG: ["Eagelian Kingdom", [204, 158, 72], "Eagelian-Kingdom"],
    ZAN: ["Zani Empire", [176, 48, 52], "Zani-Empire"],
    RAZ: ["Razani Empire", [198, 92, 52], "Razani-Empire"],
    NAZ: ["Nazani Empire", [158, 44, 108], "Nazani-Empire"],
    SOV: ["Soventeir Empire", [58, 128, 148], "Soventeir-Empire"],
    BAE: ["Old Kingdom of Baetep", [214, 182, 92], "Baetepian"],
    DUN: ["Old Kingdom of Dune", [196, 152, 68], "Kingdom-of-Dune"],
    AZR: ["Azari Golden Kingdom", [224, 188, 58], "Azar"],
    ULA: ["Ular-Pria Imperium", [46, 134, 98], "Ular-Pria"],
    SRG: ["Kingdom of Srrorum", [148, 162, 178], "Kingdom-of-Srrorum"],
    DWG: ["Dwarven Grandlands", [122, 136, 152], "Dwarven-Grandlands"],
    COP: ["Skyreach Copper-Kings", [182, 112, 64], "Copper-Dwarf"],
    WLF: ["Waldonian Forest Elves", [64, 126, 72], "Forest-Elf"],
    KIN: ["Kinone Valley", [146, 174, 104], "Kinones"],
    HEL: ["High Elven Dominion", [208, 214, 228], "High-Elf"],
    ATH: ["Atheus Dominion", [182, 198, 224], "Atheus-Dominion"],
    RSH: ["Rishildiar Confederation", [98, 158, 118], "Half-Elf"],
    ILL: ["Illorian League", [64, 148, 188], "Illorians"],
    ARL: ["Aralans", [144, 72, 68], "Aralans"],
    ROH: ["Rohenoan Realms", [76, 104, 164], "Rohenoa-and-Rohevia"],
    BRD: ["Borderlander Tribes", [92, 116, 76], "Borderlands"],
    WEG: ["Wegalian Tribes", [114, 132, 82], "Borderlands"],
    DRK: ["Dragkhanic Hordes", [158, 62, 44], "Dragkhan"],
    QHG: ["Great Qhaganate", [172, 74, 52], "Dragkhan"],
    HOB: ["Hobgoblin Tribes", [138, 92, 48], "Hobgoblin"],
    GOB: ["Goblin Raiders", [112, 128, 52], "Goblin"],
    ORC: ["Orcish Clans", [84, 104, 58], "Orc"],
    ART: ["Arteonian Kingdoms", [142, 82, 74], "Arteon"],
    EPT: ["Eptelonian League", [96, 138, 118], "Eptelon"],
    WER: ["Werhenlander Realms", [118, 86, 134], "Werhenlanders"],
    NOR: ["Norrfalian Kingdoms", [108, 126, 154], "Human"],
    DRW: ["Drow Incursions", [74, 48, 96], "Drow"],
    STL: ["Stellaric Guild-League", [78, 138, 178], "Stellaric"],
    FLU: ["Flusenland Marches", [112, 148, 122], "Werhenlanders"],
    HER: ["Herulian Jarldoms", [134, 106, 148], "Human"],
    ARZ: ["Arzocan League", [156, 126, 92], "Human"],
    ERN: ["Ernorrfalian Chiefdoms", [92, 128, 148], "Human"],
    POL: ["Polarian Hearths", [142, 186, 212], "Polaria"],
    ZAI: ["Zainudian Cities", [198, 128, 64], "Zainudian-World"],
    CEL: ["Celtican Realms", [78, 138, 92], "Human"],
    FAR: ["Farland Kingdoms", [126, 98, 78], "Morrigon"],
    LES: ["Lesmodir Clans", [142, 122, 84], "Luxterra"],
    ZER: ["Zerywani Hordes", [184, 140, 76], "Zerywani"],
    ZEC: ["Zechii Realm", [154, 118, 178], "Zerywani"],
    LEC: ["Lechii Clans", [188, 78, 72], "Zerywani"],
    ROS: ["Rossovi Tribes", [86, 146, 112], "Zerywani"],
    GUR: ["Gurinic Dominion", [74, 152, 138], "New-World"],
    DAW: ["Dawostiri Jade Realm", [178, 68, 82], "New-World"],
    MYC: ["Great Mycelium", [134, 86, 148], "Mycelar"],
    ARM: ["Aramean Confederation", [192, 154, 88], "Arame"]
  },
  eras: [
    {
      year: 1,
      title: "Foundation of the Eagelian Kingdom",
      map: {
        // Eagelian Kingdom (Sumun the Great) in central Luxterra
        "Eagelia": "EAG", "Adanvem": "EAG", "Shawuante": "EAG", "Cyamaza": "EAG", "Enente": "EAG", "Ytalia": "EAG",
        // Wegalia & western frontier owned by Wegalian / Borderlander tribes
        "North Wegalia": "WEG", "Central Wegalia": "WEG", "South Wegalia": "WEG",
        "Old Frontlines": "BRD", "Gelica": "BRD", "Borderlands": "BRD", "Marshlands": "BRD",
        // Old Kingdom of Baetep & Azari Golden Kingdom
        "Lower Baetep": "BAE", "Upper Baetep": "BAE", "Usire Baetep": "BAE",
        "The Golden Foothills": "AZR", "The Iron Foothills": "AZR", "The Bronze Foothils": "AZR",
        "Eastern Karksm": "AZR", "Western Karksm": "AZR",
        // Bhaxnmrechtem & Zainddia
        "Zainddia": "ZAI", "Northern Bhaxnmrechtem": "ZAI", "Central Bhaxnmrechtem": "ZAI", "Southern Bhaxnmrechtem": "ZAI",
        // Zerywani Hordes across the eastern plains
        "Ponoramia": "ZER", "Dochry": "ZER", "Lechia": "ZER", "Eqalugaargaamiut": "ZER",
        "Polnebowie": "ZER", "Dolny": "ZER", "Mizhykraina": "ZER", "Zarusshovia": "ZER", "Russhovia": "ZER",
        // Dwarven, Elven, Kinone, and Skyreach realms
        "The Dwarven Grandlands": "DWG", "Green Valley": "SRG", "World's Lungs Forest": "WLF", "Peaceful Valley": "KIN",
        "The Skyreach Passages": "COP", "The Skyreach Steppes": "COP",
        "Western Skyreach Foothills": "COP", "Eastern Skyreach Foothills": "COP",
        "Lesmodir": "LES", "Karshkek": "LES",
        // Northern Luxterra, Wakvircu/Stellaric, Flusenlands, Arzocan, Ernorrfalie, Polaria
        "Northern Flusenlands": "STL", "Central Flusenlands": "STL", "Southern Flusenlands": "STL",
        "Herulia": "HER", "Western Arzocan": "HER", "Eastern Arzocan": "HER",
        "North Ernorrfalie": "ERN", "Central Ernorrfalie": "ERN", "South Ernorrfalie": "ERN",
        "Polarian Lowlands": "POL", "Saamjennam": "POL",
        "Balthazaria": "NOR", "Deep Rift Valley": "NOR", "Norrfalian Highlands": "NOR",
        // Ular-Pria Imperium, Orcs, Hobgoblins, Dragkhans, Farlands
        "Austropetolian Archipelago": "ULA", "Southern Austropetolian Isles": "ULA", "Northern Austropetolian Isles": "ULA",
        "Rendun": "ORC", "Balaria Remun": "ORC",
        "Dragon Pass": "HOB", "The Dragonlands": "DRK", "Kainaxarthos": "DRK", "The Farlands": "FAR",
        // Arteon, Eptelon, Horteon
        "Northern Arteon": "ART", "Mtslasria": "ART", "Agadzewgmen": "ART", "Nalasahilnava": "ART", "Southern Isles": "ART",
        "Northern Eptelon": "EPT", "Southern Eptelon": "EPT",
        "Nova Atheus": "HEL", "Cymevia": "HEL",
        // Werhenlanders, Celtica, Illorians
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER", "Werhenssia": "WER",
        "Rohenoa": "CEL", "Rohevia": "CEL", "Celtica": "CEL", "Northern Celtica": "CEL",
        "Northern Vetalia": "CEL", "Central Vetalia": "CEL", "Western Vetalia": "CEL",
        "Pror-Marrenica": "ILL", "Ar-Marrenica": "ILL", "Yr-Marrenica": "ILL", "Ur-Marrenica": "ILL",
        "Inner Passage Enclaves": "ILL",
        // New World island civilizations
        "Northern Gurin": "GUR", "Central Gurin": "GUR", "Southern Gurin": "GUR",
        "Northern Dawostir": "DAW", "Southern Dawostir": "DAW",
        "Wiishmshoo": "MYC", "Hebreaden Archipelago": "MYC",
        "Ousri Nomas": "ARM", "Yugjigun": "ARM", "Wuruwijab": "ARM"
      }
    },
    {
      year: 60,
      title: "Conquests of Zanis the Great",
      inherit: true,
      map: {
        "Eagelia": "ZAN", "Adanvem": "ZAN", "Shawuante": "ZAN", "Cyamaza": "ZAN", "Enente": "ZAN", "Ytalia": "ZAN",
        "Lower Baetep": "ZAN", "Usire Baetep": "ZAN", "Upper Baetep": "DUN",
        "The Iron Foothills": "ZAN", "The Bronze Foothils": "ZAN", "The Golden Foothills": "ZAN",
        "North Wegalia": "ZAN", "Central Wegalia": "ZAN", "South Wegalia": "ZAN",
        "Pror-Marrenica": "ZAN", "Ar-Marrenica": "ZAN", "Yr-Marrenica": "ZAN", "Ur-Marrenica": "ZAN",
        "Northern Bhaxnmrechtem": "ZAN", "Central Bhaxnmrechtem": "ZAN", "Southern Bhaxnmrechtem": "ZAN",
        // Northern shifts: Stellaric expands into Western Arzocan; Polarians push into North Ernorrfalie
        "Western Arzocan": "STL", "North Ernorrfalie": "POL"
      }
    },
    {
      year: 95,
      title: "High Elven Slaver Fleets & the Three Brothers",
      inherit: true,
      map: {
        "Northern Arteon": "HEL", "Mtslasria": "HEL", "Southern Isles": "HEL",
        "The Dragonlands": "QHG", "Kainaxarthos": "QHG",
        // Zerywani Hordes divide among the descendants of the Three Brothers
        "Dochry": "ZEC", "Polnebowie": "ZEC", "Dolny": "ZEC", "Eqalugaargaamiut": "ZEC",
        "Lechia": "LEC", "Ponoramia": "LEC",
        "Mizhykraina": "ROS", "Zarusshovia": "ROS", "Russhovia": "ROS",
        // Flusenland Marches split from Stellaric; Arzocan League forms
        "Southern Flusenlands": "FLU", "Eastern Arzocan": "ARZ"
      }
    },
    {
      year: 353,
      title: "Reunification After the War of the Three Emperors",
      inherit: true,
      map: {
        "Old Frontlines": "ZAN", "Gelica": "ZAN", "Celtica": "ZAN", "Northern Celtica": "ZAN",
        "Rohenoa": "ZAN", "Rohevia": "ZAN", "Northern Horteon": "HEL",
        // Zerywani shifting: Lechii push into Dochry & Polnebowie; Rossovi push into Dolny
        "Dochry": "LEC", "Polnebowie": "LEC", "Dolny": "ROS",
        // Skyreach & Farlands shifts
        "Eastern Skyreach Foothills": "LES", "The Farlands": "QHG",
        // Northern Luxterra shifts
        "Western Arzocan": "ARZ", "Central Flusenlands": "FLU", "North Ernorrfalie": "ERN",
        // New World island shifts
        "Northern Gurin": null, "Northern Dawostir": null
      }
    },
    {
      year: 578,
      title: "Aralan Mercenaries & Zanic Peak",
      inherit: true,
      map: {
        "Rohevia": "ARL", "Rohenoa": "ROH",
        "Borderlands": "ZAN", "Northern Vetalia": "ZAN", "Central Vetalia": "ZAN", "Western Vetalia": "ZAN",
        "Northern Werhen": "ZAN", "Central Werhen": "ZAN", "Eastern Werhen": "ZAN",
        "Inner Passage Enclaves": "ZAN",
        // Eptelon raided; Stellaric resurges in Central Flusenlands
        "Northern Eptelon": "HEL", "Central Flusenlands": "STL",
        "Karshkek": "COP"
      }
    },
    {
      year: 669,
      title: "Eve of the Great Collapse",
      inherit: true,
      map: {
        "Eastern Karksm": "ZAN", "Western Karksm": "ZAN",
        "Zainddia": "ZAN", "Marshlands": "ZAN",
        // Zechii rebound across Dochry & Polnebowie
        "Dochry": "ZEC", "Polnebowie": "ZEC"
      }
    },
    {
      year: 690,
      title: "The Razani–Nazani Split",
      inherit: true,
      map: {
        // Western continent -> Nazani Empire
        "North Wegalia": "NAZ", "Central Wegalia": "NAZ", "South Wegalia": "NAZ",
        "Old Frontlines": "NAZ", "Gelica": "NAZ", "Borderlands": "NAZ",
        "Celtica": "NAZ", "Northern Celtica": "NAZ",
        "Marshlands": "BRD", "Green Valley": "GOB", "Dragon Pass": "GOB", "The Farlands": "FAR",
        // Eastern continent -> Razani Empire
        "Eagelia": "RAZ", "Adanvem": "RAZ", "Shawuante": "RAZ", "Cyamaza": "RAZ", "Enente": "RAZ", "Ytalia": "RAZ",
        "Pror-Marrenica": "RAZ", "Ar-Marrenica": "RAZ", "Yr-Marrenica": "RAZ", "Ur-Marrenica": "RAZ",
        "Lower Baetep": "RAZ", "Usire Baetep": "RAZ", "Upper Baetep": "DUN",
        "Northern Bhaxnmrechtem": "RAZ", "Central Bhaxnmrechtem": "RAZ", "Southern Bhaxnmrechtem": "RAZ",
        "The Golden Foothills": "AZR", "The Iron Foothills": "AZR", "The Bronze Foothils": "AZR",
        "Eastern Karksm": "AZR", "Western Karksm": "AZR",
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER",
        // Post-Collapse upheavals: Ular-Pria shatters, Drow emerge, Ernorrfalie pushes into Arzocan
        "Austropetolian Archipelago": null, "Southern Austropetolian Isles": null, "Northern Austropetolian Isles": null,
        "Rendun": null, "Balaria Remun": null, "Southern Isles": null, "Inner Passage Enclaves": null,
        "Deep Rift Valley": "DRW", "Norrfalian Highlands": "DRW",
        "Eastern Arzocan": "ERN", "Herulia": null, "Peaceful Valley": null,
        // Great Collapse ripples across the New World isles
        "Hebreaden Archipelago": null, "Ousri Nomas": null, "Yugjigun": null
      }
    },
    {
      year: 750,
      title: "Post-Collapse Fragmentation",
      inherit: true,
      map: {
        "Northern Vetalia": "RSH", "Central Vetalia": "RSH", "Western Vetalia": null,
        "Northern Arteon": null, "Mtslasria": null, "Agadzewgmen": null, "Nalasahilnava": null,
        "Northern Eptelon": null, "Southern Eptelon": null,
        "Nova Atheus": "ATH", "Cymevia": "ATH", "Northern Horteon": null,
        "The Dwarven Grandlands": null, "World's Lungs Forest": null,
        "Northern Werhen": null, "Central Werhen": null, "Eastern Werhen": null, "Werhenssia": null,
        "Deep Rift Valley": null, "Norrfalian Highlands": null,
        "Rohenoa": null, "Rohevia": null, "Zainddia": null,
        // Zerywani plains shift: Zechii reclaim Dolny; Lechii hold Lechia & Ponoramia
        "Dolny": "ZEC", "Southern Flusenlands": null, "Western Skyreach Foothills": null
      }
    },
    {
      year: 795,
      title: "Founding of the Order of Yvius Balthazar",
      inherit: true,
      map: {
        "Balthazaria": null,
        "Western Arzocan": null, "Saamjennam": null, "North Ernorrfalie": null
      }
    },
    {
      year: 850,
      title: "Soventeir & the Successor Kingdoms",
      inherit: true,
      map: {
        "Northern Vetalia": null, "Central Vetalia": null,
        "Celtica": null, "Northern Celtica": null, "Gelica": null, "The Farlands": null,
        "The Iron Foothills": null, "The Bronze Foothils": null, "Eastern Karksm": null, "Western Karksm": null,
        "Dragon Pass": null, "Green Valley": null, "Borderlands": null, "Marshlands": null,
        "Northern Bhaxnmrechtem": null, "Central Bhaxnmrechtem": null, "Southern Bhaxnmrechtem": null,
        "The Dragonlands": "SOV", "Kainaxarthos": "SOV",
        // Northern Luxterra & Skyreach gradually fragment
        "Central Flusenlands": null, "Eastern Arzocan": null, "South Ernorrfalie": null,
        "The Skyreach Passages": null, "Karshkek": null,
        // Zerywani: Ponoramia & Russhovia break away, core Three Brothers realms still active
        "Ponoramia": null, "Russhovia": null,
        // New World isles
        "Central Gurin": null, "Wuruwijab": null
      }
    },
    {
      year: 902,
      title: "The Open Harbors Settlement",
      inherit: true,
      map: {
        "Pror-Marrenica": "ILL", "Ar-Marrenica": "ILL",
        "Ytalia": null, "Enente": null, "Cyamaza": null,
        "Lower Baetep": null, "Usire Baetep": null, "Upper Baetep": null,
        "The Golden Foothills": null, "Old Frontlines": null,
        "Nova Atheus": null, "Cymevia": null,
        "Polarian Lowlands": null, "Central Ernorrfalie": null, "Lesmodir": null
      }
    },
    {
      year: 912,
      title: "Illorian Independence",
      inherit: true,
      map: {
        "Pror-Marrenica": null, "Ar-Marrenica": null,
        "Yr-Marrenica": null, "Ur-Marrenica": null,
        "The Dragonlands": null, "Kainaxarthos": null,
        "The Skyreach Steppes": null, "Eastern Skyreach Foothills": null,
        // Zerywani late fragmentation
        "Eqalugaargaamiut": null, "Mizhykraina": null, "Lechia": null
      }
    },
    {
      year: 945,
      title: "The Great Zinduidian Revolt & Late Fragmentation",
      inherit: true,
      map: {
        // Stellaric / Wakvircu coast & Zerywani cores settle toward modern realms
        "Northern Flusenlands": null,
        "Dochry": null, "Polnebowie": null, "Dolny": null, "Zarusshovia": null,
        "Southern Dawostir": null
      }
    },
    {
      year: 975,
      title: "Eve of the Modern Era",
      inherit: true,
      map: {
        "North Wegalia": null, "South Wegalia": null,
        "Shawuante": null, "Adanvem": null,
        "Southern Gurin": null, "Wiishmshoo": null
      }
    }
  ]
};
