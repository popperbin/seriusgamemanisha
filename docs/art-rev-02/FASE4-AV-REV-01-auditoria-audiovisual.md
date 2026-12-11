# Fase 4 · AV-REV-01 — Auditoría y homologación audiovisual

- **Base auditada:** `cf9ffb7954b79f7d210706a568ee09da5a3c292a`
- **Biblioteca verificada:** **51 pistas OGG intactas** (14 de `assets/audio/aud_01/ogg/` + 37 de `assets/audio/aud_02/ogg/`) + 7 pistas legadas de Nicolain en `assets/audio/juego/`.
- **Principios respetados:**
  1. **Cero regeneración innecesaria de audio:** las 51 pistas de AUD-01/AUD-02 están completas y son plenamente reutilizables; los 14 hallazgos abajo se resuelven mediante sincronización, mezcla/buses y respuesta visual pixel art (integración coordinada con Astra).
  2. **Contrato de animación intacto:** se conservan sin cambios las marcas `contacto` (cuadro `1`, `+65 ms` desde `ataque`) y `aro_suelo` (cuadro `3`, `+360 ms` desde `derrota`).
  3. **Reglas de combate y escenas oficiales intocadas** en esta rama.

---

## 1. Auditoría por categoría (9 áreas exigidas)

### 1.1 Pisadas
- **Estado actual en `cf9ffb7`:** `assets/art_char_01/cartografo/acciones.tres` corre `caminar_*` a `8.0 FPS` (`125 ms/cuadro`, 6 cuadros). `scripts/mapa.gd:24-27` emite `pisada(&"paso", frame)` en los cuadros `0` y `3` (`0 ms` y `375 ms`), alternando `aud02_sfx_paso_tierra_a/b` en exterior (`audio_partida.gd:50`).
- **Hallazgos:**
  1. Al pasar de `reposo_*` a `caminar_*`, `AnimatedSprite2D` entra ya en `frame = 0` sin emitir `frame_changed`, por lo que la primera pisada tarda **375 ms** en escucharse.
  2. `aud02_sfx_paso_hormigon_a/b` están en el catálogo pero nunca suenan durante la retirada del Cartógrafo en Contención (`actores.gd:140` reproduce `caminar_oeste` sin conectar `frame_changed` a `pisada`).
  3. No existe variación de altura (`pitch_scale`) ni respuesta visual en el suelo.
- **Propuesta (sin regenerar audio):**
  - Emitir el primer paso al iniciar `caminar_*` (con cooldown mínimo `160 ms` para evitar doble disparo al girar) y aplicar `pitch_scale` aleatorio leve (`0.96–1.04`) en `_sfx_pasos`.
  - Añadir micro-partícula pixel art de polvo en los pies al pisar (`2×2 px`, 3 cuadros, color arena `#BBA982` en tierra / acero `#697A73` en hormigón, rejilla entera).

### 1.2 Impactos y daño
- **Estado actual en `cf9ffb7`:** `scripts/dados/capa_dados.gd:137-142` reproduce `SONIDO_METAL`/`SONIDO_GOLPE` y dispara `_resaltar_impacto` en **t = 0 ms** (al pulsar el botón), mientras `scenes/arte/contencion/actores.gd:105-115` encadena `impulso` (`225 ms`) → `preparacion` (`270 ms`) → `ataque` cuadro `1` (`+65 ms`, señal `contacto`).
- **Hallazgos:**
  3. **Desfase audiovisual de 335–560 ms en golpe del Confinado:** el sonido de impacto de `capa_dados.gd` (`impacto_metal.ogg`) y el destello rojo de UI ocurren mucho antes de que el brazo del Confinado alcance el cuadro `1` (`contacto`) y de que suene `aud02_sfx_confinado_contacto.ogg`.
  4. `scenes/arte/contencion/pulso.gd:20-26` dibuja 5 líneas vectoriales con `Vector2.from_angle` y `draw_arc`, generando trazos sub-píxel que rompen el lenguaje pixel art de `320×180 ×4`.
