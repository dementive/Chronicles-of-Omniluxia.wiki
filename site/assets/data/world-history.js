/* Historical border reconstructions for World-Map "Through the ages" (1-999 LC).
 * Grounded in the Chronicles of Omniluxia Timeline (Zanic Age, Post-Zanic Age, Middle Age).
 * Regions omitted or set to null display their canonical 1000 LC realms so the map
 * transitions smoothly into 1000 LC with no jarring pop-in or anachronisms.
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
    WLF: ["Waldonian Forest Elves", [64, 126, 72], "Forest-Elf"],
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
    WER: ["Werhenlander Realms", [118, 86, 134], "Werhenlanders"],
    NOR: ["Norrfalian Kingdoms", [108, 126, 154], "Human"],
    DRW: ["Drow Incursions", [74, 48, 96], "Drow"],
    ZAI: ["Zainudian Cities", [198, 128, 64], "Zainudian-World"],
    CEL: ["Celtican Realms", [78, 138, 92], "Human"],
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
        // Wegalia & western frontier owned by Wegalian / Borderlander tribes (NO Nazani yet!)
        "North Wegalia": "WEG", "Central Wegalia": "WEG", "South Wegalia": "WEG",
        "Old Frontlines": "BRD", "Gelica": "BRD", "Borderlands": "BRD", "Marshlands": "BRD",
        // Old Kingdom of Baetep
        "Lower Baetep": "BAE", "Upper Baetep": "BAE", "Usire Baetep": "BAE",
        // Azari Golden Kingdom (Mahdad Sho-Tan'Maat Ma'Azari)
        "The Golden Foothills": "AZR", "The Iron Foothills": "AZR", "The Bronze Foothils": "AZR",
        "Eastern Karksm": "AZR", "Western Karksm": "AZR",
        // Bhaxnmrechtem & Zainddia (NO Jarenam Empire yet!)
        "Zainddia": "ZAI", "Northern Bhaxnmrechtem": "ZAI", "Central Bhaxnmrechtem": "ZAI", "Southern Bhaxnmrechtem": "ZAI",
        // Zerywani Hordes across the eastern plains
        "Ponoramia": "ZER", "Dochry": "ZER", "Lechia": "ZER", "Eqalugaargaamiut": "ZER",
        "Polnebowie": "ZER", "Dolny": "ZER", "Mizhykraina": "ZER", "Zarusshovia": "ZER", "Russhovia": "ZER",
        // Dwarven & Elven ancient realms
        "The Dwarven Grandlands": "DWG", "Green Valley": "SRG", "World's Lungs Forest": "WLF",
        // Ular-Pria Imperium across Austropetolia before the Collapse
        "Austropetolian Archipelago": "ULA", "Southern Austropetolian Isles": "ULA", "Northern Austropetolian Isles": "ULA",
        // Orcs, Hobgoblins, Dragkhans
        "Rendun": "ORC", "Balaria Remun": "ORC",
        "Dragon Pass": "HOB", "The Dragonlands": "DRK", "Kainaxarthos": "DRK",
        // Arteon & Horteon before High Elven slaver colonies
        "Northern Arteon": "ART", "Mtslasria": "ART", "Agadzewgmen": "ART", "Nalasahilnava": "ART", "Southern Isles": "ART",
        "Nova Atheus": "HEL", "Cymevia": "HEL",
        // Northern Luxterra (Norrfalians before the Drow emergence & Order of Yvius Balthazar)
        "Balthazaria": "NOR", "Deep Rift Valley": "NOR", "Norrfalian Highlands": "NOR",
        // Inner Passage before Razani/Nazani split
        "Inner Passage Enclaves": "ILL",
        // Werhenlanders, Celtica, Illorians
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER", "Werhenssia": "WER",
        "Rohenoa": "CEL", "Rohevia": "CEL", "Celtica": "CEL", "Northern Celtica": "CEL",
        "Northern Vetalia": "CEL", "Central Vetalia": "CEL", "Western Vetalia": "CEL",
        "Pror-Marrenica": "ILL", "Ar-Marrenica": "ILL", "Yr-Marrenica": "ILL", "Ur-Marrenica": "ILL",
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
        // Zanis unites Eagelia, Ytalia, Baetep, Azar, Wegalia, Intermarenica & Bhaxnmrechtem before his death in 97 LC
        "Eagelia": "ZAN", "Adanvem": "ZAN", "Shawuante": "ZAN", "Cyamaza": "ZAN", "Enente": "ZAN", "Ytalia": "ZAN",
        "Lower Baetep": "ZAN", "Usire Baetep": "ZAN", "Upper Baetep": "DUN",
        "The Iron Foothills": "ZAN", "The Bronze Foothils": "ZAN", "The Golden Foothills": "ZAN",
        "North Wegalia": "ZAN", "Central Wegalia": "ZAN", "South Wegalia": "ZAN",
        "Pror-Marrenica": "ZAN", "Ar-Marrenica": "ZAN", "Yr-Marrenica": "ZAN", "Ur-Marrenica": "ZAN",
        "Northern Bhaxnmrechtem": "ZAN", "Central Bhaxnmrechtem": "ZAN", "Southern Bhaxnmrechtem": "ZAN"
      }
    },
    {
      year: 95,
      title: "High Elven Slaver Fleets & Dragkhan Migrations",
      inherit: true,
      map: {
        // 95 LC: High Elven Slaver Fleets establish colonies in Arteon & Western Isles
        "Northern Arteon": "HEL", "Mtslasria": "HEL", "Southern Isles": "HEL",
        // Dragkhans settle & first Great Qhagan unites The Dragonlands
        "The Dragonlands": "QHG", "Kainaxarthos": "QHG",
        // Zerywani Hordes divide among the descendants of the Three Brothers (Zehi, Lechi, Rossovi)
        "Dochry": "ZEC", "Polnebowie": "ZEC", "Dolny": "ZEC", "Eqalugaargaamiut": "ZEC",
        "Lechia": "LEC", "Ponoramia": "LEC",
        "Mizhykraina": "ROS", "Zarusshovia": "ROS", "Russhovia": "ROS"
      }
    },
    {
      year: 353,
      title: "Reunification After the War of the Three Emperors",
      inherit: true,
      map: {
        // Zani western borders consolidated after Ancordica and Cyrogley Zani's reforms
        "Old Frontlines": "ZAN", "Gelica": "ZAN", "Celtica": "ZAN", "Northern Celtica": "ZAN",
        "Rohenoa": "ZAN", "Rohevia": "ZAN",
        "Northern Horteon": "HEL",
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
        "Inner Passage Enclaves": "ZAN"
      }
    },
    {
      year: 669,
      title: "Eve of the Great Collapse",
      inherit: true,
      map: {
        "Eastern Karksm": "ZAN", "Western Karksm": "ZAN",
        "Zainddia": "ZAN", "Marshlands": "ZAN"
      }
    },
    {
      year: 690,
      title: "The Razani–Nazani Split",
      inherit: true,
      map: {
        // Western continent -> Nazani Empire (born ONLY after the 670 LC Collapse & 690 LC Split!)
        "North Wegalia": "NAZ", "Central Wegalia": "NAZ", "South Wegalia": "NAZ",
        "Old Frontlines": "NAZ", "Gelica": "NAZ", "Borderlands": "NAZ",
        "Celtica": "NAZ", "Northern Celtica": "NAZ",
        "Marshlands": "BRD", "Green Valley": "GOB", "Dragon Pass": "GOB",
        // Eastern continent -> Razani Empire
        "Eagelia": "RAZ", "Adanvem": "RAZ", "Shawuante": "RAZ", "Cyamaza": "RAZ", "Enente": "RAZ", "Ytalia": "RAZ",
        "Pror-Marrenica": "RAZ", "Ar-Marrenica": "RAZ", "Yr-Marrenica": "RAZ", "Ur-Marrenica": "RAZ",
        "Lower Baetep": "RAZ", "Usire Baetep": "RAZ", "Upper Baetep": "DUN",
        "Northern Bhaxnmrechtem": "RAZ", "Central Bhaxnmrechtem": "RAZ", "Southern Bhaxnmrechtem": "RAZ",
        "The Golden Foothills": "AZR", "The Iron Foothills": "AZR", "The Bronze Foothils": "AZR",
        "Eastern Karksm": "AZR", "Western Karksm": "AZR",
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER",
        // Ular-Pria shattered by the Great Collapse tsunamis; Drow emerge from the Deep Rift
        "Austropetolian Archipelago": null, "Southern Austropetolian Isles": null, "Northern Austropetolian Isles": null,
        "Rendun": null, "Balaria Remun": null,
        "Southern Isles": null, "Inner Passage Enclaves": null,
        "Deep Rift Valley": "DRW", "Norrfalian Highlands": "DRW",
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
        "Nova Atheus": "ATH", "Cymevia": "ATH", "Northern Horteon": null,
        "The Dwarven Grandlands": null, "World's Lungs Forest": null,
        "Northern Werhen": null, "Central Werhen": null, "Eastern Werhen": null, "Werhenssia": null,
        "Deep Rift Valley": null, "Norrfalian Highlands": null,
        "Rohenoa": null, "Rohevia": null, "Zainddia": null,
        // Zerywani plains begin fragmenting into regional clans
        "Ponoramia": null, "Eqalugaargaamiut": null, "Russhovia": null
      }
    },
    {
      year: 795,
      title: "Founding of the Order of Yvius Balthazar",
      inherit: true,
      map: {
        // 795 LC: Yvius Balthazar founds the Order in Balthazaria
        "Balthazaria": null
      }
    },
    {
      year: 850,
      title: "Soventeir & the Successor Kingdoms",
      inherit: true,
      map: {
        "Northern Vetalia": null, "Central Vetalia": null,
        "Celtica": null, "Northern Celtica": null, "Gelica": null,
        "The Iron Foothills": null, "The Bronze Foothils": null, "Eastern Karksm": null, "Western Karksm": null,
        "Dragon Pass": null, "Green Valley": null, "Borderlands": null, "Marshlands": null,
        "Northern Bhaxnmrechtem": null, "Central Bhaxnmrechtem": null, "Southern Bhaxnmrechtem": null,
        "The Dragonlands": "SOV", "Kainaxarthos": "SOV",
        // Remaining Zerywani realms settle into their modern 1000 LC borders
        "Dochry": null, "Polnebowie": null, "Dolny": null,
        "Lechia": null, "Mizhykraina": null, "Zarusshovia": null,
        // New World isles fragment toward modern realms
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
        "Nova Atheus": null, "Cymevia": null
      }
    },
    {
      year: 912,
      title: "Illorian Independence",
      inherit: true,
      map: {
        "Pror-Marrenica": null, "Ar-Marrenica": null,
        "Yr-Marrenica": null, "Ur-Marrenica": null,
        "The Dragonlands": null, "Kainaxarthos": null
      }
    },
    {
      year: 970,
      title: "Eve of the Modern Era",
      inherit: true,
      map: {
        "North Wegalia": null, "South Wegalia": null,
        "Shawuante": null, "Adanvem": null,
        "Southern Gurin": null, "Southern Dawostir": null, "Wiishmshoo": null
      }
    }
  ]
};
