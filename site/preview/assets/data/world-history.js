/* Historical border reconstructions for World-Map "Through the ages" (1-999 LC).
 * Maps verified Old World region names (from world-map.js D.regions) to historical realms.
 * Regions omitted or set to null automatically display their canonical 1000 LC realms,
 * so empires progressively grow and fragment smoothly into the 1000 LC map with zero pop-in.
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
    DRK: ["Dragkhanic Hordes", [158, 62, 44], "Dragkhan"],
    HOB: ["Hobgoblin Tribes", [138, 92, 48], "Hobgoblin"],
    GOB: ["Goblin Raiders", [112, 128, 52], "Goblin"],
    ORC: ["Orcish Clans", [84, 104, 58], "Orc"],
    ART: ["Arteonian Kingdoms", [142, 82, 74], "Arteon"],
    WER: ["Werhenlander Realms", [118, 86, 134], "Werhenlanders"],
    ZAI: ["Zainudian Cities", [198, 128, 64], "Zainudian-World"],
    CEL: ["Celtican Realms", [78, 138, 92], "Human"]
  },
  eras: [
    {
      year: 1,
      title: "Dawn of the Luxterran Calendar",
      map: {
        // Eagelian Kingdom (Sumun the Great) in central Luxterra
        "Eagelia": "EAG", "Adanvem": "EAG", "Shawuante": "EAG", "Cyamaza": "EAG", "Enente": "EAG",
        // Old Kingdom of Baetep
        "Lower Baetep": "BAE", "Upper Baetep": "BAE", "Usire Baetep": "BAE",
        // Azari Golden Kingdom
        "The Golden Foothills": "AZR", "The Iron Foothills": "AZR", "The Bronze Foothils": "AZR",
        "Eastern Karksm": "AZR", "Western Karksm": "AZR",
        // Dwarven & Elven ancient realms
        "The Dwarven Grandlands": "DWG", "Green Valley": "SRG", "World's Lungs Forest": "WLF",
        // Ular-Pria Imperium across Austropetolia before the Collapse
        "Austropetolian Archipelago": "ULA", "Southern Austropetolian Isles": "ULA", "Northern Austropetolian Isles": "ULA",
        // Orcs, Hobgoblins, Dragkhans, Borderlanders
        "Rendun": "ORC", "Balaria Remun": "ORC",
        "Dragon Pass": "HOB", "The Dragonlands": "DRK", "Kainaxarthos": "DRK",
        "Borderlands": "BRD", "Marshlands": "BRD",
        // Arteon & Horteon before High Elven expansion
        "Northern Arteon": "ART", "Mtslasria": "ART", "Agadzewgmen": "ART", "Nalasahilnava": "ART",
        "Nova Atheus": "HEL", "Cymevia": "HEL",
        // Werhenlanders, Celtica, Illorians, Zainudians
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER", "Werhenssia": "WER",
        "Rohenoa": "CEL", "Rohevia": "CEL", "Celtica": "CEL", "Northern Celtica": "CEL",
        "Pror-Marrenica": "ILL", "Ar-Marrenica": "ILL", "Yr-Marrenica": "ILL", "Ur-Marrenica": "ILL",
        "Zainddia": "ZAI", "Northern Bhaxnmrechtem": "ZAI", "Central Bhaxnmrechtem": "ZAI"
      }
    },
    {
      year: 200,
      title: "Rise of the Zani Empire",
      inherit: true,
      map: {
        // Zanis unites Eagelia and pushes into Marenica & Ytalia
        "Eagelia": "ZAN", "Adanvem": "ZAN", "Shawuante": "ZAN", "Cyamaza": "ZAN", "Enente": "ZAN", "Ytalia": "ZAN",
        "Pror-Marrenica": "ZAN", "Ar-Marrenica": "ZAN",
        "North Wegalia": "ZAN", "Central Wegalia": "ZAN", "South Wegalia": "ZAN",
        "Northern Arteon": "HEL", "Mtslasria": "HEL"
      }
    },
    {
      year: 400,
      title: "Zanic Expansion",
      inherit: true,
      map: {
        "Yr-Marrenica": "ZAN", "Ur-Marrenica": "ZAN",
        "Lower Baetep": "ZAN", "Usire Baetep": "ZAN", "Upper Baetep": "DUN",
        "Old Frontlines": "ZAN", "Gelica": "ZAN",
        "Celtica": "ZAN", "Northern Celtica": "ZAN", "Rohenoa": "ZAN", "Rohevia": "ZAN",
        "The Iron Foothills": "ZAN", "The Bronze Foothils": "ZAN",
        "Northern Horteon": "HEL"
      }
    },
    {
      year: 578,
      title: "Aralans & the Zanic Peak",
      inherit: true,
      map: {
        "Rohevia": "ARL", "Rohenoa": "ROH",
        "Borderlands": "ZAN", "Northern Vetalia": "ZAN", "Central Vetalia": "ZAN", "Western Vetalia": "ZAN",
        "Northern Bhaxnmrechtem": "ZAN", "Central Bhaxnmrechtem": "ZAN", "Southern Bhaxnmrechtem": "ZAN",
        "Northern Werhen": "ZAN", "Central Werhen": "ZAN", "Eastern Werhen": "ZAN"
      }
    },
    {
      year: 669,
      title: "Eve of the Great Collapse",
      inherit: true,
      map: {
        "The Golden Foothills": "ZAN", "Eastern Karksm": "ZAN", "Western Karksm": "ZAN",
        "Zainddia": "ZAN", "Marshlands": "ZAN"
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
        "Marshlands": "BRD", "Green Valley": "GOB", "Dragon Pass": "GOB",
        // Eastern continent -> Razani Empire
        "Eagelia": "RAZ", "Adanvem": "RAZ", "Shawuante": "RAZ", "Cyamaza": "RAZ", "Enente": "RAZ", "Ytalia": "RAZ",
        "Pror-Marrenica": "RAZ", "Ar-Marrenica": "RAZ", "Yr-Marrenica": "RAZ", "Ur-Marrenica": "RAZ",
        "Lower Baetep": "RAZ", "Usire Baetep": "RAZ", "Upper Baetep": "DUN",
        "Northern Bhaxnmrechtem": "RAZ", "Central Bhaxnmrechtem": "RAZ", "Southern Bhaxnmrechtem": "RAZ",
        "The Golden Foothills": "AZR", "The Iron Foothills": "AZR", "The Bronze Foothils": "AZR",
        "Eastern Karksm": "AZR", "Western Karksm": "AZR",
        "Northern Werhen": "WER", "Central Werhen": "WER", "Eastern Werhen": "WER",
        // Ular-Pria shattered by the Great Collapse -> settles into Austropetolian realms
        "Austropetolian Archipelago": null, "Southern Austropetolian Isles": null, "Northern Austropetolian Isles": null,
        "Rendun": null, "Balaria Remun": null
      }
    },
    {
      year: 750,
      title: "Post-Collapse Fragmentation",
      inherit: true,
      map: {
        // Half-elves & outer frontiers break away into 1000 LC realms
        "Northern Vetalia": "RSH", "Central Vetalia": "RSH", "Western Vetalia": null,
        "Northern Arteon": null, "Mtslasria": null, "Agadzewgmen": null, "Nalasahilnava": null,
        "Nova Atheus": "ATH", "Cymevia": "ATH", "Northern Horteon": null,
        "The Dwarven Grandlands": null, "World's Lungs Forest": null,
        "Northern Werhen": null, "Central Werhen": null, "Eastern Werhen": null, "Werhenssia": null,
        "Rohenoa": null, "Rohevia": null, "Zainddia": null
      }
    },
    {
      year: 850,
      title: "Rise of the Successor Kingdoms",
      inherit: true,
      map: {
        "Northern Vetalia": null, "Central Vetalia": null,
        "Celtica": null, "Northern Celtica": null, "Gelica": null,
        "The Iron Foothills": null, "The Bronze Foothils": null, "Eastern Karksm": null, "Western Karksm": null,
        "Dragon Pass": null, "Green Valley": null, "Borderlands": null, "Marshlands": null,
        "Northern Bhaxnmrechtem": null, "Southern Bhaxnmrechtem": null, "Central Bhaxnmrechtem": null,
        "The Dragonlands": "SOV", "Kainaxarthos": "SOV"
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
        "Shawuante": null, "Adanvem": null
      }
    }
  ]
};
