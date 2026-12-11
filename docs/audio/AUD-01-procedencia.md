# AUD-01 · Registro de procedencia, parámetros técnicos y QA (Fase 1)

> Todos los activos de Fase 1 en `assets/audio/aud_01/` son **creaciones originales del proyecto MATNICHAN**. No contienen música comercial, fragmentos externos, muestras con derechos inciertos ni marcas de agua de terceros.

---

## 1. Cadena de producción y reproducibilidad

| Etapa | Herramienta y versión | Configuración |
|---|---|---|
| Síntesis DSP y composición | Python `3.11.3` (`tools/audio/matnichan_dsp.py`, `tools/audio/generar_fase1.py`) | PCM 44.1 kHz, tabla de ondas + modelado físico Karplus-Strong + filtros biquad + reverberación Schroeder + solapamiento de cola para bucles sin saltos. |
| Masterización y exportación Godot | FFmpeg `9.0.2-full_build` + FFprobe `9.0.2-full_build` (`tools/audio/masterizar_fase1.py`) | Maestros WAV PCM 16-bit 44.1 kHz (excluidos de importación Godot vía `.gdignore`); derivados Godot OGG Vorbis (`libvorbis`, `-q:a 6` estéreo / `-q:a 5` mono, 44.1 kHz). |
| Verificación en motor | Godot Engine `4.7.2.stable.official` (`GL Compatibility`) | Importación headless (`AudioStreamOggVorbis`) y comprobación de carga, duración y propiedad `loop` en `escaparate/aud_01/escaparate_aud01.tscn`. |

---

## 2. Tabla de activos, métricas QA y licencias

| ID | Archivo OGG (`assets/audio/aud_01/ogg/`) | Maestro WAV (`assets/audio/aud_01/maestros/`) | Canales | Duración | Bucle | Pico WAV | RMS WAV | Salto costura | Tamaño OGG | Licencia y restricciones |
|---|---|---|---|---|---|---|---|---|---|---|
| `dir_A_jrpg_acustico` | `dir_A_jrpg_acustico.ogg` | `dir_A_jrpg_acustico.wav` | Estéreo | 24,00 s | Sí | −1,80 dBFS | −12,99 dBFS | −30,94 dBFS | 443 952 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `dir_B_retrofuturismo_industrial` | `dir_B_retrofuturismo_industrial.ogg` | `dir_B_retrofuturismo_industrial.wav` | Estéreo | 20,00 s | Sí | −1,60 dBFS | −12,58 dBFS | −38,60 dBFS | 363 486 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `dir_C_ambiental_melancolico` | `dir_C_ambiental_melancolico.ogg` | `dir_C_ambiental_melancolico.wav` | Estéreo | 24,00 s | Sí | −2,20 dBFS | −18,48 dBFS | −44,78 dBFS | 468 513 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `tema_principal_p1_camara` | `tema_principal_p1_camara.ogg` | `tema_principal_p1_camara.wav` | Estéreo | 36,00 s | Sí | −1,60 dBFS | −14,98 dBFS | −30,33 dBFS | 677 403 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `tema_principal_p2_analogico` | `tema_principal_p2_analogico.ogg` | `tema_principal_p2_analogico.wav` | Estéreo | 36,00 s | Sí | −1,60 dBFS | −13,60 dBFS | −42,53 dBFS | 637 987 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `tema_principal_p3_sintesis` | `tema_principal_p3_sintesis.ogg` | `tema_principal_p3_sintesis.wav` | Estéreo | 36,00 s | Sí | −1,50 dBFS | −14,17 dBFS | −29,13 dBFS | 717 974 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `sia_firma_son02` | `sia_firma_son02.ogg` | `sia_firma_son02.wav` | Mono | 1,15 s | No | −1,56 dBFS | −13,75 dBFS | — | 11 794 B | Original del proyecto (AUD-01); cumple `SON-02` (< 1,5 s, mono). |
| `sia_modulo_degradado` | `sia_modulo_degradado.ogg` | `sia_modulo_degradado.wav` | Mono | 1,25 s | No | −1,50 dBFS | −16,59 dBFS | — | 15 547 B | Original del proyecto (AUD-01); variante de `SON-02` para `88.4`. |
| `sia_espera_bucle` | `sia_espera_bucle.ogg` | `sia_espera_bucle.wav` | Estéreo | 16,00 s | Sí | −2,00 dBFS | −13,91 dBFS | −67,39 dBFS | 247 098 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `utopia_firma` | `utopia_firma.ogg` | `utopia_firma.wav` | Mono | 1,20 s | No | −1,71 dBFS | −11,17 dBFS | — | 10 448 B | Original del proyecto (AUD-01); firma distintiva de `24.0`. |
| `utopia_espera_bucle` | `utopia_espera_bucle.ogg` | `utopia_espera_bucle.wav` | Estéreo | 16,00 s | Sí | −2,00 dBFS | −12,54 dBFS | −39,55 dBFS | 259 111 B | Original del proyecto (AUD-01); sin restricciones de terceros. |
| `sintonia_barrido_son03` | `sintonia_barrido_son03.ogg` | `sintonia_barrido_son03.wav` | Mono | 0,78 s | No | −1,50 dBFS | −11,91 dBFS | — | 10 231 B | Original del proyecto (AUD-01); cumple `SON-03` (< 1 s, mono, distinto del Codec de MGS). |
| `intro_llamada_boceto` | `intro_llamada_boceto.ogg` | `intro_llamada_boceto.wav` | Estéreo | 20,00 s | No | −1,60 dBFS | −16,34 dBFS | — | 325 142 B | Original del proyecto (AUD-01); boceto de `05-audio.md`. |
| `contencion_ambiente_boceto` | `contencion_ambiente_boceto.ogg` | `contencion_ambiente_boceto.wav` | Estéreo | 24,00 s | Sí | −2,20 dBFS | −19,96 dBFS | −36,36 dBFS | 452 522 B | Original del proyecto (AUD-01); sin rasgos humanos para El Confinado. |

---

## 3. Reglas de uso y restricciones respetadas

- Ninguno de los 14 recursos emplea grabaciones comerciales ni sonidos protegidos.
- Los maestros WAV se conservan con `.gdignore` en `assets/audio/aud_01/maestros/` para mantener calidad de estudio sin aumentar el tamaño de los paquetes `.pck` de Windows y Web.
- El volumen total de los 14 archivos OGG Vorbis suma ~4,65 MB, adecuado para descarga rápida en exportación Web.
- Los audios existentes en `integracion/astra-mvp-01` (`assets/audio/interfaz/cambio.ogg` y `assets/audio/juego/*.ogg`) permanecen intactos.