- **Propuesta (conservando `contacto` y reglas de `capa_dados.gd`):**
  - Mantener `marca_audio(&"contacto", 1)` como ancla maestra del impacto físico.
  - Reemplazar las líneas vectoriales de `pulso.gd` por un sprite/dibujo pixel art cuantizado a píxeles enteros (`320×180`): chispas cuadradas (`2×2` y `3×3 px`, ámbar `#F1CB7E` y cobre `#C4844E`, 4 cuadros) + 1 cuadro de destello claro (`modulate`) en el sprite golpeado + micro-retroceso de `1–2 px` enteros del actor (sin vibrar dados, PV, energía ni foco, conforme a DIR-01 v1.0).
  - Coordinar con Astra/Nicolain si el sonido de resultado de `capa_dados.gd` puede sincronizarse al cuadro `contacto` (o bajar su ataque inicial frente a `aud02_sfx_confinado_contacto.ogg`) sin tocar las reglas de tirada.

### 1.3 Preparación del ataque
- **Estado actual en `cf9ffb7`:** `preparacion` dura `270 ms` (3 cuadros a `11.111 FPS`) y dispara `aud02_sfx_confinado_preparacion.ogg` en cuadro `0` (`actores.gd:110`).
- **Hallazgo:** el sonido transmite claramente tensión de lona y carga hidráulica del manómetro, pero en pantalla no hay ningún refuerzo visual en la válvula/esfera del manómetro.
- **Propuesta pixel art:** durante los `270 ms` de `preparacion`, emitir 2–3 píxeles de vapor claro (`#DDC79A` / `#BBA982`, subiendo `1 px/cuadro` desde la manguera del manómetro) y un pulso ámbar/cobre discreto en el borde del manómetro, anticipando el golpe del cuadro `contacto`.

### 1.4 Impulso y defensa
- **Estado actual en `cf9ffb7`:**
  - `impulso`: `225 ms` (3 cuadros a `13.333 FPS`), `heroe.play("radio")`, `pulso.iniciar(Vector2(81,103), true)` + `aud02_sfx_combate_impulso.ogg`.
  - `defensa` (empate): `285 ms` (3 cuadros a `10.526 FPS`), `heroe.play("sorpresa")` + `aud02_sfx_combate_empate.ogg`.
- **Hallazgos:**
  5. En `impulso`, `heroe.play("radio")` (5 FPS = `1000 ms`) se corta a los `225 ms` (solo se ve 1 cuadro); y el punto `Vector2(81, 103)` queda ligeramente alto respecto al medidor de cadera.
  6. En `defensa` (empate), **no existe ningún VFX** que acompañe visualmente a `aud02_sfx_combate_empate.ogg`.
- **Propuesta pixel art:**
  - En `impulso`: onda pixel art en cruz/arco cuantizado verde SIA (`#A1BF82` + centro `#E2E6CF`, 3 cuadros) centrada en el medidor del Cartógrafo (`(84, 108)`).
  - En `defensa`: añadir destello vertical sobrio de contención/bloqueo (`4×10 px` en acero `#697A73` y arena `#BBA982`, 3 cuadros) entre ambos combatientes.

### 1.5 Victoria y derrota
- **Estado actual en `cf9ffb7`:** en `actores.gd:136-144`, al ganar el jugador se reproduce `derrota` del Confinado (`4 cuadros @ 8.333 FPS = 480 ms`, con marca `aro_suelo` en cuadro `3` a **+360 ms**) y `victoria` del Cartógrafo (`6 cuadros @ 6.0 FPS = 1000 ms`). Luego `tween_interval(0.5)` emite `cierre_visual` a los **500 ms**, y `flujo.gd:437` llama `audio.contexto("resultado")`.
- **Hallazgos críticos:**
  7. **Corte prematuro de `aro_suelo` y del gesto `victoria`:** `audio.contexto("resultado")` invoca `cancelar_combate()` (`audio_partida.gd:21`) a los **500 ms**, lo que **corta `aud02_sfx_confinado_aro_suelo.ogg` apenas 140 ms después de empezar** (amputando el 2.º y 3.º rebote de la abrazadera metálica sobre el hormigón) y trunca a la mitad la animación `victoria` del Cartógrafo (`1000 ms`).
  8. **Silencio en pantalla `"resultado"`:** `audio_partida.gd:45-47` no incluye `"resultado"` en ningún caso del `match`, cayendo en `_:` y silenciando música y ambiente justo al abrir el panel de resultado de cada instalación.
