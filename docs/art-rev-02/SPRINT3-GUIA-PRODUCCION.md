# Sprint 3 · Guía de producción de animaciones (Cartógrafo 62f + El Confinado 31f)

Con **Sprint 1 y Sprint 2 aprobados por Mateo (11-dic-2026)**, esta guía define los lotes exactos para producir en **Google Flow / ImageGen** (manteniendo exactamente los cuadros, FPS, pivotes y marcas de audio de [`DIR-02 / 06-contrato-animacion-audiovisual.md`](https://github.com/popperbin/seriusgamemanisha/blob/diseno/dir-02-homologacion/docs/dir-02/06-contrato-animacion-audiovisual.md)).

> **Regla de paleta y escala:** al subir cada lámina generada aquí, el pipeline extrae y cuantiza automáticamente a la **paleta exacta ya aprobada** de Sprint 1 (`14` tintas del Cartógrafo y `12` tintas de El Confinado), fijando la escala vertical del torso al maestro aprobado para garantizar 0 saltos de proporción entre cuadros.

---

## Parte A · El Confinado (`56×66`, pivote `(28, 66)`, 9 movimientos = 31 cuadros)

- **Imagen de referencia obligatoria a adjuntar en cada generación:**
  1. `docs/art-rev-02/sprint1/nativo/confinado_maestro_56x66.png` (o `docs/art-rev-02/originales/confinado_reposo_raw.jpg`)
  2. `docs/art-rev-02/referencias/ref_confinado_0d93324_combate.png`
- **Contrato de tiempos y marcas (se conserva íntegro):**

| Movimiento | Cuadros | FPS | Marca de audio | Lote sugerido (`16:9` en Flow) |
|---|---:|---:|---|---|
| `reposo` (bucle) | 4 | 5.56 | — | **Lote C1** (fila 1: 4 cuadros) |
| `preparacion` | 3 | 11.11 | `preparacion` @ 0 (`0 ms`) | **Lote C2** (fila 1: 3 cuadros `preparacion`, fila 2: 4 cuadros `ataque`) |
| `ataque` | 4 | 15.38 | `contacto` @ **cuadro 1** (`+65 ms`) | *(en Lote C2)* |
| `dano` | 3 | 11.76 | `dano` @ 0 | **Lote C3** (fila 1: 3 cuadros `dano`, fila 2: 3 cuadros `defensa`) |
| `defensa` | 3 | 10.53 | `defensa` @ 0 | *(en Lote C3)* |
| `impulso` | 3 | 13.33 | `impulso` @ 0 | **Lote C4** (fila 1: 3 cuadros `impulso`, fila 2: 3 cuadros `victoria`) |
| `victoria` | 3 | 8.33 | `victoria` @ 0 | *(en Lote C4)* |
| `derrota` | 4 | 8.33 | `aro_suelo` @ **cuadro 3** (`+360 ms`) | **Lote C5** (fila 1: 4 cuadros `derrota`, fila 2: 4 cuadros `retirada`) |
| `retirada` | 4 | 10.00 | `retirada` @ 0 | *(en Lote C5)* |

### Prompts exactos para El Confinado (5 láminas `16:9`)

- **Lote C1 · `reposo` (4 cuadros, `16:9`):**
  > `Horizontal 4-frame classic 16-bit SNES pixel art idle animation strip of the EXACT creature from Image 1 (matching Image 2), facing LEFT in three-quarter view, evenly spaced side by side on solid flat #FF00FF magenta background. Keep identical height, chunky pixel grid (~56x66 logical pixels), 12-color muted earthy palette, crisp 1-pixel dark outline, ragged ivory head cloth, yellow eye, ochre sling, ivory manometer in copper rim, dangling open copper C-shackle, patched trousers, three-toed feet. Subtle idle breathing loop from left to right: Frame 1 neutral idle, Frame 2 inhale chest and manometer rise slightly, Frame 3 peak breath shoulders lift, Frame 4 exhale settling back. NO ground shadow, NO text, NO grid lines, NO anti-aliasing.`

- **Lote C2 · `preparacion` (3 cuadros arriba) + `ataque` (4 cuadros abajo), `16:9`:**
  > `2-row classic 16-bit SNES pixel art combat animation sheet of the EXACT creature from Image 1 facing LEFT on solid flat #FF00FF magenta background (identical proportions, chunky pixels, 12-color palette, crisp 1-pixel dark outline, zero extra VFX). TOP ROW (3 frames, left to right) = ATTACK PREPARATION: Frame 1 plants feet and leans back, Frame 2 torso twists and bare left-side clawed arm pulls back, Frame 3 coiled apex windup with manometer strained. BOTTOM ROW (4 frames, left to right) = CLAW ATTACK: Frame 1 lunge launch, Frame 2 IMPACT frame (mouth roaring open with fangs, bare clawed arm fully extended striking LEFT), Frame 3 heavy follow-through low, Frame 4 recoil back toward hunched stance. Equal clear spacing, NO ground shadow, NO text, NO borders.`

- **Lote C3 · `dano` (3 cuadros arriba) + `defensa` (3 cuadros abajo), `16:9`:**
  > `2-row x 3-column classic 16-bit SNES pixel art combat animation sheet of the EXACT creature from Image 1 facing LEFT on solid flat #FF00FF magenta background (identical proportions, chunky pixels, 12-color palette, crisp 1-pixel dark outline, zero extra VFX). TOP ROW (3 frames, left to right) = TAKING DAMAGE: Frame 1 sharp flinch recoil backward with eye wide open, Frame 2 crouch shielding jaw while C-shackle swings, Frame 3 regaining balance. BOTTOM ROW (3 frames, left to right) = DEFENSE / PARRY: Frame 1 raises massive slung right forearm in mustard sling across chest/face like a shield, Frame 2 braced defensive guard with C-shackle swinging forward, Frame 3 lowers guard smoothly. Equal clear spacing, NO ground shadow, NO text, NO borders.`

- **Lote C4 · `impulso` (3 cuadros arriba) + `victoria` (3 cuadros abajo), `16:9`:**
  > `2-row x 3-column classic 16-bit SNES pixel art combat animation sheet of the EXACT creature from Image 1 facing LEFT on solid flat #FF00FF magenta background (identical proportions, chunky pixels, 12-color palette, crisp 1-pixel dark outline, NO energy sparks). TOP ROW (3 frames, left to right) = ENERGY IMPULSE REACTION: Frame 1 tenses and braces against shockwave, Frame 2 chest and shoulder manometer surge upward with squinting yellow eye, Frame 3 eases back down. BOTTOM ROW (3 frames, left to right) = VICTORY: Frame 1 lifts head and bares jaw, Frame 2 towers upward as tall as stooped spine allows in defiant roar, Frame 3 settles in menacing proud hunch. Equal clear spacing, NO ground shadow, NO text, NO borders.`

- **Lote C5 · `derrota` (4 cuadros arriba) + `retirada` (4 cuadros abajo), `16:9`:**
  > `2-row x 4-column classic 16-bit SNES pixel art combat animation sheet of the EXACT creature from Image 1 facing LEFT on solid flat #FF00FF magenta background (identical proportions, chunky pixels, 12-color palette, crisp 1-pixel dark outline). TOP ROW (4 frames, left to right) = DEFEAT COLLAPSE: Frame 1 knees buckle, Frame 2 drops to one knee bracing with bare hand, Frame 3 torso slumps forward, Frame 4 slumped motionless on ground with the open copper C-shackle resting flat on the floor. BOTTOM ROW (4 frames, left to right) = RETREAT BACKWARD RIGHT: Frame 1 shifts weight to rear foot, Frame 2 steps far foot back toward RIGHT, Frame 3 drags front foot back while keeping yellow eye glaring LEFT, Frame 4 braced ready stance. Equal spacing, NO ground shadow, NO text.`

---

## Parte B · Cartógrafo A (`24×40`, pivote `(12, 40)`, 14 animaciones = 62 cuadros)

- **Imagen de referencia obligatoria a adjuntar en cada generación:** `docs/art-rev-02/sprint1/originales/cartografo_3vistas_lucca_a_raw.jpg` (maestro Lucca 3 vistas aprobado).
- **Lotes sugeridos (`16:9` en Flow, 5 láminas):**
  - **Lote P1 · `reposo` 4 rumbos (4 filas × 2 cuadros, o 2 tiras):** `reposo_sur` (2), `reposo_este` (2), `reposo_norte` (2), `reposo_oeste` (2 = espejo limpio de `este` con medidor/antena conservando orientación si se prefiere, o vista izquierda dedicada) @ `1.5 FPS`.
  - **Lote P2 · `caminar_sur` (6 cuadros) + `caminar_norte` (6 cuadros)** @ `8.0 FPS` (cuadros `0` y `3` contacto de pie con el suelo para `pisada`).
  - **Lote P3 · `caminar_este` (6 cuadros) + `caminar_oeste` (6 cuadros)** @ `8.0 FPS` (cuadros `0` y `3` contacto de pie).
  - **Lote P4 · `radio` (5 cuadros @ 5 FPS, cuadro 0 alza medidor, cuadro 2 sintoniza) + `interaccion` (5 cuadros @ 7 FPS, cuadro 2 extiende mano)**.
  - **Lote P5 · `sorpresa` (5 cuadros @ 7 FPS) + `victoria` (6 cuadros @ 6 FPS) + `dano` (4 cuadros @ 7 FPS) + `derrota` (5 cuadros @ 5 FPS)** (dividido en P5a y P5b de 2 filas cada una para máxima nitidez).

### Prompts exactos para Cartógrafo A (6 láminas `16:9`)

- **Lote P1 · `reposo` 4 rumbos (8 cuadros = 4 filas × 2 columnas, `16:9`):**
  > `4-row x 2-column classic 16-bit SNES Chrono Trigger style pixel art idle animation sheet of the EXACT character from Image 1 (same Lucca-like chibi-classic proportions ~24x40 pixels, 14-color palette, yellow hard hat with silver goggles, olive jacket with ochre collar/cuffs, backpack, copper antenna, hip meter, boots) on solid flat #FF00FF magenta background. Row 1 (2 frames): facing FRONT (South) subtle breathing beat 1 & 2. Row 2 (2 frames): facing BACK (North) subtle breathing beat 1 & 2. Row 3 (2 frames): facing RIGHT (East) subtle breathing beat 1 & 2. Row 4 (2 frames): facing LEFT (West) subtle breathing beat 1 & 2. Identical height and crisp 1-pixel dark outline, NO ground shadow, NO text.`

- **Lote P2 · `caminar_sur` (6 cuadros) + `caminar_norte` (6 cuadros), `16:9`:**
  > `2-row x 6-column classic 16-bit SNES Chrono Trigger walk cycle sprite sheet of the EXACT character from Image 1 (~24x40 pixels, same 14-color palette) on solid flat #FF00FF magenta background. TOP ROW (6 frames, left to right): walking DOWN toward viewer (South) — Frame 1 left foot contact, Frame 2 passing, Frame 3 high point, Frame 4 right foot contact, Frame 5 passing, Frame 6 cycle loop. BOTTOM ROW (6 frames, left to right): walking UP away from viewer (North) showing backpack and bedroll — same 6-beat stride. Identical height, crisp 1-pixel dark outline, NO ground shadow, NO text.`

- **Lote P3 · `caminar_este` (6 cuadros) + `caminar_oeste` (6 cuadros), `16:9`:**
  > `2-row x 6-column classic 16-bit SNES Chrono Trigger side walk cycle sprite sheet of the EXACT character from Image 1 (~24x40 pixels, same 14-color palette) on solid flat #FF00FF magenta background. TOP ROW (6 frames, left to right): walking RIGHT (East) — Frame 1 right heel contact, Frame 2 passing, Frame 3 push-off, Frame 4 left heel contact, Frame 5 passing, Frame 6 loop. BOTTOM ROW (6 frames, left to right): walking LEFT (West) — matching 6-frame stride facing LEFT. Identical height, crisp 1-pixel dark outline, NO ground shadow, NO text.`

- **Lote P4 · `radio` (5 cuadros) + `interaccion` (5 cuadros), `16:9`:**
  > `2-row x 5-column classic 16-bit SNES Chrono Trigger gesture sprite sheet of the EXACT character from Image 1 facing front three-quarter (~24x40 pixels, same 14-color palette) on solid flat #FF00FF magenta background. TOP ROW (5 frames, left to right) = RADIO CHECK: Frame 1 reaches for hip meter, Frame 2 raises brass analog field meter to chest, Frame 3 adjusts dial listening intently, Frame 4 holds signal, Frame 5 lowers meter. BOTTOM ROW (5 frames, left to right) = INTERACTION: Frame 1 leans forward, Frame 2 reaches hand out toward console/door, Frame 3 presses/inspects (peak contact), Frame 4 withdraws hand, Frame 5 returns to idle. NO ground shadow, NO text.`

- **Lote P5a · `sorpresa` (5 cuadros) + `victoria` (6 cuadros), `16:9`:**
  > `2-row classic 16-bit SNES Chrono Trigger emote sprite sheet of the EXACT character from Image 1 facing front three-quarter (~24x40 pixels, same 14-color palette) on solid flat #FF00FF magenta background. TOP ROW (5 frames, left to right) = SURPRISE: Frame 1 alert startle, Frame 2 hops slightly back with wide eyes and raised shoulders, Frame 3 steadies helmet goggles, Frame 4 alert crouch, Frame 5 settles. BOTTOM ROW (6 frames, left to right) = VICTORY: Frame 1 exhale relief, Frame 2 raises fist/hand cheerfully, Frame 3 confident grin adjusting goggles/hat, Frame 4 cheerful idle bounce, Frame 5 triumphant hold, Frame 6 warm smile. NO ground shadow, NO text.`

- **Lote P5b · `dano` (4 cuadros) + `derrota` (5 cuadros), `16:9`:**
  > `2-row classic 16-bit SNES Chrono Trigger combat emote sprite sheet of the EXACT character from Image 1 facing three-quarter (~24x40 pixels, same 14-color palette) on solid flat #FF00FF magenta background. TOP ROW (4 frames, left to right) = TAKING DAMAGE: Frame 1 flinches sharply back, Frame 2 winces shielding face with gloved arm, Frame 3 stumbles back, Frame 4 regains footing. BOTTOM ROW (5 frames, left to right) = DEFEAT: Frame 1 knees buckle, Frame 2 drops to one knee holding helmet, Frame 3 sits/slumps down exhausted, Frame 4 resting one hand on ground head bowed, Frame 5 slumped still pose. NO ground shadow, NO text.`
