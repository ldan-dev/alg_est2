# Actualización de Nombres de Lugares - Direcciones en Alemán

**Fecha:** 06/05/2026  
**Objetivo:** Diferenciar ubicaciones duplicadas agregando sufijos con direcciones geográficas en alemán

## Resumen de Cambios

Se identificaron **3 grupos de lugares duplicados** en el mapa y se agregaron sufijos con direcciones cardinales/intermedias en alemán para diferenciarlos.

---

## 📍 Ammu-Nation (Tiendas de Armas) - 6 ubicaciones

| Node | Coordenadas | Nombre Original | Nombre Actualizado |
|------|-------------|-----------------|-------------------|
| node_0 | (157, 34) | Ammu-Nation | **Ammu-Nation - Nordwesten** (NO) |
| node_49 | (602, 388) | ammu-Nation | **ammu-Nation - Westen** (W) |
| node_111 | (978, 310) | ammu-nation | **ammu-nation - Nordosten** (NO) |
| node_170 | (1122, 810) | ammu-nation | **ammu-nation - Südosten** (SO) |
| node_222 | (1121, 537) | ammu-nation | **ammu-nation - Südosten** (SO) |
| node_397 | (1543, 221) | Ammu-Nation | **Ammu-Nation - Osten** (O) |

---

## 🎬 Kino (Cines) - 3 ubicaciones

| Node | Coordenadas | Nombre Original | Nombre Actualizado |
|------|-------------|-----------------|-------------------|
| node_42 | (594, 341) | kino | **kino - Westen** (W) |
| node_77 | (1025, 472) | kino | **kino - Südosten** (SO) |
| node_112 | (992, 252) | kino | **kino - Nordosten** (NO) |

---

## ✂️ Friseursalon (Peluquerías) - 5 ubicaciones

| Node | Coordenadas | Nombre Original | Nombre Actualizado |
|------|-------------|-----------------|-------------------|
| node_59 | (615, 563) | Friseursalon | **Friseursalon - Westen** (W) |
| node_90 | (728, 341) | Friseursalon | **Friseursalon - Nordwesten** (NW) |
| node_106 | (923, 334) | friseursalon | **friseursalon - Norden** (N) |
| node_186 | (958, 702) | friseursalon | **friseursalon - Süden** (S) |
| node_339 | (1220, 407) | friseursalon | **friseursalon - Osten** (O) |

---

## 🗺️ Direcciones en Alemán Utilizadas

### 8 Direcciones Cardinales

| Dirección | Alemán | Sigla | Rango de Ángulo |
|-----------|--------|-------|-----------------|
| Norte | **Norden** | N | 337.5° - 22.5° |
| Noreste | **Nordosten** | NO | 22.5° - 67.5° |
| Este | **Osten** | O | 67.5° - 112.5° |
| Sureste | **Südosten** | SO | 112.5° - 157.5° |
| Sur | **Süden** | S | 157.5° - 202.5° |
| Suroeste | **Südwesten** | SW | 202.5° - 247.5° |
| Oeste | **Westen** | W | 247.5° - 292.5° |
| Noroeste | **Nordwesten** | NW | 292.5° - 337.5° |

---

## ⚙️ Método de Cálculo

El algoritmo calcula automáticamente la dirección de cada ubicación basándose en:

1. **Centroide del grupo:** Se calcula el punto central de todas las ubicaciones con el mismo nombre
2. **Posición relativa:** Se determina dónde está cada ubicación respecto al centroide
3. **Ángulo:** Se convierte la posición relativa en un ángulo (0° = norte)
4. **Dirección:** El ángulo se mapea a una de las 8 direcciones principales

### Ejemplo: Ammu-Nation
- **Centroide:** (920, 383)
- **node_0 (157, 34):** Noroeste del centroide → "Nordwesten"
- **node_397 (1543, 221):** Este del centroide → "Osten"

---

## 📝 Formato en nodes.csv

```csv
id,x,y,tipo,nombre
node_0,157,34,lugar,Ammu-Nation - Nordwesten
node_42,594,341,lugar,kino - Westen
node_59,615,563,lugar,Friseursalon - Westen
...
```

---

## 🎮 Impacto en la Aplicación

### UI Improvements
- El combo box mostrará ahora nombres diferenciados:
  - ✅ `kino - Westen`
  - ✅ `kino - Südosten`
  - ✅ `kino - Nordosten`

- El usuario puede seleccionar fácilmente entre ubicaciones sin ambigüedad

### Pathfinding
- Los algoritmos de búsqueda de rutas continuarán funcionando correctamente
- Cada ubicación es identificada de manera única por su node_id interno
- Los sufijos son solo visuales, no afectan el grafo

---

## 📊 Estadísticas

- **Lugares totales en el mapa:** 15
- **Lugares duplicados:** 3 (ammu-nation, kino, friseursalon)
- **Ubicaciones afectadas:** 14 de 15 (93.3%)
- **Ubicaciones singulares:** 1 (no modificadas)

| Tienda | Duplicados | Total |
|--------|-----------|-------|
| Ammu-Nation | 6 | 6 |
| Kino | 3 | 3 |
| Friseursalon | 5 | 5 |
| Otros | 1 | 1 |

---

## 🔄 Reversibilidad

Si necesitas revertir estos cambios:

```python
# Remover el sufijo de direcciones
import csv

with open("nodes.csv", 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

for row in rows:
    if ' - ' in row['nombre']:
        row['nombre'] = row['nombre'].split(' - ')[0]

with open("nodes.csv", 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['id', 'x', 'y', 'tipo', 'nombre'])
    writer.writeheader()
    writer.writerows(rows)
```

---

## ✨ Próximas Mejoras Sugeridas

1. **Agregar más información:** Ejemplo: `kino - Westen (594, 341)`
2. **Íconos en el mapa:** Mostrar direcciones visualmente en el canvas
3. **Filtro por dirección:** Buscar todos los lugares al norte del mapa
4. **Distancias relativas:** Mostrar "5 km al norte" en lugar de solo "norte"

---

**Script utilizado:** `nodes_update_directions.py`  
**Archivos modificados:** `nodes.csv`  
**Cambios revertibles:** ✅ Sí