- **Propuesta (conservando `aro_suelo` @ +360 ms sin regenerar audio):**
  - Ampliar el margen de `cierre_visual` en `actores.gd:143` de `0.5 s` a **`1.15 s`** para `victoria` (y `0.85 s` para `derrota`), o evitar `cancelar_combate()` al entrar a `"resultado"`, permitiendo escuchar íntegros los 3 rebotes de `aro_suelo` y completar el gesto `victoria` del Cartógrafo.
  - Mantener en `"resultado"` una cama suave (`aud02_mus_ingeniero_motivo` a −6 dB o el ambiente de la instalación) en lugar de silencio absoluto.

### 1.6 Transiciones
- **Estado actual en `cf9ffb7`:** `flujo.gd:58-65` sustituye pantallas de golpe (`limpiar()`), mientras `orquestador_aud02.gd` realiza crossfades de `0.4–0.85 s` y dispara `aud02_trans_entrada_bunker.ogg` / `aud02_trans_salida_exterior.ogg`.
- **Hallazgo:** el corte visual instantáneo desentona con el fundido sonoro y el cierre hidráulico de `entrada_bunker`.
- **Propuesta pixel art:** añadir un fundido visual breve (`200 ms`, 4 pasos discretos de opacidad hacia carbón `#182322`) coordinado con `entrada_bunker` / `salida_exterior`, sin perder el foco de teclado ni retrasar las pruebas automáticas.

### 1.7 Interacción con inventario (Mochila)
- **Estado actual en `cf9ffb7`:** `audio_partida.gd:38-44` conecta correctamente `aud02_mus_ingeniero_motivo`, `aud02_ui_mochila_abrir.ogg` y `aud02_ui_mochila_cerrar.ogg`. `flujo.gd:207-231` renderiza iconos planos blancos (`assets/parejas/*.png`, Game-icons.net) sin foco ni micro-animación.
- **Propuesta:** al integrar los iconos pixel art homologados (`Mochila`, `Radio`, `Botiquín` y suministros a `32×32` / `64×64` en Fase 3/5), añadir resalte de celda en ámbar `#EFC27A` (borde entero de `2 px`) con `aud02_ui_foco.ogg` y confirmación breve en recuperación de suministros del Almacén.

### 1.8 Radio y controles
- **Estado actual en `cf9ffb7`:** `flujo.gd:197-203` pulsa el botón `Radio · N sin leer` en ámbar cada `0.9 s`. `flujo.gd:266-318` gestiona `radio()` y `escuchar()`.
- **Hallazgos críticos:**
  9. **`aud02_ui_radio_aviso.ogg` nunca se dispara en partida:** está registrado en `orquestador_aud02.gd:67` (`&"aviso"`), pero `flujo.gd:200-203` solo crea el tween visual y nunca llama `audio.reproducir_sintonia(&"aviso")` cuando aumenta el contador de mensajes sin leer.
  10. **Corte de ambiente al abrir un mensaje (`pantalla = "mensaje"`):** `flujo.gd:286` llama `abrir("mensaje", ...)`, que cae en `_:` en `audio_partida.gd:45-47` y detiene `sia_espera` y la música. Si la línea pertenece al `"ingeniero"` (sin entrada en `FIRMAS`), la escena queda completamente muda.
  11. **Sincronía incompleta en `mostrar_gesto("radio")`:** `flujo.gd:107-108` dispara `medidor_alzar` en cuadro `0`, pero no dispara `sintonia_barrido_son03.ogg` en cuadro `2` (`400 ms`) como especifica el contrato de `AUD-02-arquitectura-y-sincronia.md:85`.
- **Propuesta:**
  - Disparar `audio.reproducir_sintonia(&"aviso")` 1 vez al regresar al exterior con mensajes nuevos sin leer, sincronizado con el primer pulso ámbar del icono pixel art del Medidor de campo.
  - Conservar `sia_espera` (o cama sutil a −4 dB) en `pantalla == "mensaje"` para emisores sin firma propia, respetando el silencio intencional del epílogo (`E01` → `epilogo_silencio` → `refugio_07`).
  - Conectar el cuadro `2` de `radio` con un barrido visual breve de la aguja roja en `scenes/ui/dial.gd`.

