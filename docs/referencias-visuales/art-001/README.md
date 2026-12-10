# ART-001 — Búnker de abastecimiento

## v02 — Referencia artística (propuesta)

**Estado:** propuesta para revisión. **Mateo no la ha aprobado.** Herramienta: Blender 4.5.10 LTS (Cycles CPU, 128 muestras) · 9 dic 2026 · Autor: Claude · Licencia: propia del proyecto. Solo usa primitivas, nodos procedurales y las fuentes que trae Blender.

Decisiones tomadas y preguntas abiertas: [decisiones.md](decisiones.md). Piezas reutilizables: [biblioteca industrial](../biblioteca-industrial/README.md).

![v01 frente a v02](ref_art001_comparacion_v01_v02.png)
*Izquierda v01 (bloqueo técnico) · derecha v02.*

| Archivo | Qué es |
|---|---|
| `ref_art001_v02_fondo.png` | Fondo 1920×1080 |
| `ref_art001_v02_cuadricula.png` / `ref_art001_v02_calibracion.png` | Cuadrícula de 1 m, sola y sobre el fondo |
| `ref_art001_comparacion_v01_v02.png` | v01 y v02 lado a lado, a media resolución |
| `art001_v02_puntos.json` | Píxeles de los puntos de interés |
| `art001_almacen_v02.blend` | Escena fuente. Los textos están en la colección `TEXTOS`, que se puede ocultar |
| [`tools/blender/art001_almacen_v02.py`](../../../tools/blender/art001_almacen_v02.py) | Script que regenera todo lo anterior |

**Qué no cambia respecto a v01:** cámara, proyección, escala, origen, resolución, sol, tamaño de la sala, posición de la puerta y zona libre central. El script vuelve a comprobar que la baldosa mide 128×64 px y que el origen cae en (960, 668).

**Qué cambia:**
- Arquitectura: muros de 4 m y 0,6 m de grueso, pilastras con ménsulas, hormigón visto y un portal profundo con puerta blindada.
- Materiales: humedad, chorreones, pintura saltada, cardenillo y polvo.
- Maquinaria: depósito de presión, colector con válvula y manómetros, líneas de cobre y hierro, tubo de envío conectado a la terminal.
- Identidad SIA: zócalo verde corporativo, terminal de asistencia, emblema provisional, cartel P08, rótulos de sector, códigos de pilastra y cajas R24 y AGUA-01.

**Puntos de integración (px):**

| Punto | v01 | v02 |
|---|---|---|
| puerta | (1312, 486) | (1312, 486), sin cambio |
| terminal_pantalla | (1107, 381) | (1121, 406) |
| tubo_envio | — | (1173, 472) |
| estanteria_a / _b | (550, 497) / (755, 395) | (538, 494) / (736, 395) |
| valvula | (896, 307) | (934, 315) |
| deposito | — | (460, 554) |
| panel_reles | — | (1498, 585) |
| cajas_palet | (1024, 773) | (1024, 773), sin cambio |
| cartel_P08 | placa en blanco (1008, 259) | (1066, 323), con el lema horneado |
| zona_libre_centro | (928, 716) | (928, 716), sin cambio |

**Repetir la exportación** (unos 3 min en CPU; `-- --muestras 16` hace una prueba rápida de 1 min):

```bash
"C:/Program Files/Blender Foundation/Blender 4.5/blender.exe" -b --factory-startup --python-exit-code 1 -P tools/blender/art001_almacen_v02.py
```

**Para no retrasar el MVP:** v01 y sus archivos siguen aquí sin cambios. Cualquiera de los dos fondos sirve como marcador provisional, porque la puerta, las cajas y la zona libre están en los mismos píxeles. Nada se ha copiado a `assets/` hasta que Mateo apruebe.

---

## v01 — Bloqueo técnico del búnker de abastecimiento

**Estado:** prueba técnica con geometría provisional. **No es arte final** y no está aprobada: Mateo decide la dirección visual.
Herramienta: Blender 4.5.10 LTS (Cycles CPU) · 9 dic 2026 · Autor: Claude, a partir del [brief ART-001](../art-001-abastecimiento.md) · Licencia: propia del proyecto (solo primitivas, sin recursos externos).

