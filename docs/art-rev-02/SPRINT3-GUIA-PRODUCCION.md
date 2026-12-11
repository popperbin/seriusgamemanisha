# Sprint 3 · Guía anti-deriva para producción en Google Flow (Cartógrafo 62f + El Confinado 31f)

> **Diagnóstico de deriva detectado en la primera prueba (`59da3564`, `1d425e25`):**
> 1. **Nunca subir el PNG nativo `56×66` o `24×40` sin escalar:** Google Flow difumina imágenes tan pequeñas o las ignora y rediseña el monstruo desde cero (convirtió el cabestrillo en morral, bajó el manómetro al pecho o generó un hombre-lagarto/armadura).
> 2. **Nunca pedir 2 filas con 6–8 poses en una sola imagen `16:9`:** al reducir tanto cada figura, Flow abandona el pixel art grueso y pasa a ilustración genérica.
> 3. **Repetir los 7 anclajes visuales y prohibiciones en cada prompt:** si falta la descripción de cada pieza (y lo que NO debe ser), Flow rellena con tropos genéricos.

---

## Regla de oro en Google Flow (verificada en Fase 1 · Test 1C)

1. **Sube siempre las referencias reescaladas en bloque entero (`NEAREST`)** preparadas en `docs/art-rev-02/sprint3/referencias_flow/`:
   - Para **El Confinado:**
     - **Imagen 1:** [`confinado_maestro_8x_magenta.png`](referencias_flow/confinado_maestro_8x_magenta.png) (`448×528` px) — o [`originales/confinado_reposo_raw.jpg`](originales/confinado_reposo_raw.jpg) (`1024×1024`).
     - **Imagen 2:** [`ref_0d93324_combate_2x.png`](referencias_flow/ref_0d93324_combate_2x.png) (`500×480` px, referencia obligatoria `0d93324`).
   - Para **Cartógrafo A:**
     - **Imagen 1:** [`cartografo_lucca_3vistas_10x_magenta.png`](referencias_flow/cartografo_lucca_3vistas_10x_magenta.png) (`840×440` px) o [`sprint1/originales/cartografo_3vistas_lucca_a_raw.jpg`](sprint1/originales/cartografo_3vistas_lucca_a_raw.jpg) (`1024×576`).
2. **Usa solo 1 fila horizontal de 3 o 4 cuadros (`16:9`) por generación** (exactamente como el Test 1C de Fase 1). Así cada sprite mantiene el tamaño grande y conserva los píxeles gruesos `~56×66` / `~24×40`.
3. **Usa el modo *Ingredients / References* de Flow** etiquetando la Imagen 1 como sujeto fijo (`Edit/Animate ONLY the pose of the exact sprite in Image 1`).

---

## Parte A · El Confinado (`56×66`, pivote `(28, 66)`, 9 tiras `16:9` de 3–4 cuadros)

**Anclaje fijo común (ya incluido en cada prompt abajo):**
- Cabeza hundida hacia delante al nivel del hombro (sin cuello erguido), cubierta por **tiras claras de tela raída** (NO capucha de monje), **un ojo amarillo** bajo la tela, hocico corto gris-oliva con colmillos pequeños.
- **En el lado derecho del visor (espalda/hombro):** **ENORME manómetro redondo marfil en bisel de cobre encima del hombro derecho** (NO en el pecho) con manguera oscura curvada, y **gran cabestrillo triangular ocre-mostaza** cubriendo el brazo derecho (NO bolso cruzado ni hombrera metálica), terminado en brazalete de cobre con una **abrazadera «C» de cobre abierta colgando hacia abajo**.
- **En el lado izquierdo del visor:** brazo largo delgado gris-oliva sin ropa cayendo hacia las rodillas con mano con garras.
- **Piernas:** pantalón corto beige raído con parches y pies gruesos de 3 dedos con garras pálidas. **NO escamas de lagarto, NO armadura, NO capucha medieval.**

### Los 9 prompts listos para copiar y pegar (`16:9`, 1 sola fila por lámina)

