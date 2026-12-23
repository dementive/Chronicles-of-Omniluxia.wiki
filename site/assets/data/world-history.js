/* Historical border reconstructions for World-Map "Through the ages" (1-999 LC).
 * Maps existing map region names (from world-map.js D.regions) to lore-plausible realms.
 * At 1000 LC, map.js automatically settles back to the canonical mod starting borders.
 */
window.OMNI_HISTORY = {
  realms: {
    EAG: ["Eagelian Kingdom", [204, 158, 72], "Eagelian-Kingdom"],
    ZAN: ["Zani Empire", [176, 48, 52], "Zani-Empire"],
    RAZ: ["Razani Empire", [188, 76, 56], "Razani-Empire"],
    NAZ: ["Nazani Empire", [128, 44, 92], "Nazani-Empire"],
    SOV: ["Soventeir Empire", [58, 128, 148], "Soventeir-Empire"],
    BAE: ["Old Kingdom of Baetep", [214, 182, 92], "Baetepian"],
    DUN: ["Old Kingdom of Dune", [196, 152, 68], "Kingdom-of-Dune"],
    AZR: ["Azari Golden Kingdom", [224, 188, 58], "Azar"],
    KAF: ["Kaffira & Dunydurceg", [156, 98, 58], "Zani-Empire"],
    ULA: ["Ular-Pria Imperium", [46, 134, 98], "Ular-Pria"],
    SRG: ["Kingdom of Srrorum", [148, 162, 178], "Kingdom-of-Srrorum"],
    DWG: ["Dwarven Grandlands", [122, 136, 152], "Dwarven-Grandlands"],
    COP: ["Copper Dwarves", [178, 108, 62], "Copper-Dwarf"],
    WLF: ["Waldonian Forest Elves", [64, 126, 72], "Forest-Elf"],
    HEL: ["High Elven Realms", [212, 218, 232], "High-Elf"],
    ATH: ["Atheus Dominion", [182, 198, 224], "Atheus-Dominion"],
    ALS: ["Alu-saria", [132, 184, 168], "Alu-saria"],
    RSH: ["Rishildiar Confederation", [98, 158, 118], "Half-Elf"],
    ILL: ["Illorian Free Cities", [64, 148, 188], "Illorians"],
    ARL: ["Aralans", [144, 72, 68], "Aralans"],
    ROH: ["Rohenoan Kingdoms", [76, 104, 164], "Rohenoa-and-Rohevia"],
    BRD: ["Borderlander Tribes", [92, 116, 76], "Borderlands"],
    DRK: ["Dragkhanic Hordes", [158, 62, 44], "Dragkhan"],
    HOB: ["Hobgoblin Tribes", [138, 92, 48], "Hobgoblin"],
    GOB: ["Goblin Raiders", [112, 128, 52], "Goblin"],
    ORC: ["Orcish Realms", [84, 104, 58], "Orc"],
    POL: ["Polarian Gnomes", [136, 182, 208], "Gnome"],
    ART: ["Arteonian Kingdoms", [142, 82, 74], "Arteon"],
    EPT: ["Eptelonian Tribes", [96, 134, 116], "Eptelon"],
    HOR: ["Horteonian Peoples", [104, 148, 168], "Horteon"],
    WER: ["Werhenlander Realms", [118, 86, 134], "Werhenlanders"],
    ZER: ["Zerywani Steppe Clans", [176, 134, 78], "Zerywani"],
    DRW: ["Drow Incursions", [74, 48, 96], "Drow"],
    ZAI: ["Zainudian Cities", [198, 128, 64], "Zainudian-World"],
    CEL: ["Celtican Realms", [78, 138, 92], "Human"],
    KIN: ["Kinones of the Valley", [156, 178, 112], "Kinones"],
    AUS: ["Austropetolian Peoples", [74, 148, 124], "Austropetolia"],
    PHN: ["Phanician Harbors", [146, 86, 118], "Phanicia-Kingdom"]
  },
  eras: [
    {
      year: 1,
      title: "Dawn of the Luxterran Calendar",
      map: {
        "Eagelia": "EAG", "North Wegalia": "EAG", "Central Wegalia": "EAG", "South Wegalia": "EAG",
        "Lower Baetep": "BAE", "Upper Baetep": "BAE", "Usire Baetep": "BAE",
        "The Golden Foothills": "AZR", "The Iron Foothills": "AZR", "The Bronze Foothils": "AZR",
        "The Dwarven Grandlands": "DWG", "Green Valley": "SRG", "Eastern Skyreach Foothills": "COP", "Western Skyreach Foothills": "COP",
        "The Skyreach Passages": "COP", "The Skyreach Steppes": "COP",
        "World's Lungs Forest": "WLF", "Peaceful Valley": "KIN",
        "Austropetolian Archipelago": "ULA", "Southern Austropetolian Isles": "ULA", "Northern Austropetolian Isles": "ULA",
        "Central Omniluxian Isles": "ULA", "Ashkarun Isles": "ULA",
        "Rendun": "ORC", "Balaria Remun": "ORC",
        "Dragon Pass": "HOB", "Dragon's Point": "DRK", "The Dragonlands": "DRK",
        "Borderlands": "BRD", "Marshlands": "BRD",
        "Polarian Lowlands": "POL", "North Ernorrfalie": "POL", "Central Ernorrfalie": "POL", "South Ernorrfalie": "POL",
        "Northern Arteon": "ART", "Drasillon": "ART", "Palentor": "ART", "Morvenlaith": "ART",
        "Northern Eptelon": "EPT", "Southern Eptelon": "EPT",
        "Northern Horteon": "HOR", "Nova Atheus": "HEL",
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER", "Werhenssia": "WER",
        "Western Dragon Steppes": "ZER", "Eastern Dragon Steppes": "ZER", "Gorislav": "ZER", "Radomir": "ZER", "Branislav": "ZER",
        "Rohenoa": "CEL", "Rohevia": "CEL", "Celtica": "CEL", "Northern Celtica": "CEL",
        "Northern Vetalia": "CEL", "Central Vetalia": "CEL", "Western Vetalia": "CEL",
        "Pror-Marrenica": "ILL", "Ar-Marrenica": "ILL", "Yr-Marrenica": "ILL", "Ur-Marrenica": "ILL",
        "Zainddia": "ZAI", "Northern Bhaxnmrechtem": "ZAI", "Central Bhaxnmrechtem": "ZAI", "Southern Bhaxnmrechtem": "ZAI"
      }
    },
    {
      year: 250,
      title: "Rise of the Zani Empire",
      inherit: true,
      map: {
        "Eagelia": "ZAN", "North Wegalia": "ZAN", "Central Wegalia": "ZAN", "South Wegalia": "ZAN",
        "Pror-Marrenica": "ZAN", "Ar-Marrenica": "ZAN", "Northern Vetalia": "ZAN", "Central Vetalia": "ZAN",
        "Northern Arteon": "HEL", "Palentor": "HEL", "Nova Atheus": "HEL",
        "Northern Flusenlands": "WER", "Central Flusenlands": "WER", "Southern Flusenlands": "WER",
        "Old Frontlines": "ZAN", "Gelica": "ZAN", "Ytalia": "ZAN"
      }
    },
    {
      year: 500,
      title: "Zanic Expansion & the Marenica",
      inherit: true,
      map: {
        "Yr-Marrenica": "ZAN", "Ur-Marrenica": "ZAN", "Western Vetalia": "ZAN",
        "Lower Baetep": "ZAN", "Usire Baetep": "ZAN",
        "Celtica": "ZAN", "Northern Celtica": "ZAN", "Rohenoa": "ZAN", "Rohevia": "ZAN",
        "The Iron Foothills": "ZAN", "The Bronze Foothils": "ZAN",
        "Northern Flusenlands": "ZAN", "Central Flusenlands": "ZAN", "Southern Flusenlands": "ZAN",
        "Northern Horteon": "HEL", "Drasillon": "ALS"
      }
    },
    {
      year: 578,
      title: "Aralan Mercenaries & Zanic Peak",
      inherit: true,
      map: {
        "Rohevia": "ARL", "Rohenoa": "ROH",
        "Northern Bhaxnmrechtem": "ZAN", "Central Bhaxnmrechtem": "ZAN",
        "Zainddia": "ZAN", "Gorislav": "ZAN", "Radomir": "ZAN", "Branislav": "ZAN",
        "Borderlands": "ZAN", "Northern Werhen": "ZAN", "Central Werhen": "ZAN", "Eastern Werhen": "ZAN"
      }
    },
    {
      year: 669,
      title: "Eve of the Great Collapse",
      inherit: true,
      map: {
        "Upper Baetep": "ZAN", "The Golden Foothills": "ZAN",
        "Deep Rift Valley": "DRW", "Norrfalian Highlands": "DRW",
        "Southern Arteon": "HEL", "Morvenlaith": "HEL",
        "Southern Bhaxnmrechtem": "ZAN", "Western Dragon Steppes": "ZAN", "Eastern Dragon Steppes": "ZAN"
      }
    },
    {
      year: 690,
      title: "The Razani–Nazani Split",
      inherit: true,
      map: {
        // Western continent -> Nazani Empire
        "Rohenoa": "NAZ", "Celtica": "NAZ", "Northern Celtica": "NAZ",
        "Borderlands": "NAZ", "Marshlands": "BRD",
        "Green Valley": "GOB", "Dragon Pass": "GOB",
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER", "Werhenssia": "WER",
        // Eastern continent -> Razani Empire
        "Eagelia": "RAZ", "North Wegalia": "RAZ", "Central Wegalia": "RAZ", "South Wegalia": "RAZ",
        "Pror-Marrenica": "RAZ", "Ar-Marrenica": "RAZ", "Yr-Marrenica": "RAZ", "Ur-Marrenica": "RAZ",
        "Northern Vetalia": "RAZ", "Central Vetalia": "RAZ", "Western Vetalia": "RAZ",
        "Northern Flusenlands": "RAZ", "Central Flusenlands": "RAZ", "Southern Flusenlands": "RAZ",
        "Old Frontlines": "RAZ", "Gelica": "RAZ", "Ytalia": "RAZ",
        "Lower Baetep": "RAZ", "Usire Baetep": "RAZ", "Upper Baetep": "DUN",
        "The Iron Foothills": "AZR", "The Bronze Foothills": "AZR", "The Golden Foothills": "AZR",
        "Northern Bhaxnmrechtem": "RAZ", "Central Bhaxnmrechtem": "RAZ", "Southern Bhaxnmrechtem": "RAZ",
        "Zainddia": "RAZ", "Gorislav": "RAZ", "Radomir": "RAZ", "Branislav": "RAZ",
        "Western Dragon Steppes": "ZER", "Eastern Dragon Steppes": "ZER",
        // Shattered Ular-Pria
        "Austropetolian Archipelago": "AUS", "Southern Austropetolian Isles": "AUS",
        "Northern Austropetolian Isles": "AUS", "Central Omniluxian Isles": "AUS", "Ashkarun Isles": "AUS"
      }
    },
    {
      year: 750,
      title: "Post-Collapse Fragmentation",
      inherit: true,
      map: {
        "Northern Vetalia": "RSH", "Central Vetalia": "RSH", "Western Vetalia": "RSH",
        "The Iron Foothills": "KAF", "The Golden Foothills": "AZR",
        "Dragon's Point": "DRK", "The Dragonlands": "DRK",
        "Eastern Dragon Steppes": "DRK", "Western Dragon Steppes": "DRK",
        "Rohenoa": "ROH", "Rohevia": "ARL",
        "Northern Arteon": "ART", "Palentor": "ART", "Drasillon": "ALS",
        "Nova Atheus": "ATH", "Northern Horteon": "ATH"
      }
    },
    {
      year: 902,
      title: "The Open Harbors Settlement",
      inherit: true,
      map: {
        "Dragon's Point": "SOV", "The Dragonlands": "SOV", "Celtica": "SOV",
        "Central Bhaxnmrechtem": "SOV", "Southern Bhaxnmrechtem": "SOV",
        "Ar-Marrenica": "ILL", "Pror-Marrenica": "ILL",
        "Yr-Marrenica": "RAZ", "Ur-Marrenica": "RAZ",
        "Dragon Pass": "HOB", "Green Valley": "SRG",
        "Borderlands": "BRD", "Marshlands": "BRD",
        "Zainddia": "ZAI", "Northern Bhaxnmrechtem": "ZAI"
      }
    },
    {
      year: 912,
      title: "Illorian Independence",
      inherit: true,
      map: {
        "Yr-Marrenica": "ILL", "Ur-Marrenica": "ILL",
        "Lower Baetep": "BAE", "Usire Baetep": "BAE", "Upper Baetep": "DUN",
        "Northern Flusenlands": "PHN", "Central Flusenlands": "PHN"
      }
    }
  ]
};
