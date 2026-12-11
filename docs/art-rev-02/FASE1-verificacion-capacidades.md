# Fase 1 · Verificación empírica de capacidades (ART-REV-02)

Todas las capacidades fueron comprobadas mediante pruebas ejecutables reales en este entorno antes de iniciar la producción de maestros. **Ninguna capacidad fue asumida ni sustituida por dibujo procedimental.**

![Pruebas verificables de Fase 1](comparativas/01_fase1_capacidades.png)

---

## 1. Inventario real del entorno y herramientas generativas

| Herramienta / Recurso | Disponibilidad real | Prueba ejecutada / Evidencia | Veredicto para MATNICHAN |
|---|---|---|---|
| **ImageGen (`generate_image` integrado en Antigravity)** | **Disponible** (multimodal: texto + hasta 3 imágenes de referencia por llamada) | Pruebas 1A, 1B y 1C ejecutadas con referencias reales de `0d93324` y `a_cartografo.png` | **Adecuada y verificada** para maestros pixel art clásicos y poses consistentes. Sujeta a cuota por ventana (~9–10 llamadas por ventana de ~5 h; exige planificación por lotes en Fase 3). |
| **Google Flow (`labs.google/fx/tools/flow` → `flow.google.com`)** | **No accesible de forma utilizable en este entorno** | Verificación HTTP (`308 → https://flow.google.com/`): requiere inicio de sesión interactivo en cuenta Google (no disponible sin sesión/SSO en VM remota) y está orientado a vídeo/cinemática (Veo), no a sprites pixel art de rejilla entera con alfa binario. | **Descartada** para producción de sprites; informada transparentemente a dirección. |
| **APIs generativas externas / modelos locales (SD, ComfyUI, etc.)** | **No disponibles** | Comprobado: VM sin GPU NVIDIA (`nvidia-smi` inexistente) y sin claves API de terceros en entorno (`GITHUB_TOKEN_FILE` únicamente). | **No aplicable** (además restringido por norma: *no introducir nuevos gastos o servicios sin autorización*). |
| **Python 3.12 + Pillow 13.0.0** | **Disponible** | Extracción cromática por inundación (flood-fill), detección de paso de píxel por autocorrelación, alineación de fase a rejilla entera, cuantización controlada (`MEDIANCUT`, `Dither.NONE`), verificación de alfa binario y ensamblado de atlas/GIF. | **Verificada** como pipeline de postproceso fiel sobre salidas reales de ImageGen (cero dibujo procedimental de personajes). |
| **Godot / Aseprite / ImageMagick / ffmpeg** | **No preinstalados en la VM** | `which godot godot4 ffmpeg convert magick aseprite gimp blender` sin resultados. | No bloquean Fase 1–2; la verificación final en Godot 4.7.2 Compatibility (Windows y Web) se coordina con Astra en integración. |

---

## 2. Matriz de verificación de las 7 capacidades exigidas