1. **`reposo` (4 cuadros @ 5.56 FPS, bucle):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 4-frame idle breathing strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky 16-bit SNES pixels (~56x66), 12-color palette, and 1px dark outline: hunched forward head (NO upright neck), torn ivory cloth strips draped over brow (NO monk hood), single glowing yellow eye, short olive-gray snout, HUGE round ivory manometer in copper rim perched HIGH on top of right shoulder (NO gauge on chest), large triangular mustard-ochre cloth sling covering upper-right arm (NO belt pouch), copper wrist cuff with dangling open copper C-shackle, long bare thin olive-gray left arm hanging low, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: exact pose of Image 1; Frame 2: inhale, shoulder and manometer rise 1-2px; Frame 3: peak breath; Frame 4: exhale back to Frame 1. NO ground shadow, NO text, NO grid lines.`

2. **`preparacion` (3 cuadros @ 11.11 FPS · marca `preparacion` @ 0):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 3-frame attack windup strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), yellow eye, HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling on right arm with open copper C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: plants feet and leans weight slightly back; Frame 2: twists torso back pulling long bare olive-gray left arm backward to wind up; Frame 3: coiled apex windup, jaw tensed, manometer tilted back. NO ground shadow, NO text, NO extra effects.`

3. **`ataque` (4 cuadros @ 15.38 FPS · marca `contacto` @ cuadro 1 / +65 ms):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 4-frame claw strike strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), yellow eye, HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling on right arm with open copper C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: quick lunge forward LEFT; Frame 2 (IMPACT): mouth open roaring showing tiny fangs, long bare olive-gray left arm fully extended striking horizontally LEFT; Frame 3: heavy low follow-through; Frame 4: pulls arm back toward hunched idle. NO ground shadow, NO text, NO motion blur.`

4. **`dano` (3 cuadros @ 11.76 FPS · marca `dano` @ 0):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 3-frame hurt recoil strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling on right arm with open copper C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: sharp recoil backward RIGHT with yellow eye wide open; Frame 2: hunches crouching shielding jaw while open C-shackle swings; Frame 3: steadies footing back toward idle. NO ground shadow, NO text, NO impact sparks.`

5. **`defensa` (3 cuadros @ 10.53 FPS · marca `defensa` @ 0):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 3-frame defensive guard strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), yellow eye, HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling on right arm with open copper C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: lifts massive slung forearm in mustard sling upward toward face/chest as a shield; Frame 2: braced defensive guard holding slung arm across front while open C-shackle hangs/swings; Frame 3: lowers slung arm back to idle. NO ground shadow, NO text, NO shield VFX.`

6. **`impulso` (3 cuadros @ 13.33 FPS · marca `impulso` @ 0):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 3-frame energy brace strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), yellow eye, HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling, copper cuff with open C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor, NO energy aura. Frame 1: braces wide knees against shockwave; Frame 2: chest and shoulder manometer surge slightly upward, eye squints; Frame 3: eases posture back to idle. NO ground shadow, NO text.`

7. **`victoria` (3 cuadros @ 8.33 FPS · marca `victoria` @ 0):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 3-frame defiant victory strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), yellow eye, HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling with open C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: lifts hunched head and opens jaw; Frame 2: rises as tall as stooped spine permits in defiant roar raising bare clawed arm slightly; Frame 3: holds proud menacing hunch. NO ground shadow, NO text.`

8. **`derrota` (4 cuadros @ 8.33 FPS · marca `aro_suelo` @ cuadro 3 / +360 ms):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 4-frame collapse defeat strip facing LEFT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), yellow eye, HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling, copper cuff with open C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: knees buckle downward; Frame 2: drops onto one knee catching weight with bare left hand; Frame 3: torso slumps forward low; Frame 4 (FINAL): slumped collapsed on ground with the open copper C-shackle touching and resting flat on the floor. NO ground shadow, NO text.`