### 1.9 Ambientación de instalaciones y mezcla global
- **Hallazgos críticos de mezcla (`default_bus_layout.tres` vs `buses_matnichan.tres`):**
  12. **El limitador `AudioEffectLimiter` (`ceiling_db = -0.5`) de `AUD-02` nunca se activa en `cf9ffb7`:** `orquestador_aud02.gd:101` condiciona `aplicar_layout_buses()` a `AudioServer.get_bus_index(&"Efectos") == -1`, pero `default_bus_layout.tres` ya define `Efectos` sin ningún limitador en `Master`.
  13. **Desbalance de niveles respecto al diseño de `AUD-02`:** en `default_bus_layout.tres`, `Musica` está en `−10 dB` (vs `−4 dB`), `Ambiente` en `−12 dB` (vs `−7 dB`), `Radio` en `−7 dB` (vs `−1.5 dB`) y `Efectos` en `−3 dB` (vs `−1 dB`), lo que deja música y ambientes excesivamente enterrados frente a los golpes legados de `capa_dados.gd` y `tablero.gd` (donde `SONIDO_ERROR` y `SONIDO_VICTORIA` además aplican `+7.0 dB` en `tablero.gd:186,248`).
  14. **Partículas ambientales apagadas en Contención:** `actores.gd:22` desactiva `ParticulasContencion.emitting = false`.
- **Propuestas (respetando lenguaje pixel art y DIR-01 v1.0):**
  - Añadir `AudioEffectLimiter` (`ceiling_db = -0.5 dB`) al bus `Master` de `default_bus_layout.tres` (sin romper los nombres `Musica`, `Ambiente`, `Radio`, `Efectos` usados por las pruebas WASAPI de Astra) y reequilibrar niveles sugeridos: `Musica −6.0 dB`, `Ambiente −8.5 dB`, `Radio −3.5 dB`, `Efectos −2.0 dB` (bajando el `+7.0 dB` excesivo de `tablero.gd`).
  - Reactivar ambientación pixel art discreta (`1×1` / `2×2 px`, `TEXTURE_FILTER_NEAREST`, movimiento lento a rejilla entera) coherente con la paleta de luz de DIR-01 v1.0 y las pistas ambientales de AUD-02:
    - **Exterior (`aud02_amb_exterior_viento`):** motas esporádicas de polvo/llovizna diagonal (`#BBA982` / `#697A73`, baja opacidad).
    - **Almacén (`aud02_amb_almacen`, luz ámbar):** partículas cálidas de polvo en haz ámbar y gota ocasional en esquina.
    - **Laboratorio (`aud02_amb_laboratorio`, luz verde-azul):** parpadeo discreto de 1–2 LEDs de consola (`#A1BF82` / `#697A73`) sincronizable con el pulso calmado de los relés.
    - **Contención (`contencion_ambiente_boceto`, rojo de emergencia):** pulso lento de baliza roja en los bordes del corredor (`0.35 Hz`, fuera de dados/PV/energía) y esporas/ceniza pixel art de `1×1 px` tras los actores.

---

## 2. Resumen de acciones propuestas para coordinación con Astra

| Prioridad | Área | Cambio técnico propuesto (integración Astra) | ¿Regenera audio? | ¿Altera contrato `contacto`/`aro_suelo`? |
|---|---|---|---|---|
| **P0** | Victoria / `aro_suelo` | Subir espera de `cierre_visual` a `1.15 s` y no cortar `_sfx_combate` al pasar a `"resultado"` | No | No (lo protege) |
| **P0** | Mezcla / Master | Añadir `AudioEffectLimiter (-0.5 dB)` a `Master` en `default_bus_layout.tres` y recalibrar buses | No | No |
| **P1** | Radio / Aviso | Disparar `audio.reproducir_sintonia(&"aviso")` en `flujo.gd` al aparecer mensajes sin leer + mantener cama en `"mensaje"` | No | No |
| **P1** | Impactos / VFX | Sustituir trazos vectoriales de `pulso.gd` por chispas pixel art en rejilla entera + alinear respuesta visual al cuadro `contacto` | No | No |
| **P1** | Pisadas | Disparar paso inicial al empezar `caminar_*` + micro-pitch `0.96–1.04` + polvo pixel art `2×2 px` | No | No |
| **P2** | Preparación / Defensa | Añadir vapor pixel art en manómetro (`preparacion`) y bloqueo vertical acero (`defensa`) | No | No |
| **P2** | Transiciones / Ambiente | Fundido cuantizado `200 ms` + partículas pixel art discretas por instalación (`NEAREST`, sin vibrar HUD) | No | No |
