/**
 * nodes.js — Definición de todos los nodos del grafo de Los Santos
 *
 * Cada nodo representa una intersección o punto de interés (POI).
 * Las coordenadas (x, y) están normalizadas en [0, 1] relativas al
 * tamaño del mapa (1920 × 1200 px).
 *
 * Tipos:
 *   inter   → intersección de calles
 *   ammu    → Ammu-Nation (armería)
 *   customs → Los Santos Customs
 *   safe    → Safehouse / propiedad
 *   club    → Club nocturno / Vanilla Unicorn
 *   kino    → Cine / entretenimiento
 *   salon   → Peluquería / ropa
 *   garage  → Taller mecánico
 *   simeon  → Misiones de Simeon
 *   cable   → Seilbahn / teleférico
 *   carwash → Autolavado
 */

const NODES = [
  // ── NORTE: Rockford Hills ──────────────────────────────────
  { id:  0, name: "Rockford Hills Norte",      x: 0.443, y: 0.185, type: "inter"   },
  { id:  1, name: "Peluquería Rockford",        x: 0.455, y: 0.237, type: "salon"   },
  { id:  2, name: "Burton / Rockford Dr",      x: 0.470, y: 0.258, type: "inter"   },

  // ── ALTA STREET (E–O) ─────────────────────────────────────
  { id:  3, name: "Alta / Hawick",             x: 0.510, y: 0.273, type: "inter"   },
  { id:  4, name: "Vinewood Blvd / Alta",      x: 0.548, y: 0.284, type: "inter"   },
  { id:  5, name: "Safehouse Alta",            x: 0.562, y: 0.300, type: "safe"    },
  { id:  6, name: "East Vinewood",             x: 0.595, y: 0.310, type: "inter"   },
  { id:  7, name: "Seilbahn (Teleférico)",     x: 0.608, y: 0.268, type: "cable"   },

  // ── LITTLE SEOUL ──────────────────────────────────────────
  { id:  8, name: "Little Seoul Norte",        x: 0.395, y: 0.318, type: "inter"   },
  { id:  9, name: "LS Customs Burton",         x: 0.462, y: 0.315, type: "customs" },
  { id: 10, name: "Little Seoul Centro",       x: 0.387, y: 0.378, type: "inter"   },
  { id: 11, name: "Ammu-Nation L.Seoul",       x: 0.376, y: 0.413, type: "ammu"    },
  { id: 12, name: "Car Wash L.Seoul",          x: 0.388, y: 0.440, type: "carwash" },

  // ── HAWICK AVE (N–S) ──────────────────────────────────────
  { id: 13, name: "Hawick / Adam's Apple",     x: 0.511, y: 0.327, type: "inter"   },
  { id: 14, name: "Ammu-Nation Hawick",        x: 0.512, y: 0.352, type: "ammu"    },
  { id: 15, name: "Kino Alta",                 x: 0.540, y: 0.322, type: "kino"    },
  { id: 16, name: "Pillbox Hill",              x: 0.514, y: 0.388, type: "inter"   },

  // ── MIRROR PARK / LA MESA (Este) ──────────────────────────
  { id: 17, name: "Mirror Park Blvd",          x: 0.572, y: 0.358, type: "inter"   },
  { id: 18, name: "La Mesa Norte",             x: 0.630, y: 0.388, type: "inter"   },
  { id: 19, name: "LS Customs La Mesa",        x: 0.646, y: 0.450, type: "customs" },
  { id: 20, name: "Beeker's Garage",           x: 0.578, y: 0.432, type: "garage"  },

  // ── OLYMPIC FREEWAY (E–O) ─────────────────────────────────
  { id: 21, name: "Olympic / Vespucci",        x: 0.265, y: 0.503, type: "inter"   },
  { id: 22, name: "Olympic / L.Seoul W",       x: 0.323, y: 0.487, type: "inter"   },
  { id: 23, name: "Olympic / L.Seoul E",       x: 0.378, y: 0.466, type: "inter"   },
  { id: 24, name: "Maze Bank Arena",           x: 0.417, y: 0.456, type: "inter"   },
  { id: 25, name: "Olympic / Elgin",           x: 0.466, y: 0.450, type: "inter"   },
  { id: 26, name: "Olympic / Hawick",          x: 0.514, y: 0.445, type: "inter"   },
  { id: 27, name: "Simeon (Elgin / Olympic)",  x: 0.495, y: 0.460, type: "simeon"  },
  { id: 28, name: "Olympic / Mirror Park",     x: 0.563, y: 0.440, type: "inter"   },
  { id: 29, name: "Olympic / La Mesa",         x: 0.635, y: 0.452, type: "inter"   },

  // ── ROUTE 1 / COSTA OESTE (N–S) ───────────────────────────
  { id: 30, name: "Route 1 Centro",            x: 0.250, y: 0.410, type: "inter"   },
  { id: 31, name: "Del Perro Heights",         x: 0.252, y: 0.452, type: "inter"   },
  { id: 32, name: "Vespucci Beach",            x: 0.252, y: 0.500, type: "inter"   },
  { id: 33, name: "Del Perro Freeway",         x: 0.320, y: 0.478, type: "inter"   },

  // ── STRAWBERRY / ELGIN AVE (N–S) ─────────────────────────
  { id: 34, name: "Strawberry Ave Norte",      x: 0.462, y: 0.508, type: "inter"   },
  { id: 35, name: "Vanilla Unicorn",           x: 0.474, y: 0.552, type: "club"    },
  { id: 36, name: "Strawberry S / Forum Dr",  x: 0.454, y: 0.597, type: "inter"   },

  // ── SUR LS / DAVIS ────────────────────────────────────────
  { id: 37, name: "Chamberlain Hills",         x: 0.460, y: 0.636, type: "inter"   },
  { id: 38, name: "Davis Ave",                 x: 0.465, y: 0.670, type: "inter"   },

  // ── CYPRESS FLATS / LA MESA SUR ───────────────────────────
  { id: 39, name: "Cypress Flats Norte",       x: 0.633, y: 0.510, type: "inter"   },
  { id: 40, name: "Cypress Flats Sur",         x: 0.628, y: 0.598, type: "inter"   },
  { id: 41, name: "La Mesa Sur",               x: 0.632, y: 0.648, type: "inter"   },

  // ── LSIA ──────────────────────────────────────────────────
  { id: 42, name: "LSIA Pistas Norte",         x: 0.388, y: 0.697, type: "inter"   },
  { id: 43, name: "LSIA Terminal",             x: 0.468, y: 0.748, type: "inter"   },
  { id: 44, name: "LSIA Este",                 x: 0.540, y: 0.718, type: "inter"   },

  // ── PUERTO / HARBOR ───────────────────────────────────────
  { id: 45, name: "Terminal / Puerto",         x: 0.578, y: 0.793, type: "inter"   },
  { id: 46, name: "Elysian Island",            x: 0.660, y: 0.777, type: "inter"   },

  // ── SAFEHOUSE / EXTRAS ────────────────────────────────────
  { id: 47, name: "Safehouse Strawberry",      x: 0.438, y: 0.537, type: "safe"    },
  { id: 48, name: "Pillbox / Forum Norte",     x: 0.505, y: 0.408, type: "inter"   },

  // ── MULHOLLAND / PACIFIC BLUFFS (ruta oeste) ─────────────
  { id: 49, name: "Mulholland Dr",             x: 0.375, y: 0.213, type: "inter"   },
  { id: 50, name: "Pacific Bluffs",            x: 0.275, y: 0.298, type: "inter"   },
];