9. **`retirada` (4 cuadros @ 10.00 FPS · marca `retirada` @ 0):**
   > `Edit ONLY the pose of the exact pixel art sprite from Image 1 (matching Image 2) into a horizontal 1-row 4-frame backward retreat strip facing LEFT while stepping backward toward RIGHT on solid flat #FF00FF magenta background. Keep IDENTICAL character design, chunky ~56x66 SNES pixels, and 12-color palette: torn ivory head strips (NO monk hood), yellow eye, HUGE ivory manometer in copper rim HIGH on right shoulder, large mustard-ochre triangular sling with open C-shackle, bare thin olive-gray left arm, patched khaki trousers, 3-toed feet. NO lizard scales, NO armor. Frame 1: shifts weight to back leg; Frame 2: steps far foot backward RIGHT; Frame 3: pulls front foot back keeping head and yellow eye glaring LEFT; Frame 4: braced cautious crouch. NO ground shadow, NO text.`

---

## Parte B · Cartógrafo A (`24×40`, pivote `(12, 40)`, 14 animaciones = 62 cuadros)

Adjunta siempre [`cartografo_lucca_3vistas_10x_magenta.png`](referencias_flow/cartografo_lucca_3vistas_10x_magenta.png) (o [`cartografo_3vistas_lucca_a_raw.jpg`](sprint1/originales/cartografo_3vistas_lucca_a_raw.jpg)) y genera **1 sola fila por lámina (`16:9`)**:

- **Lote P1 · `reposo` Sur + Norte (4 cuadros en 1 fila: 2 Sur + 2 Norte, `1.5 FPS`):**
  > `Edit ONLY the poses of the EXACT classic SNES Chrono Trigger Lucca-style character from Image 1 (24x40 chunky pixel art, 14-color palette, yellow hard hat with silver-blue goggles, olive jacket with ochre collar/cuffs, tan backpack with bedroll and copper antenna, hip meter, navy trousers, brown boots) into a single horizontal 4-frame strip on solid flat #FF00FF magenta background: Frames 1-2 = FRONT (South) subtle idle breath 1 and 2; Frames 3-4 = BACK (North) subtle idle breath 1 and 2. Identical height and crisp 1px dark outline, NO ground shadow, NO text.`
- **Lote P2 · `reposo` Este + Oeste (4 cuadros en 1 fila: 2 Este + 2 Oeste, `1.5 FPS`):**
  > `Edit ONLY the poses of the EXACT character from Image 1 (identical 24x40 Lucca proportions, 14-color palette, yellow hard hat with silver goggles, olive jacket, ochre collar/cuffs, tan backpack, copper antenna, hip meter, boots) into a single horizontal 4-frame strip on solid flat #FF00FF magenta background: Frames 1-2 = facing RIGHT (East) idle breath 1 and 2; Frames 3-4 = facing LEFT (West) idle breath 1 and 2. Identical height, NO ground shadow, NO text.`
- **Lote P3 · `caminar_sur` (6 cuadros en 1 fila, `8.0 FPS`):**
  > `Edit the EXACT front-facing character from Image 1 into a single horizontal 6-frame classic SNES JRPG walk-DOWN (South) cycle on solid flat #FF00FF magenta background: Frame 1 left foot plant, Frame 2 passing, Frame 3 right step lift, Frame 4 right foot plant, Frame 5 passing, Frame 6 loop transition. Identical 24x40 proportions, 14 colors, crisp 1px dark outline, NO ground shadow, NO text.`
- **Lote P4 · `caminar_norte` (6 cuadros en 1 fila, `8.0 FPS`):**
  > `Edit the EXACT back-facing character from Image 1 (showing tan backpack with bedroll and copper antenna) into a single horizontal 6-frame classic SNES JRPG walk-UP (North) cycle on solid flat #FF00FF magenta background: 6 balanced stride beats matching Frame 1 and Frame 4 foot plants. Identical 24x40 proportions, 14 colors, crisp 1px dark outline, NO ground shadow, NO text.`
