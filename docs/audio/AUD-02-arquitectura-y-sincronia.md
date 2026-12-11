# AUD-02 · Arquitectura sonora contextual, buses y contrato para INT-02

**Responsable:** Antigravity (`AUD-02`, issue #32)  
**Coordinación directa:** Astra (`INT-02`, issue #31), Claude (`NAR-01`–`NAR-03`), Chanty y Nicolain  
**Rama:** `audio/aud-02` (basada en PR #27 `audio/aud-01`, sin modificar ni fusionar la candidata académica `8522b19`)

---

## 1. Principio de conservación y evolución motívica

Por orden de dirección del 10-dic-2026 ([acta audiovisual `71d331e`](https://github.com/popperbin/seriusgamemanisha/commit/71d331e856ac94b5df8df8f58c4536d951c209cb)):
1. **Se conservan íntegramente los 14 maestros WAV y 14 OGG de `AUD-01` (`assets/audio/aud_01/`).** Ningún archivo de PR #27 ha sido sobrescrito ni descartado.
2. **No se elige todavía un tema principal oficial único** (decisión pendiente de Mateo). En su lugar, `OrquestadorAud02` rota y contextualiza P3, P1 y P2 en el menú/inicio, y reutiliza las direcciones `dir_A`, `dir_B` y `dir_C` como variaciones reales dentro del juego.
3. **Coherencia del motivo «Última Señal» (`D4–A4–Bb4–A4–F4–E4–D4`):**

| Contexto / Emoción | Recurso OGG principal | Tratamiento del motivo y función |
|---|---|---|
| Menú principal (rotación abierta) | `tema_principal_p3_sintesis`, `p1_camara`, `p2_analogico` *(AUD-01)* | Conserva las tres propuestas presentadas para revisión sin fijar una única versión oficial. |
| Introducción («Aquí estación central SIA...») | `intro_llamada_boceto` *(AUD-01)* | Portadora analógica, firma de SIA y aparición temprana del motivo del Ingeniero. |
| Exterior · Exploración | `aud02_mus_exterior_exploracion` + `aud02_amb_exterior_viento` | C + A: frases espaciadas en madera y piano sobre viento húmedo y agua; deja hueco para pasos y Sintonía. |
| Mochila / Archivo de personajes | `aud02_mus_ingeniero_motivo` | Reducción íntima de taller (piano de fieltro, cuerda pulsada, tictac suave). |
| Almacén (ámbar · parejas) | `aud02_mus_almacen_pulso` + `aud02_amb_almacen` | Ostinato discreto + ventilación tibia y gotera; no distrae en memoria visual. |
| Laboratorio (verde · rompecabezas) | `aud02_mus_laboratorio_pulso` + `aud02_amb_laboratorio` | Modo suspendido con pings de osciloscopio sobre zumbido de CRT y relés. |
| Contención · Antesala | `dir_C_ambiental_melancolico` *(AUD-01)* + `contencion_ambiente_boceto` *(AUD-01)* | Reutiliza Dirección C y el boceto aprobado de Contención para preparar la compuerta sin revelar origen humano. |
| Contención · Combate y El Confinado | `aud02_mus_combate_confinado` + `contencion_ambiente_boceto` | Inversión sombría del motivo a 100 BPM en bajo de válvula y percusión metálica; **sin voz ni rasgos humanos**. |
| Victoria de expedición | `aud02_mus_victoria_estacion` | Resolución cálida y contenida hacia Re mayor (sin fanfarria triunfalista). |
| Derrota de expedición | `aud02_mus_derrota_expedicion` | Caída de cinta en Re menor y estática fría, sin melodrama. |
| Epílogo («Era una grabación») | `aud02_mus_epilogo_silencio` | Firma de SIA apagándose con clic de cinta y vacío antes de que el Ingeniero hable. |
| Respuesta de Refugio 07 (`07.0`) | `aud02_mus_refugio07_respuesta` | Variante más luminosa y desnuda del motivo («esperanza pequeña sin certeza», anonimato intacto). |
| Espera SIA / UTOPIA | `sia_espera_bucle` / `utopia_espera_bucle` *(AUD-01)* | Disponibles en `OrquestadorAud02` para salas, archivos históricos o futuros terminales. |

---

## 2. Arquitectura de buses, niveles y mezcla

El recurso [buses_matnichan.tres](../../assets/audio/aud_02/buses_matnichan.tres) define seis buses en Godot 4.7.2 (`GL Compatibility` Windows y Web):

| Bus | Ganancia base | Destino | Efectos | Rol en mezcla |
|---|---|---|---|---|
| `Master` | 0,0 dB | Salida | `AudioEffectLimiter` (`ceiling_db = -0.5`) | Protección anti-clipping al sumar música, ambiente y varios SFX simultáneos. |
| `Musica` | −4,0 dB | `Master` | — | Temas principales y variaciones contextuales (con crossfade doble `MusicaA/MusicaB` de 0,4–0,85 s). |
| `Ambiente` | −7,0 dB | `Master` | — | Camas continuas de viento, ductos, CRT y compuerta (con crossfade doble `AmbienteA/AmbienteB`). |
| `SFX` | −1,0 dB | `Master` | — | Pasos del Cartógrafo, transiciones de búnker y capas sincronizadas del Confinado. |
| `UI` | −2,5 dB | `Master` | — | Foco de teclado, botones, mochila y papel de expediente. |
| `Sintonia` | −1,5 dB | `Master` | — | Avisos, barrido de dial `SON-03`, firmas `SIA` / `UTOPIA`, emergencia `55.5`, `--.-` y `07.0`. |

---

## 3. Contrato de eventos y sincronización para `INT-02`

El módulo listo para instanciar o copiar en `INT-02` es [orquestador_aud02.gd](../../assets/audio/aud_02/orquestador_aud02.gd).

- **Compatibilidad directa con `scripts/audio_partida.gd` de `INT-02` (PR #35):**
  - Llamar a `orquestador.conectar_audio_partida(flujo.audio)` suscribe automáticamente `flujo.audio.marca(evento, cuadro)` mediante `al_marca_int02(...)`:
    - `marca(&"paso", 0|3)` alterna pasos en tierra (`exterior`) u hormigón (`almacen`/`laboratorio`/`contencion`).
    - `marca(&"contacto", 1)`, `marca(&"aro_suelo", 3)`, `impulso`, `preparacion`, `dano`, `defensa`, `victoria` y `retirada` disparan los SFX sincronizados del Confinado.
  - **Compatibilidad automática de buses:** si `INT-02` conserva su `default_bus_layout.tres` (`Master`, `Musica`, `Ambiente`, `Radio`, `Efectos`), `OrquestadorAud02` respeta ese layout y enruta `SFX`/`UI` a `Efectos` y `Sintonia` a `Radio` automáticamente (sin pisar los volúmenes calibrados por Astra).

### A. `ART-ENM-02` — Combate en Contención (`Interfaz/EscenaActores`)

Conectar `actores.marca_audio.connect(orquestador.al_marca_combate)` y `dados.reiniciar` / `abandono` a `orquestador.cancelar_combate()`.

**Regla de no duplicación con Nicolain:** `capa_dados.gd` ya reproduce `dado.ogg` (tirada) y `impacto_golpe.ogg`, `impacto_metal.ogg`, `acierto.ogg`, `derrota.ogg` al resolverse `turno_resuelto`. El orquestador **no repite** esos eventos; aporta exclusivamente las capas de movimiento y presencia del Confinado:

| Señal `marca_audio(evento, cuadro)` | Momento exacto (desde entrada al clip) | Archivo OGG | Comportamiento |
|---|---|---|---|
| `impulso`, `0` | 0 ms (ventana 225 ms) | `aud02_sfx_combate_impulso.ogg` | Pulso capacitivo del Medidor de campo. |
| `preparacion`, `0` | 0 ms (270 ms) | `aud02_sfx_confinado_preparacion.ogg` | Tensión de lona y carga hidráulica. |
| `ataque`, `0` | 0 ms | *(sin sonido en cuadro 0)* | Espera al cuadro de impacto real para no adelantarse al golpe. |
| `contacto`, `1` | **+65 ms** desde `ataque` | `aud02_sfx_confinado_contacto.ogg` | Choque del brazo en cabestrillo; complementa sin tapar el sonido de Nicolain. |
| `dano`, `0` | 0 ms (255 ms) | `aud02_sfx_confinado_dano.ogg` | Sacudida de cobre y lona (sin voz humana). |
| `defensa`, `0` | 0 ms (285 ms) | `aud02_sfx_combate_empate.ogg` | Afirmado mutuo y sujeción de correa. |
| `derrota`, `0` | 0 ms | *(silencio de caída del torso)* | Deja espacio para la marca metálica a los 360 ms. |
| `aro_suelo`, `3` | **+360 ms** desde `derrota` | `aud02_sfx_confinado_aro_suelo.ogg` | Tres rebotes de abrazadera metálica sobre hormigón. |
| `victoria`, `0` | 0 ms (360 ms) | `aud02_sfx_confinado_victoria_alza.ogg` | Fuelle neumático ambiguo cuando el Confinado se yergue. |
| `retirada`, `0` | 0 ms (400 ms) | `aud02_sfx_combate_retirada.ogg` | Giro y dos pasos de retroceso en hormigón. |

**Cancelación:** `al_marca_combate` detiene `_sfx_combate` antes de disparar un nuevo evento; ante una tirada rápida, retirada o reinicio, `cancelar_combate()` corta cualquier cola inmediatamente.

### B. `ART-UI-01` — Cartógrafo, Interfaz y Sintonía

| Origen en escena | Cuadro / Señal | Llamada en `OrquestadorAud02` | Recurso OGG |
|---|---|---|---|
| `Cartografo.frame_changed` (`caminar_*`) | Cuadros **0 y 3** (**0 ms y 375 ms**) si hay desplazamiento | `al_cuadro_cartografo(anim, frame, en_movimiento, "earth"\|"concrete")` | `aud02_sfx_paso_tierra_a/b` o `paso_hormigon_a/b` |
| `Cartografo.frame_changed` (`radio`) | Cuadro **0** (0 ms) y cuadro **2** (400 ms) | `al_cuadro_cartografo(&"radio", 0, ...)` + `reproducir_sintonia(&"barrido")` en cuadro 2 | `aud02_sfx_medidor_alzar` + `sintonia_barrido_son03` |
| `Cartografo.frame_changed` (`interaccion`) | Cuadro **2** (~286 ms) | `al_cuadro_cartografo(&"interaccion", 2, ...)` | `aud02_sfx_interaccion_roce` |
| Botones y navegación | `Control.focus_entered` / `Button.pressed` | `reproducir_ui(&"foco")` / `reproducir_ui(&"confirmar")` | `aud02_ui_foco` / `aud02_ui_confirmar` |
| Mochila y documentos | Abrir / cerrar / leer D01–D03 | `reproducir_ui(&"mochila_abrir"\|"mochila_cerrar"\|"documento")` | `aud02_ui_mochila_*` / `aud02_ui_documento_papel` |
| Radio pendiente en exterior | 1 vez al subir el aviso (900 ms) | `reproducir_sintonia(&"aviso")` | `aud02_ui_radio_aviso` |
| Emisores en Sintonía | Al abrir mensaje según frecuencia | `reproducir_sintonia(&"sia_880"\|"sia_884"\|"utopia_240"\|"emergencia_555"\|"desconocida"\|"refugio_07")` | Firmas aprobadas y nuevas frecuencias |

---

## 4. Escaparate interactivo y comprobación

- **Escena F6:** [escaparate/aud_02/escaparate_aud02.tscn](../../escaparate/aud_02/escaparate_aud02.tscn) permite audicionar los **51 recursos**, probar las **12 transiciones contextuales por crossfade**, simular las **secuencias exactas de `ART-ENM-02`** (incluida cancelación) y ensayar **pasos `0/375 ms` y Sintonía (`ART-UI-01`)**.
- **Nota de compatibilidad Web (GL Compatibility / AudioServer):** todos los archivos usan OGG Vorbis a 44,1 kHz, límite de bus maestro a `−0,5 dB` y canales mono en SFX para minimizar uso de memoria en navegador (~10 MB totales para los 51 OGG).
