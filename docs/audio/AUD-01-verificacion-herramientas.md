# AUD-01 · Verificación de herramientas y capacidades disponibles

> Auditoría realizada el 10 de diciembre de 2026 en el entorno de trabajo de Mateo (`popperbin/seriusgamemanisha`).  
> Regla aplicada: aprovechar exclusivamente capacidades reales comprobadas sin contratar servicios adicionales ni asumir que una suscripción de consumidor incluye acceso gratuito a la API.

---

## 1. Resumen ejecutivo

| Herramienta / Servicio | Acceso comprobado | Posibilidad de generación / exportación | Automatización | Cuotas / Coste | Licencia y restricciones |
|---|---|---|---|---|---|
| **Google Flow / Flow Music** (`flow.google.com`) | Sesión activa detectada en Chrome CDP (`matmol2044@gmail.com`, Membresía de Google). Bloqueo anti-bot (`captcha_detected`) en acciones dentro de proyectos por MCP. | El servidor MCP `google-flow` solo expone `flow_generate_image` y `flow_generate_video` (Veo 3.1). Flow Music / MusicFX opera vía interfaz web con marca de agua **SynthID**; exportación estándar web en MP3/MP4. | No automatizable por MCP para música; requiere operación manual del usuario en navegador para Flow Music. | Incluido en cuota de consumidor de Google AI Pro (sin gastos adicionales). | Marca de agua SynthID. Google no reclama propiedad de salidas, pero el uso en distribución comercial exige revisar los términos de suscripción frente a uso académico/prototipo. |
| **Lyria 3.5** | Disponible de forma interactiva en la web/app de Gemini y superficies de Google Labs para cuentas Google AI Pro. No hay acceso directo vía API sin clave de facturación activa. | Genera audio estéreo a 44.1 kHz (MP3/MP4 en app de consumidor; WAV solo vía Gemini API / AI Studio). | Solo manual en interfaz web de consumidor; automatización vía API requiere clave y cuenta de facturación Tier 1. | En Gemini app: cuota dinámica por ventana móvil de 5 horas (multiplicador 4× en Google AI Pro sobre cuenta gratuita) y tope semanal. En API: pago por generación (~USD $0.08/pista en vista previa). | Marca de agua **SynthID** obligatoria en todas las salidas. Prohibido imitar voces protegidas o letras con copyright. |
| **Gemini Audio (TTS / Multimodal)** | Modelos `gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts` y `gemini-3.8-flash` documentados en Gemini API (`audio/wav` unario / `audio/l16`). Sin acceso efectivo desde el entorno local por error de autorización. | Síntesis de voz expresiva y audio multimodal solo mediante API o AI Studio Playground. | Programática mediante SDK `google-genai` (>= 2.30.1) **solo si existe API key autorizada**. | Requiere cuenta de facturación Cloud Billing para modelos especializados/TTS y cuotas ampliadas. | Términos de Gemini API. Además, las reglas de NAR-01 prohíben diálogos nuevos sin coordinación con Claude y el juego no depende de voz hablada. |
| **Google AI Studio (`GEMINI_API_KEY`)** | Comprobación directa contra `https://generativelanguage.googleapis.com/v1beta/models`: **HTTP 401 Unauthorized** con la variable de entorno local actual. | Nula en este entorno sin provisión/activación manual de clave y facturación. | Bloqueada (`401 Unauthorized`). | Google AI Pro incluye créditos promocionales mensuales ($10/mes) únicamente tras vincular Cloud Billing (depósito mínimo prepago, p. ej. $5). **No** se asume acceso gratuito de API. | Mismos términos de Gemini API (nivel pago requerido para privacidad sin entrenamiento y uso comercial ampliado). |
| **Python 3.11.3 + DSP local (`tools/audio/`)** | **Comprobado y operativo** en local (`C:\Users\mateo\AppData\Local\Programs\Python\Python311\python.exe`). | Síntesis PCM WAV 44.1 kHz 16-bit (mono/estéreo), tabla de ondas, Karplus-Strong, filtros biquad, envolventes de bucle sin saltos y verificación binaria. | **100 % automatizable, determinista y reproducible** desde scripts en `tools/audio/`. | **$0**, sin límites ni cuotas externas. | **100 % original del proyecto MATNICHAN**, sin marcas de agua, sin dependencias ni derechos inciertos de terceros. |
| **FFmpeg 9.0.2 + FFprobe 9.0.2** | **Comprobado y operativo** (`Gyan.FFmpeg_Microsoft.Winget.Source`, `libvorbis`, `pcm_s16le`, `pcm_s24le`, `flac`, `libsoxr`, `loudnorm`, `afade`, `aecho`, etc.). | Masterización, fundidos en extremos de SFX, conversión WAV → OGG Vorbis 44.1 kHz y análisis espectral/volumen (`volumedetect`, `ffprobe`). | **100 % automatizable** en lote mediante `tools/audio/masterizar_fase1.py`. | **$0**, local. | Software libre; las salidas conservan íntegramente la autoría original del proyecto. |
| **Godot Engine 4.7.2 (`GL Compatibility`)** | **Comprobado y operativo** en `C:\Users\mateo\Downloads\Godot_v4.7.2-stable_win64.exe\Godot_v4.7.2-stable_win64_console.exe` (`4.7.2.stable.official.ed1daf0bf`). | Importación `.ogg` (`AudioStreamOggVorbis`), reproducción en escaparate F6, exportación Windows y Web. | Importación headless (`--headless --editor --import`) y pruebas automáticas. | **$0**, local. | Motor del proyecto (`project.godot`). |

