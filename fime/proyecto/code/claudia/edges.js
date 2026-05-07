/**
 * edges.js — Aristas del grafo de calles de Los Santos
 *
 * Cada arista es [idA, idB].
 * El peso (distancia) se calcula automáticamente en graph.js
 * usando la distancia euclidiana escalada entre los dos nodos.
 *
 * Las aristas siguen tramos de calles reales del mapa:
 *   - No cruzan manzanas ni edificios
 *   - Cada segmento corresponde a un tramo de calle visible
 *
 * Corredores principales:
 *   · Alta Street       (E–O, norte)
 *   · Hawick Ave        (N–S, centro)
 *   · Olympic Freeway   (E–O, centro-sur)
 *   · Route 1           (N–S, costa oeste)
 *   · Elgin Ave         (N–S, Strawberry)
 *   · Mulholland Dr     (NE–SO, acceso oeste)
 */

const RAW_EDGES = [
  // ── Rockford Hills N–S ──────────────────────────────────
  [0, 1],   // Rockford Norte → Peluquería
  [1, 2],   // Peluquería → Burton / Rockford Dr

  // ── Mulholland / Pacific Bluffs (ruta Rockford → Route 1) ─
  [0, 49],  // Rockford Norte → Mulholland Dr
  [49, 50], // Mulholland → Pacific Bluffs
  [50, 30], // Pacific Bluffs → Route 1 Centro
  [49, 8],  // Mulholland → Little Seoul Norte (diagonal SE)

  // ── Alta Street (E–O) ────────────────────────────────────
  [2, 3],   // Burton → Alta / Hawick
  [3, 4],   // Alta / Hawick → Vinewood Blvd
  [4, 5],   // Vinewood → Safehouse Alta
  [5, 6],   // Safehouse → East Vinewood
  [4, 7],   // Vinewood → Teleférico (ramal norte)
  [6, 7],   // East Vinewood → Teleférico

  // ── Hawick Ave (N–S) ─────────────────────────────────────
  [2, 9],   // Burton → LS Customs Burton
  [9, 13],  // LS Customs → Hawick / Adam's Apple
  [13, 14], // Hawick → Ammu-Nation Hawick
  [14, 16], // Ammu → Pillbox Hill

  // ── Adam's Apple (E–O, transversal central) ───────────────
  [3, 13],  // Alta/Hawick → Hawick/Adam's Apple
  [3, 9],   // Alta → LS Customs (corte)
  [9, 15],  // LS Customs → Kino Alta
  [13, 15], // Hawick → Kino Alta
  [15, 17], // Kino → Mirror Park Blvd

  // ── Little Seoul (N–S) ───────────────────────────────────
  [8, 10],  // LS Norte → LS Centro
  [10, 11], // LS Centro → Ammu-Nation LS
  [11, 12], // Ammu → Car Wash
  [8, 9],   // LS Norte → LS Customs (E–O)
  [10, 9],  // LS Centro → LS Customs (cruce)
  [12, 11], // Car Wash ↔ Ammu (bidireccional corto)
  [12, 23], // Car Wash → Olympic / LS Este

  // ── Mirror Park / La Mesa (este) ─────────────────────────
  [6, 17],  // East Vinewood → Mirror Park Blvd
  [17, 20], // Mirror Park → Beeker's Garage
  [20, 28], // Beeker's → Olympic / Mirror Park
  [6, 18],  // East Vinewood → La Mesa Norte
  [17, 18], // Mirror Park → La Mesa Norte
  [18, 19], // La Mesa Norte → LS Customs La Mesa
  [19, 29], // LS Customs → Olympic / La Mesa
  [16, 17], // Pillbox → Mirror Park (calle transversal)

  // ── Pillbox Hill / Forum Norte ────────────────────────────
  [16, 48], // Pillbox → Forum Norte
  [48, 26], // Forum Norte → Olympic / Hawick
  [16, 26], // Pillbox → Olympic (directo por Hawick)
  [48, 27], // Forum Norte → Simeon

  // ── Olympic Freeway (E–O principal) ──────────────────────
  [21, 22], // Vespucci → LS W
  [22, 33], // LS W → Del Perro Frwy
  [33, 23], // Del Perro → LS Este
  [23, 24], // LS Este → Maze Bank Arena
  [24, 25], // Maze Bank → Olympic/Elgin
  [25, 27], // Elgin → Simeon
  [27, 26], // Simeon → Olympic/Hawick
  [26, 28], // Hawick → Mirror Park
  [28, 29], // Mirror Park → La Mesa
  [29, 19], // La Mesa → LS Customs La Mesa

  // ── Route 1 / Costa Oeste (N–S) ──────────────────────────
  [50, 30], // Pacific Bluffs → Route 1 Centro
  [30, 31], // Route 1 Centro → Del Perro Heights
  [31, 32], // Del Perro → Vespucci Beach
  [32, 21], // Vespucci → Olympic/Vespucci
  [31, 33], // Del Perro Heights → Del Perro Freeway (diagonal)
  [32, 22], // Vespucci → Olympic LS W
  [33, 22], // Del Perro Frwy → Olympic LS W

  // ── Strawberry / Elgin Ave (N–S) ─────────────────────────
  [25, 34], // Olympic/Elgin → Strawberry Norte
  [24, 34], // Maze Bank → Strawberry Norte
  [26, 34], // Olympic/Hawick → Strawberry (cruce)
  [34, 47], // Strawberry Norte → Safehouse
  [47, 35], // Safehouse → Vanilla Unicorn
  [35, 36], // Vanilla Unicorn → Strawberry S / Forum
  [36, 37], // Forum → Chamberlain Hills
  [37, 38], // Chamberlain → Davis Ave

  // ── Cypress Flats (N–S este) ─────────────────────────────
  [29, 39], // Olympic/La Mesa → Cypress Flats Norte
  [39, 40], // Cypress Norte → Cypress Sur
  [40, 41], // Cypress Sur → La Mesa Sur

  // ── LSIA y accesos sur ────────────────────────────────────
  [38, 42], // Davis → LSIA Pistas Norte
  [38, 43], // Davis → LSIA Terminal (acceso directo)
  [42, 43], // LSIA Pistas → Terminal
  [43, 44], // Terminal → LSIA Este
  [44, 45], // LSIA Este → Puerto
  [45, 46], // Puerto → Elysian Island
  [41, 44], // La Mesa Sur → LSIA Este
  [41, 46], // La Mesa Sur → Elysian Island
  [40, 44], // Cypress Sur → LSIA Este

  // ── Conexiones adicionales ────────────────────────────────
  [12, 24], // Car Wash → Maze Bank (N–S sur LS)
  [27, 25], // Simeon ↔ Olympic/Elgin (short loop)
];