| # | Capacidad exigida | Prueba verificable realizada | Resultado medido | Evidencia |
|---|---|---|---|---|
| 1 | **Generación de imágenes condicionada por referencias** | **Test 1A:** Generación de El Confinado en reposo condicionada simultáneamente por el recorte del sprite de combate de `0d93324/docs/referencias-visuales/art-enm-01/confinado.png` y su vista 3/4 de la misma lámina. | Reproducción fiel de silueta encorvada, paño claro raído, ojo amarillo, hocico con colmillos, manómetro en cobre, cabestrillo ocre, brazalete con abrazadera C abierta, brazo largo y pies de 3 dedos, sin elevar densidad gráfica. | [`originales/confinado_reposo_raw.jpg`](originales/confinado_reposo_raw.jpg) → [`muestras/nativo/confinado_reposo_56x66.png`](muestras/nativo/confinado_reposo_56x66.png) |
| 2 | **Edición de imágenes** | **Test 1B:** Edición directa de la salida del Test 1A pidiendo una pose de ataque (zarpazo hacia la izquierda, fauces abiertas, abrazadera oscilando) conservando el resto del cuerpo y la paleta. | Conservó intactos manómetro, cabestrillo, pantalones, pies y grosor de contorno; modificó únicamente brazo atacante, mandíbula y oscilación de la abrazadera. | [`pruebas-fase1/test_1b_confinado_edicion_ataque_raw.jpg`](pruebas-fase1/test_1b_confinado_edicion_ataque_raw.jpg) → [`pruebas-fase1/test_1b_confinado_ataque_56x66.png`](pruebas-fase1/test_1b_confinado_ataque_56x66.png) |
| 3 | **Consistencia de personajes entre poses** | Comparativa métrica y visual entre Test 1A (`reposo`) y Test 1B (`ataque`), y entre Cartógrafo Sur y Cartógrafo Este (generado condicionando sobre el maestro Sur + perfil de `a_cartografo.png`). | Altura bloqueada idéntica: **55 px** en Confinado (`56×66`) y **39–40 px** en Cartógrafo (`24×40`, paso nativo idéntico de **29 px/celda** en ambas vistas). **Hallazgo técnico clave:** en postproceso se debe fijar el factor de escala del maestro en reposo (`forced_scale`) para que poses más anchas (como el zarpazo) no encojan la altura del torso. | [01_fase1_capacidades.png](comparativas/01_fase1_capacidades.png) · [02_maestros_personajes.png](comparativas/02_maestros_personajes.png) |
| 4 | **Generación de hojas de sprites** | **Test 1C:** Generación de una tira horizontal de 3 cuadros (reposo, respiración, anticipación) condicionada por `0d93324`. | Mantuvo altura, silueta, paleta y densidad entre los 3 cuadros sobre fondo `#FF00FF`. **Conclusión operativa:** las tiras de 3–4 cuadros son viables para optimizar cuota en Fase 3 y mantener coherencia por movimiento, seguidas de recorte individual, alineación de pivote y empaquetado programático en rejilla exacta (`56×66` / `24×40`). | [`pruebas-fase1/test_1c_confinado_tira3_raw.jpg`](pruebas-fase1/test_1c_confinado_tira3_raw.jpg) |
| 5 | **Reducción controlada de paleta** | Cuantización sobre píxeles opacos únicamente (`MEDIANCUT`, `Dither.NONE`) con colores ancla de DIR-01 v1.0 / maestros originales (p. ej. ojo amarillo `#F2CA27`, aguja roja `#E03428`, oliva `#646E48`, contorno `#251F28`). | 10–19 colores exactos por recurso (sin degradados residuales ni compresión JPEG visible). | [`muestras/metricas_qa.json`](muestras/metricas_qa.json) |
| 6 | **Extracción de transparencia** | Generación sobre fondo chroma `#FF00FF` (ausente de la paleta terrosa de MATNICHAN) + flood-fill desde bordes + limpieza de huecos internos (asas, abrazadera, correas) + rechazo de halo magenta. | **Alfa estrictamente binario `{0, 255}` y `0` fugas magenta** verificadas automáticamente en los 7 sprites procesados. | [`muestras/metricas_qa.json`](muestras/metricas_qa.json) |
| 7 | **Producción de animaciones y efectos visuales** | Ensamblado verificado de cuadros cuantizados en atlas PNG sin pérdida y vista previa GIF animada a escala entera (`NEAREST`), además de sprites/partículas pixel art sobre cuadrícula entera para VFX. | Flujo reproducible sin pérdida de píxeles; en Fase 3 se entregarán fotogramas individuales, hoja atlas, `.tres` (coordinado con Astra) y vista previa GIF. | Verificado con Pillow 13.0.0 (`reposo` ↔ `ataque`) |

---

## 3. Riesgos detectados y mitigación para Fase 3

1. **Cuota de ImageGen (`gemini-nano-banana-3`):** durante el refinamiento final de muestras se alcanzó el límite por ventana (~9–10 invocaciones en 5 horas).
   - **Mitigación para Fase 3:** una vez Mateo apruebe los maestros, generar los **31 fotogramas de El Confinado** en **9 tiras de 3–4 cuadros** (una tira por movimiento, exactamente como el Test 1C verificado), condicionando cada tira con el maestro `confinado_reposo` aprobado + `0d93324`. Eso reduce el consumo de 31 llamadas a **9 llamadas** con mayor coherencia temporal entre cuadros consecutivos.
2. **Alineación a rejilla nativa (anti-desenfoque):** la autocorrelación de gradiente demostró que ImageGen genera bloques lógicos regulares (p. ej. `29×29` px reales por píxel lógico en Cartógrafo). Muestrear en fase con esa rejilla y preservar contornos oscuros al reducir garantiza pixel art clásico nítido sin ruido ni engrosamiento artificial.
