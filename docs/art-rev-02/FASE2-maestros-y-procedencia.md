# Fase 2 · Recuperación de maestros artísticos y procedencia (ART-REV-02)

> **Estado:** Muestras limitadas listas para revisión de **Mateo (Dirección creativa)**. La producción completa de animaciones (Fase 3) **no comenzará hasta recibir aprobación explícita**.

---

## 1. Maestros originales aprobados localizados en el repositorio

| Elemento | Lámina / maestro original aprobado | Commit / Rama fuente | Uso en ART-REV-02 |
|---|---|---|---|
| **El Confinado (obligatorio)** | `docs/referencias-visuales/art-enm-01/confinado.png` (sprite de combate central + vistas 3/4) | `0d93324` (`arte/art-enm-01`, PR #22 · ART-D13 aprobado) | Objetivo visual obligatorio para silueta, postura encorvada, paño claro, ojo amarillo, manómetro, cabestrillo ocre, abrazadera C abierta, pantalones con parches y garras. |
| **Cartógrafo A (protagonista)** | `docs/referencias-visuales/art-char-01/a_cartografo.png` + `p1/comparativa_nearest.png` + hoja `assets/art_char_01/cartografo/acciones.png` | `origin/arte/art-prod-01` (PR #12 / Issue #13) y `cf9ffb7` (DIR-01 v1.0) | Referencia de anatomía, personalidad, casco amarillo con gafas plateadas, chaqueta oliva con cuello y puños ocres, antena de cobre, medidor en cadera, pantalón azul pizarra y botas. |
| **Mochila de expedición** | Detalle dorsal de `docs/referencias-visuales/art-char-01/a_cartografo.png` | `origin/arte/art-prod-01` (PR #12) | Mochila vertical de lona arena, solapa superior con correa central marrón y hebilla dorada, petate/mapa enrollado inferior con dos hebillas y antena de bobina de cobre a la derecha. |
| **Radio · Medidor de campo** | `docs/referencias-visuales/art-nar-01/originales/aparatos.png` (dispositivo izquierdo: Medidor de campo, aprobado en DEC-13 / Acta #19) | `origin/arte/art-nar-01` (PR #19) | Carcasa industrial oliva-acero, dial semicircular crema en bisel de latón, pantallita verde CRT, banda de sintonía horizontal con aguja roja, dos perillas laterales, rejilla de altavoz y correa de lona. |
| **Botiquín de campo** | `docs/referencias-visuales/art-nar-01/originales/objetos.png` (estuche superior derecho, aprobado en Acta #19 · Cultura material) | `origin/arte/art-nar-01` (PR #19) | Caja metálica crema desgastada con franja horizontal verde oliva, cierre frontal y esquineras en cobre, asa superior de cobre con empuñadura crema (sin cruz roja genérica). |

---

## 2. Comparativas visuales (Referencia original vs. `cf9ffb7` vs. Muestra ART-REV-02)

### Personajes en reposo (`24×40` y `56×66`)

![Comparativa de maestros de personajes](comparativas/02_maestros_personajes.png)

### Escala real en escena de Contención (`320×180` → `×4` a `1280×720`)

![Comparativa en escena de Contención](comparativas/04_escala_combate_contencion.png)

- Captura completa a tamaño de juego (`1280×720`, factor entero `×4`): [05_contencion_1280x720_x4.png](comparativas/05_contencion_1280x720_x4.png)
- Posiciones y pivotes exactos de `scenes/arte/contencion/actores.gd` en `cf9ffb7`: Cartógrafo en `(79, 128)` con pivote `(12, 40)` y El Confinado en `(218, 128)` con pivote `(28, 66)`.

### Equipo de campo (`32×32` nativo / `64×64` UI `×2`)

![Comparativa de maestros de equipo de campo](comparativas/03_maestros_equipo.png)

---

## 3. Métricas técnicas y especificación propuesta para Astra

| Muestra | Archivo nativo | Celda nativa | Exportación UI | Pivote propuesto | Colores exactos | Alfa | Fugas chroma |
|---|---|---|---|---|---|---|---|
| **Cartógrafo · Reposo Sur** | [`muestras/nativo/cartografo_reposo_sur_24x40.png`](muestras/nativo/cartografo_reposo_sur_24x40.png) | `24×40` | — (`×2` exterior / `×4` interior) | `(12, 40)` | 14 | `{0, 255}` | 0 |
| **Cartógrafo · Reposo Este** | [`muestras/nativo/cartografo_reposo_este_24x40.png`](muestras/nativo/cartografo_reposo_este_24x40.png) | `24×40` | — (`×2` exterior / `×4` combate) | `(12, 40)` | 17 | `{0, 255}` | 0 |
| **El Confinado · Reposo** | [`muestras/nativo/confinado_reposo_56x66.png`](muestras/nativo/confinado_reposo_56x66.png) | `56×66` | — (`×4` combate) | `(28, 66)` | 19 | `{0, 255}` | 0 |
| **Mochila de expedición** | [`muestras/nativo/mochila_32x32.png`](muestras/nativo/mochila_32x32.png) | `32×32` | [`muestras/ui64/mochila_64x64.png`](muestras/ui64/mochila_64x64.png) (`×2`) | `(16, 16)` / `(32, 32)` | 13 | `{0, 255}` | 0 |
| **Radio · Medidor de campo** | [`muestras/nativo/radio_32x32.png`](muestras/nativo/radio_32x32.png) | `32×32` | [`muestras/ui64/radio_64x64.png`](muestras/ui64/radio_64x64.png) (`×2`) | `(16, 16)` / `(32, 32)` | 15 | `{0, 255}` | 0 |
| **Botiquín de campo** | [`muestras/nativo/botiquin_32x32.png`](muestras/nativo/botiquin_32x32.png) | `32×32` | [`muestras/ui64/botiquin_64x64.png`](muestras/ui64/botiquin_64x64.png) (`×2`) | `(16, 16)` / `(32, 32)` | 10 | `{0, 255}` | 0 |

Todas las métricas y paletas hexadecimales completas están registradas en [`muestras/metricas_qa.json`](muestras/metricas_qa.json) y sus huellas SHA-256 en [`SHA256SUMS.txt`](SHA256SUMS.txt).

---

## 4. Procedencia exacta y prompts utilizados (ImageGen)

Todas las imágenes originales sin editar se conservan en [`originales/`](originales) y los recortes de referencia utilizados en [`referencias/`](referencias).

### 4.1 El Confinado en reposo (`originales/confinado_reposo_raw.jpg`)
- **Herramienta:** ImageGen (`generate_image`), relación `1:1`.
- **Referencias adjuntas:** `ref_confinado_0d93324_combate.png` (sprite de combate de `0d93324`) + vista 3/4 superior derecha de `0d93324/docs/referencias-visuales/art-enm-01/confinado.png`.
- **Prompt literal:**
  > Reproduce the EXACT pixel art combat sprite of the creature from Image 1 (using Image 2 only to preserve its facial expression, ragged cloth, and details). Classic 16-bit SNES JRPG pixel art sprite, low-resolution chunky crisp square pixels (around 56x56 logical pixels scaled up cleanly), facing LEFT in three-quarter combat idle pose. Keep the EXACT silhouette, proportions, posture, expression, and muted earthy palette of Image 1: hunched heavy spine, off-white ragged cloth draped over head like a hood, bright yellow eye peering from under the cloth, short blunt snout with tiny fangs, long thin olive-gray right arm hanging down on the left with clawed hand, massive back/left arm tucked inside a worn mustard-ochre cloth sling, large round ivory pressure gauge (manometer) in a copper bezel mounted on the upper back/shoulder with dark curved hose, copper wrist cuff with an open C-shaped copper shackle dangling downward, patched khaki ragged trousers, heavy three-toed feet with pale claws. Solid flat #FF00FF magenta background, NO ground shadow, NO floor, NO text, NO anti-aliasing, NO extra details, NO higher density, crisp 1-pixel dark brown-charcoal outline.

### 4.2 Cartógrafo A en reposo Sur (`originales/cartografo_reposo_sur_raw.jpg`)
- **Herramienta:** ImageGen (`generate_image`), relación `3:4`.
- **Referencias adjuntas:** `ref_cartografo_a_frente.png` (`a_cartografo.png`) + `acciones.png` cuadro `reposo_sur_0` (`×8`).
- **Prompt literal:**
  > Reproduce the character from Image 1 as a classic 16-bit SNES Chrono Trigger style pixel art RPG overworld sprite facing forward in a relaxed idle stance, matching the exact chunky low-resolution 24x40 logical pixel proportions and simplicity of Image 2. Keep Image 1's exact character design, silhouette, cheerful approachable personality, and muted earthy palette: yellow hard-hat helmet with silver-blue goggles on front, dark brown messy hair tuft peeking out, warm skin with simple classic 16-bit dark eyes, olive-green field jacket with ochre-yellow upturned collar and rolled ochre-yellow cuffs, cream collared shirt underneath, copper coiled antenna rising behind his left shoulder (viewer right), brass-and-cream analog field meter hanging on his right hip (viewer left), brown fingerless gloves, dark slate-navy trousers, sturdy brown leather laced boots. Crisp 1-pixel dark charcoal-brown outline, very limited 14-color palette, large clean square pixels (exact 24x40 pixel grid feel, do NOT add tiny details or increase pixel density). Solid flat #FF00FF magenta background, NO ground shadow, NO text, NO anti-aliasing.

### 4.3 Cartógrafo A en reposo Este (`originales/cartografo_reposo_este_raw.jpg`)
- **Herramienta:** ImageGen (`generate_image`), relación `3:4`.
- **Referencias adjuntas:** `ref_cartografo_a_perfil.png` (`a_cartografo.png`) + `originales/cartografo_reposo_sur_raw.jpg`.
- **Prompt literal:**
  > Reproduce the EXACT same classic 16-bit SNES 24x40 pixel art character from Image 2, now seen in right-facing profile (facing RIGHT / East) matching Image 1's side turnaround view. Keep the EXACT same chunky low-resolution 24x40 pixel grid, height, 1-pixel dark charcoal-brown outline, and limited 14-color palette as Image 2: yellow hard-hat helmet with silver-blue goggles on front brow, messy dark brown hair, warm skin with simple classic dark pixel eye, olive-green jacket with ochre-yellow collar and rolled cuff, tan canvas backpack with bottom bedroll and copper coiled antenna on his back (viewer left), brass-and-cream analog field meter at his hip, brown glove, dark slate-navy trousers, sturdy brown leather boots. Solid flat #FF00FF magenta background, NO ground shadow, NO text, NO anti-aliasing, NO extra density.

### 4.4 Mochila de expedición (`originales/mochila_raw.jpg`)
- **Herramienta:** ImageGen (`generate_image`), relación `1:1`.
- **Referencia adjunta:** `ref_mochila_cartografo_a.png` (recorte dorsal de `a_cartografo.png`).
- **Prompt literal:**
  > Convert ONLY the isolated expedition backpack from Image 1 into a VERY CHUNKY, LOW-RESOLUTION classic 16-bit SNES pixel art inventory icon on a STRICT 28x30 large-pixel grid (very big visible square pixels, identical pixel chunkiness to a 24x40 Chrono Trigger sprite, NOT high-res 64x64). Keep ONLY the isolated backpack in bold simple clusters: tan-khaki canvas body with top flap, single bold dark-brown vertical strap with a crisp gold-yellow square buckle, horizontal rolled tan bedroll at the bottom held by two dark-brown straps with gold buckles, short thick copper coiled antenna on upper right, brown loop handle on top. NO person, NO jacket. Crisp 1-pixel dark brown-charcoal outline around the entire silhouette, ~12-14 flat colors max, ZERO speckles, ZERO noise, ZERO dithering, ZERO anti-aliasing, NO ground shadow, centered on solid flat #FF00FF magenta background.

### 4.5 Radio · Medidor de campo (`originales/radio_medidor_raw.jpg`)
- **Herramienta:** ImageGen (`generate_image`), relación `1:1`.
- **Referencia adjunta:** `ref_radio_medidor_campo.png` (recorte de `aparatos.png`, Medidor de campo).
- **Prompt literal:**
  > Convert the exact retro-industrial field radio meter device from Image 1 into a VERY CHUNKY, LOW-RESOLUTION 16-bit SNES JRPG pixel art icon (strictly 32x32 large square pixels, like a classic Chrono Trigger or Final Fantasy VI inventory icon, NOT 64x64). Keep the EXACT iconic silhouette and recognizable landmarks in bold simple pixel clusters: rugged olive-steel rectangular box in three-quarter view, big semicircular cream analog dial in warm brass rim on upper left with a simple black needle, small green square screen on upper right, simple horizontal cream tuning bar with a bright red 1-pixel vertical indicator across the middle, two simple dark knobs on the right edge, short dark vent slits bottom left, brown canvas strap looped at top left. Crisp 1-pixel dark brown-charcoal outline, ~14 colors max, ZERO micro-details, ZERO dithering, ZERO anti-aliasing, NO ground shadow, NO text, centered on a solid flat #FF00FF magenta background.

### 4.6 Botiquín de campo (`originales/botiquin_raw.jpg`)
- **Herramienta:** ImageGen (`generate_image`), relación `1:1`.
- **Referencia adjunta:** `ref_botiquin_objetos.png` (recorte de `objetos.png`, estuche médico).
- **Prompt literal:**
  > Convert the exact weathered field medical kit box from Image 1 into a classic 16-bit SNES JRPG pixel art inventory icon sprite (chunky low-resolution 32x32 logical pixel grid scaled up cleanly). Keep the EXACT silhouette, proportions, materials, and muted earthy palette of Image 1: sturdy cream-ivory rectangular metal field case in slight three-quarter view, bold olive-green horizontal band wrapping around the lower half, warm copper-bronze front center clasp latch, copper-bronze reinforced corner caps, copper top carrying handle with cream wrapped grip. Crisp 1-pixel dark brown-charcoal outline, classic direct readable pixel clusters, ~12-14 colors max, NO red cross, NO extra symbols, NO high density, NO anti-aliasing, NO ground shadow, NO text, centered on a solid flat #FF00FF magenta background.