| Archivo | Qué es |
|---|---|
| `ref_art001_v01_fondo.png` | Fondo 1920×1080 (opaco) |
| `ref_art001_v01_cuadricula.png` | Cuadrícula de 1 m, baldosa (0,0) en rojo y humano de 1,75 m. RGBA transparente, alineada con el fondo |
| `ref_art001_v01_calibracion.png` | Cuadrícula sobre el fondo (vista previa) |
| `art001_puntos.json` | Píxeles de puerta, terminal, estanterías, válvula, cajas, placa del cartel y zona libre |
| `art001_almacen_v01.blend` | Escena fuente (se regenera con el script) |

![calibración](ref_art001_v01_calibracion.png)

## Estándar de cámara (igual para todos los escenarios)

Definido en [`tools/blender/iso_estandar.py`](../../../tools/blender/iso_estandar.py). No cambiarlo entre escenas.

| Parámetro | Valor |
|---|---|
| Cámara | Ortográfica, elevación 30°, azimut 45° (rotación Blender X 60°, Y 0°, Z 45°) |
| Resolución | 1920 × 1080 |
| `ortho_scale` | 21,2132 m (= 15·√2) |
| `shift_y` | 0,066667 (sube el encuadre 128 px para que quepan los muros) |
| Escala | 1 unidad = 1 m · baldosa de 1 m = **rombo de 128 × 64 px** · 90,51 px/m en el plano |
| Origen | El punto (0,0,0) cae en el píxel **(960, 668)** |
| Altura | 1 m vertical = 78,38 px · humano de 1,75 m ≈ 137 px |
| Color | View transform *Standard* (los HEX del manual salen como HEX) |
| Luz base | Sol fijo desde arriba-izquierda de pantalla (sombras hacia abajo-derecha) + luz dominante de la sala (aquí ámbar `#D7A34D`) |
| Materiales | Biblioteca `materiales()` con los HEX de [direccion-artistica.md §3](../../direccion-artistica.md#3-sistema-de-color): hormigón, hierro, acero, latón, cobre, óxido, pintura SIA, cajas, terminal, lámpara, vegetación, charco |

**De metros a píxeles** (sirve para colocar `Area2D` sobre objetos del fondo):

```
px = 960 + 64·(x + y)
py = 668 + 32·(x − y) − 78,384·z
```

El script comprueba al ejecutarse que la baldosa mide 128×64 px y que el origen cae en (960, 668). Si no, falla.

## Cómo repetir la exportación

Desde la raíz del repositorio (ajustar la ruta de Blender si hace falta):

```bash
"C:/Program Files/Blender Foundation/Blender 4.5/blender.exe" -b --factory-startup --python-exit-code 1 -P tools/blender/art001_almacen.py
# prueba rápida (≈15 s):  ... -P tools/blender/art001_almacen.py -- --muestras 8
```

Tarda unos 50 s en CPU y sobrescribe los archivos de esta carpeta. Se verificó que dos ejecuciones dan **píxeles idénticos** (los PNG solo pueden diferir en metadatos internos de Cycles).

**Nuevo escenario** (laboratorio, contención, mapa): copiar `art001_almacen.py`, cambiar solo la geometría, la luz dominante y los nombres de salida. La cámara, la escala, el sol y los materiales salen de `iso_estandar.py`.

## Para integrar (pendiente de confirmar)

- **Chanty — dimensiones:** `project.godot` no fija tamaño de ventana, así que Godot usa 1152×648. Recomendación: `display/window/size/viewport_width = 1920` y `viewport_height = 1080` (el `stretch/mode = canvas_items` ya está puesto). Si se prefiere otra resolución, se cambia `RES_X/RES_Y` y se vuelve a renderizar; no conviene escalar la imagen. Zonas libres para el HUD: las **esquinas superiores**, la **franja inferior** (y > 1000) y el suelo central alrededor de (928, 716).
- **Nicolain — escenario del almacén:** `Sprite2D` con `centered = false` en (0, 0) y `Area2D` en los píxeles de `art001_puntos.json` (por ejemplo la terminal en (1107, 381)). Los textos (cartel P08, nombre SIA) **no** están en el fondo: van como `Label` o sprite encima, sobre la placa en blanco que se ve en (1008, 259).
- Las carpetas `docs/` y `tools/` tienen `.gdignore` para que Godot no intente importar estos PNG ni el `.blend`.

## Qué falta para el arte final (decide Mateo)

Elegir variante A/B/C del brief, detallar modelos (estanterías, terminal SIA, válvulas), texturas de desgaste, emblema SIA y carteles. Cámara, escala y luz ya no deberían cambiar.