---

## 2. Evidencia de comprobaciones ejecutadas

1. **Google Flow (`google-flow` MCP):**
   - `flow_launch_browser` + `flow_status`: confirmó sesión en `https://flow.google.com/` como `Mateo (matmol2044@gmail.com), Membresía de Google`.
   - `flow_discover_ui`: dentro de un proyecto nuevo (`https://flow.google.com/project/...`), solo presenta flujos de imagen, video y escenas; el servidor MCP únicamente implementa herramientas para imagen (`flow_generate_image`) y video (`flow_generate_video`), sin herramienta de generación musical.
   - `flow_click_control`: devolvió `captcha_detected` (`hasCaptcha: true`), por lo que se respetó el bloqueo sin intentar automatizar ni sortear controles anti-bot.
2. **Google AI Studio / Gemini API:**
   - Consulta de solo lectura a `https://generativelanguage.googleapis.com/v1beta/models` usando `$env:GEMINI_API_KEY`: devolvió `HTTP Error 401: Unauthorized`. No se realizaron llamadas de pago ni se asumió cuota gratuita por la suscripción Google AI Pro.
3. **Cadena local (Python 3.11.3 + FFmpeg 9.0.2 + Godot 4.7.2):**
   - Verificados binarios y códecs (`libvorbis`, `pcm_s16le`), tiempos de síntesis DSP y ejecución de Godot 4.7.2 estable.

---

## 3. Estrategia recomendada para Fase 1 y Fase 2

- **Producción base 100 % local, reproducible y libre de derechos inciertos:** todos los maestros WAV y derivados OGG de Fase 1 se generan mediante `tools/audio/matnichan_dsp.py`, `tools/audio/generar_fase1.py` y `tools/audio/masterizar_fase1.py`. Esto garantiza control total sobre **motivos compartidos**, **bucles sin saltos (0 clics en costura)**, **mono estricto en SFX**, **compatibilidad Godot Web/Windows** y **ausencia absoluta de problemas de licencia o SynthID**.
- **Uso opcional de Lyria 3.5 / Flow Music (asistido por Mateo en navegador):** si Mateo desea experimentar con texturas corales o capas orgánicas generadas en su sesión web de Gemini / Flow Music para referencia o mezcla futura en Fase 2, puede exportarlas manualmente y someterlas a nuestro pipeline local de recorte, bucles, normalización y registro de procedencia, siempre verificando los términos de licencia aplicables antes de incluirlas en la entrega pública.