- **Lote P5 · `caminar_este` (6 cuadros en 1 fila, `8.0 FPS`, `caminar_oeste` se deriva o se genera aparte):**
  > `Edit the EXACT right-facing profile character from Image 1 into a single horizontal 6-frame classic SNES JRPG walk-RIGHT (East) cycle on solid flat #FF00FF magenta background: Frame 1 right foot heel plant, Frame 2 passing, Frame 3 push-off, Frame 4 left foot heel plant, Frame 5 passing, Frame 6 loop. Identical 24x40 proportions, 14 colors, crisp 1px dark outline, NO ground shadow, NO text.`
- **Lote P6 · `caminar_oeste` (6 cuadros en 1 fila, `8.0 FPS`):**
  > `Edit the EXACT character from Image 1 facing LEFT (West profile) into a single horizontal 6-frame classic SNES JRPG walk-LEFT (West) cycle on solid flat #FF00FF magenta background: Frame 1 left foot plant, Frame 2 passing, Frame 3 push-off, Frame 4 right foot plant, Frame 5 passing, Frame 6 loop. Identical 24x40 proportions, 14 colors, crisp 1px dark outline, NO ground shadow, NO text.`
- **Lote P7 · `radio` (5 cuadros @ 5 FPS):**
  > `Edit the EXACT front three-quarter character from Image 1 into a single horizontal 5-frame RADIO CHECK strip on solid flat #FF00FF magenta background: Frame 1 reaches for hip meter, Frame 2 lifts brass analog meter to chest, Frame 3 adjusts dial listening intently, Frame 4 holds reading, Frame 5 returns meter to hip. Identical 24x40 proportions, 14 colors, NO ground shadow, NO text.`
- **Lote P8 · `interaccion` (5 cuadros @ 7 FPS):**
  > `Edit the EXACT character from Image 1 into a single horizontal 5-frame INTERACTION strip on solid flat #FF00FF magenta background: Frame 1 leans forward slightly, Frame 2 reaches hand out toward door/console, Frame 3 presses/inspects (peak contact), Frame 4 pulls hand back, Frame 5 returns to idle. Identical 24x40 proportions, 14 colors, NO ground shadow, NO text.`
- **Lote P9 · `sorpresa` (5 cuadros @ 7 FPS):**
  > `Edit the EXACT character from Image 1 into a single horizontal 5-frame SURPRISE / STARTLE strip on solid flat #FF00FF magenta background: Frame 1 alert look, Frame 2 jumps slightly back with wide surprised eyes and raised shoulders, Frame 3 steadies goggles on helmet, Frame 4 cautious brace, Frame 5 settles. Identical 24x40 proportions, 14 colors, NO ground shadow, NO text.`
- **Lote P10 · `victoria` (6 cuadros @ 6 FPS):**
  > `Edit the EXACT character from Image 1 into a single horizontal 6-frame VICTORY emote strip on solid flat #FF00FF magenta background: Frame 1 relieved smile, Frame 2 pumps fist upward cheerfully, Frame 3 confident grin adjusting goggles, Frame 4 cheerful bounce, Frame 5 proud hold, Frame 6 warm smile settling. Identical 24x40 proportions, 14 colors, NO ground shadow, NO text.`
- **Lote P11 · `dano` (4 cuadros @ 7 FPS):**
  > `Edit the EXACT character from Image 1 into a single horizontal 4-frame HURT / DAMAGE strip on solid flat #FF00FF magenta background: Frame 1 flinches sharply back, Frame 2 winces shielding face with gloved forearm, Frame 3 stumbles back, Frame 4 regains steady stance. Identical 24x40 proportions, 14 colors, NO ground shadow, NO text.`
- **Lote P12 · `derrota` (5 cuadros @ 5 FPS):**
  > `Edit the EXACT character from Image 1 into a single horizontal 5-frame DEFEAT strip on solid flat #FF00FF magenta background: Frame 1 knees buckle, Frame 2 drops to one knee holding helmet, Frame 3 sinks down exhausted, Frame 4 one hand resting on ground head bowed, Frame 5 slumped still pose. Identical 24x40 proportions, 14 colors, NO ground shadow, NO text.`
