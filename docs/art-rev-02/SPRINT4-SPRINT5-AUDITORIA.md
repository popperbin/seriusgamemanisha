# Sprints 4 y 5 · Auditoría previa de retratos, facciones e interiores (ART-REV-02)

Documento preparatorio ejecutado en paralelo mientras se producen las tiras de Sprint 3. **No modifica recursos oficiales ni establece paletas definitivas sin aprobación de Mateo.**

---

## Sprint 4 · Auditoría de retratos de Sintonía y cuatro facciones

### A. Retratos (`64×64` y `96×96`)
- **Situación actual en `cf9ffb7`:**
  - `assets/art_ui_01/{remedios,aurelio,tuerca,ivan}.png`: `64×64` RGB, **2 603–2 850 colores por retrato** (reducción fotográfica/pictórica del maestro `retratos-maestro.png`, con bordes suavizados y fondo rosado opaco).
  - `assets/narrativa/personajes/frente-64.png` (Ingeniero): `64×64` RGB, **32 colores**, fondo claro opaco — familia visual distinta a los cuatro contactos de Sintonía y distinto al Cartógrafo Lucca aprobado en Sprint 1.
- **Plan de homologación generativa (Sprint 4):**
  1. Unificar los 5 retratos (`ingeniero`, `remedios`, `aurelio`, `tuerca`, `ivan`) en **pixel art nativo JRPG clásico** a **`64×64`** (y vista previa entera / maestro `96×96`) con **14–16 colores** por retrato, contorno oscuro `#251F28`, fondo placa `#182322` o transparente limpio, y **ojos alineados a la misma altura** entre personajes.
  2. Conservar estrictamente identidad, edad, rasgos y vestuario aprobados en `retratos-maestro.png` y `a_cartografo.png` (gafas de Aurelio, pañuelo/poncho de Remedios, visor/herramienta de Tuerca, expresión de Iván, casco+gafas del Ingeniero).
  3. **Muestra piloto sugerida:** generar primero 1 hoja `16:9` con los 4 contactos (`Remedios`, `Aurelio`, `Tuerca`, `Iván`) + 1 retrato del `Ingeniero` estilo Lucca para comparativa `64×64` vs `96×96` antes de aprobar.

### B. Cuatro facciones (`Aislados`, `Custodios`, `Recuperadores`, `Restauradores`)
- **Situación actual en `cf9ffb7`:** `assets/narrativa/facciones/{aislados,custodios,recuperadores,restauradores}.png` son **ilustraciones a tinta en escala de grises (`384×1024`, modo `L`)**, sin paleta de color decidida.
- **Criterio de separación cromática (coordinado con `DIR-02 / 11-comparativa-retratos-iconos-paletas.md`):**
  - Evitar colisión ΔE < 12 con:
    - Cartógrafo A (amarillo casco `#EAB242`, chaqueta oliva `#525C38`)
    - El Confinado (cabestrillo ocre `#C6863A`, piel oliva `#807E62`, cobre `#E0A656`)
    - SIA (`#526B42` oliva) y UTOPIA (`#984638` terracota)
  - Preparar 2 propuestas cromáticas lado a lado en lámina para Mateo antes de fijar ninguna:
    - **Propuesta 1 (Naturalista + acento):** tonos textiles naturales diferenciados por prenda/objeto + un único color acento de facción con ΔE ≥ 14 respecto a Cartógrafo/Confinado/SIA/UTOPIA.
    - **Propuesta 2 (Codificación cromática `DIR-02 v2`):** Aislados ciruela (`#6B4F73` / `#9C8AA5`), Custodios azul tinta (`#3F5F6B` / `#8FB0B5`), Recuperadores azul mono (`#4C6A9A` / `#C9CED6`), Restauradores verdín/latón (`#3E8079` / `#C7B24A`).

---

## Sprint 5 · Auditoría de escenarios e interiores (`JRPG 3/4`)

> **Restricción absoluta:** El mapa exterior oficial de Chanty (`scenes/core/mapa_completo.tscn` y `assets/mapa_exterior/pieza_*.png`) **no se modifica**.

| Escena / Recurso | Ruta en `cf9ffb7` | Estado técnico detectado | Diagnóstico artístico | Propuesta Sprint 5 (JRPG 3/4 `320×180`, módulo `16×16`) |
|---|---|---|---|---|
| **Almacén** | `assets/parejas/almacen_3_4.png` | `1280×720` RGB (`12 940` colores) | Imagen suavizada/reescalada, mezcla densidad de píxel con cartas `64×64` y UI | Redibujo/tilemap JRPG `320×180` (módulo `16×16 ×4`) con iluminación **ámbar**, estanterías metálicas modulares, palets, cajas de suministros homologadas y cartel SIA `P08` |
| **Laboratorio** | `assets/art_prod_01/laboratorio.png` | `320×180` RGBA (`91` colores) | Base pixel art correcta pero provisional (`CREDITOS.md` mezcla Kenney/Ansimuz CC0); escena legada aún referencia `assets/fondos/sala_laboratorio.png` (`1280×720`) | Módulo propio MATNICHAN 100 % original sin deuda de terceros: muro de 3+1 mosaicos, consolas CRT verde/azul, osciloscopios, tubería industrial, placas de advertencia y luz **verde-azul** |
| **Contención** | `assets/art_prod_01/contencion.png` + `compuerta_03.png` | `320×180` RGBA (`54` colores) + `256×62` | Silueta de compuerta y muro funcional en `actores.gd`, pero `actores.gd:92-98` dibuja rayas y bandeja con líneas geométricas | Integrar compuerta abierta/cerrada pixel art, rayas incisas y bandeja en el propio módulo `320×180` con luz **rojo de emergencia** en los bordes |
| **Sintonía (Cabina / Medidor)** | *(sin fondo propio en `cf9ffb7`)* | Usa panel plano sobre `#182322` | Falta ambientación de puesto de escucha / cabina de radio | Propuesta de fondo atmosférico sutil pixel art `320×180` (panel de relés, dial analógico y luz tenue de estación) sin restar legibilidad al texto ni a los retratos `64×64` |
| **Pasillos e instalaciones** | `assets/fondos/sala_*.png` (legado `1280×720`) | Fondos isométricos antiguos descartados | Incompatibles con vista JRPG 3/4 de `DIR-01`/`DIR-02` | Kit modular reutilizable (`tileset 16×16`): muros 3+1, esquinas `45°`, compuertas, tuberías, luminarias por función (ámbar/verde-azul/rojo), estanterías y señalética SIA/UTOPIA |
