# 06 · Contrato de animación y sincronización audiovisual

**Destinatarios:** Astra (animación) y Antigravity (audio). **Consulta:** Nicolain (reglas del combate: `turno_resuelto`). **Aprueba:** Mateo.
Fuentes de verdad: `assets/art_char_01/cartografo/acciones.tres`, `assets/art_enm_02/confinado.tres`, [AUD-02](../audio/AUD-02-arquitectura-y-sincronia.md) y `scripts/audio_partida.gd`.

## 1. Principios

0. **Si se sustituye un sprite** (p. ej. el Confinado, [04 §3](04-contrato-personajes.md#3-el-confinado--5666)), los **cuadros por animación, los FPS y los cuadros de marca se conservan**. Así el audio sigue sincronizado sin cambios; si el arte necesita otros tiempos, se avisa a Antigravity antes.

1. **El sprite aprobado manda sobre el audio.** El audio se sincroniza al cuadro; el cuadro **no** se mueve para encajar un sonido.
2. Cambiar el número de cuadros, el orden o los FPS de una animación aprobada **rompe las marcas de audio**. Cualquier cambio de animación obliga a avisar a Antigravity por el PR antes de fusionarse.
3. Nicolain resuelve el resultado (`turno_resuelto`); el arte lo **presenta** y el audio lo **acompaña**. Ninguna de las dos capas decide el resultado.
4. Tiempos en ms a partir del primer cuadro del clip: `ms = cuadro × (1000 / FPS)`.

## 2. Tiempos existentes

### Ingeniero (Cartógrafo A, 24×40)

| Ciclo | FPS | Cuadros | Duración del ciclo | Marcas de audio acordadas (AUD-02) |
|---|---|---|---|---|
| reposo (×4 rumbos) | 1,5 | 2 | ≈1 333 ms | — |
| caminar (×4 rumbos) | 8 | 6 | 750 ms | cuadros **0 y 3** → 0 ms y 375 ms (paso) |
| radio | 5 | 5 | 1 000 ms | cuadro **0** (alzar medidor) y cuadro **2** a 400 ms (barrido `SON-03`) |
| interacción | 7 | 5 | ≈714 ms | cuadro **2** ≈286 ms (roce) |
| sorpresa | 7 | 5 | ≈714 ms | sin marca en AUD-02 |
| victoria | 6 | 6 | 1 000 ms | sin marca en AUD-02 |
| daño | 7 | 4 | ≈571 ms | sin marca en AUD-02 |
| derrota | 5 | 5 | 1 000 ms | sin marca en AUD-02 |

### El Confinado (56×66)

| Animación | FPS | Cuadros | Marca (`marca_audio(evento, cuadro)`) |
|---|---|---|---|
| reposo | 5,56 | 4 | — (bucle) |
| preparación | 11,11 | 3 | `preparacion`, 0 → 0 ms |
| ataque | 15,38 | 4 | `contacto`, **cuadro 1** → +65 ms |
| daño | 11,76 | 3 | `dano`, 0 |
| defensa | 10,53 | 3 | `defensa`, 0 |
| impulso | 13,33 | 3 | `impulso`, 0 |
| derrota | 8,33 | 4 | `aro_suelo`, **cuadro 3** → +360 ms |
| victoria | 8,33 | 3 | `victoria`, 0 |
| retirada | 10 | 4 | `retirada`, 0 |

> Estos tiempos son los **vigentes y aprobados**. Si Antigravity detecta una diferencia entre esta tabla y los `.tres`, **manda el `.tres`** y se corrige este documento.

## 3. Contrato de animación (Astra)

| Regla | Detalle |
|---|---|
| Rejilla | La del personaje; **no cambia** entre cuadros ni entre animaciones |
| Pivote | Constante en toda la hoja (Ingeniero (12,40); Confinado (28,66)) |
| Pies | Verificar contacto, apoyo y caída: el pie no se desliza en reposo |
| Anticipación y recuperación | Duraciones distintas para anticipación, contacto y recuperación (ART-CHAR-01); el contacto es el cuadro más corto |
| Silueta | Cada pose se distingue en negro sólido |
| Accesorios | Mochila y antena (Ingeniero), aro y lona (Confinado) con retardo de una exposición respecto al torso |
| Bucles | Solo reposo y caminar; el resto son de una sola pasada con cuadro final estable |
| Efectos (VFX) | Sin semitransparencia nueva, sin destellos ni vibración sobre PV, dados o energía (DIR-01). Rejilla y paleta de VFX: `PRP` · VV (hoy: efectos de Sprite Fusion, MIT) |

## 4. Contrato de sincronía (Antigravity)

| Regla | Detalle |
|---|---|
| Fuente del evento | `marca(evento, cuadro)` de `scripts/audio_partida.gd`, `marca_audio` de `actores.gd` y `frame_changed` del `AnimatedSprite2D` |
| Sin duplicación | Los eventos de `turno_resuelto` ya sonorizados por Nicolain (`dado`, `impacto_golpe`, `impacto_metal`, `acierto`, `derrota`) **no se repiten**; el audio añade capas de movimiento |
| Cancelación | Una tirada rápida, retirada o reinicio corta las colas pendientes |
| Identidad | Sin voz ni rasgos humanos en el Confinado (ART-D13, DEC-19) |
| Instrumental | SIA y UTOPIA suenan distinto según 02 §5 (contraste `APR`, PR #27) |
| Tema principal | **No** se elige uno: se conservan los 14 WAV y 14 OGG de AUD-01 y se varía su uso (acta 10-dic) |

## 5. Ficha de sincronía (la entrega mínima de arte para que audio trabaje)

Por cada animación nueva o modificada:

| Campo | Ejemplo |
|---|---|
| Evento del motor | `contacto` |
| Actor | Confinado |
| Clip | `ataque` |
| Cuadro (desde 0) | 1 |
| Tiempo relativo (ms) | 65 |
| Política de interrupción | cancela `preparacion`; no cancela `dano` |
| Momento de cierre | tras el último cuadro (260 ms) |

## 6. Entregable y criterio de aceptación

| Entregable | Responsable | Criterio |
|---|---|---|
| Ficha de sincronía por animación nueva/cambiada | Astra | Todos los campos de §5 |
| Aviso de cambio de tiempos en el PR | Astra | Antes de pedir revisión |
| Capas de audio por marca | Antigravity | Disparadas en el cuadro indicado ±1 cuadro de tolerancia |
| Prueba repetible de la partida con audio | Ambos | Hace pasar P0 y registra eventos y cuadros; capturas y registro adjuntos |
