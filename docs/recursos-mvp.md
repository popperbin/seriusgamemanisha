# Recursos del MVP (encargo P0, issue #6)

Estado al 10 de diciembre de 2026:
- **Exportado**: el archivo está en `assets/`, se importa en Godot y se ve en `escaparate/escaparate.tscn`.
- **Integrado**: el archivo ya se usa en una escena del juego. Por ahora no hay ninguno: la integración en el mapa
  y en los minijuegos es de Chanty y Nicolain.
- **Propuesta**: todo queda pendiente de la aprobación artística de Mateo.

![Escaparate](referencias-visuales/mvp/hoja_escaparate.png)

## 1. Inventario

| Recurso | Ruta | Origen | Estado |
|---|---|---|---|
| Mapa exterior con 3 búnkeres y antena | `assets/fondos/mapa_exterior.png` + `mapa_puntos.json` | Original (Blender, `tools/blender/mapa_exterior.py`) | Exportado |
| Salas: almacén (ámbar), laboratorio (verde), contención (rojo) | `assets/fondos/sala_*.png` | Original (escena ART-001 v02 con otra luz y otros rótulos) | Exportado |
| Fondos de título, victoria y derrota (sin texto) | `assets/fondos/pantalla_*.png` | Original + mutante CC0 | Exportado |
| Mutante del combate | `assets/sprites/combate/mutante.png` (159×118) | arzaaa, CC0 | Exportado |
| Dados d6: animación y caras | `assets/sprites/combate/dado_*.png` (celdas de 32×32) | adhochero, CC0 | Exportado |
| Icono de energía | `assets/ui/energia.png` | Original, mismo estilo que los iconos de Nicolain | Exportado |
| Tema de interfaz (botones, paneles, barras) | `assets/ui/tema_matnichan.tres` | Original, con la paleta de Nicolain | Exportado |
| Sonido: interfaz, cartas, dado, acierto, error, impacto, derrota | `assets/audio/interfaz/`, `assets/audio/juego/` | Kenney, HaelDB, flush, rubberduck, sauer2, todos CC0 | Exportado |
| Estática de radio, ambiente de fábrica, tensión, música de victoria | `assets/audio/ambiente/`, `assets/audio/musica/` | bretbernhoft, yd, Ogrebane, todos CC0 | Exportado |
| Efectos: niebla, polvo, chispas, lluvia, destello, recogida, impacto | `vfx/` | Sprite Fusion, MIT (PR #5) | Exportado |

Los autores, las URL, las licencias y los cambios de cada archivo están en [assets/CREDITOS.md](../assets/CREDITOS.md),
junto con los paquetes que se revisaron y se descartaron.

**Sobre la dirección artística:** los fondos mantienen la cámara isométrica del estándar ART-001. Para acercarlos a
ART-002 se pasan a una rejilla de píxel de 640×360 con 64 colores, ampliada ×2 a 1280×720, que es la resolución
que fijó Nicolain en `project.godot`. Los paquetes de mosaicos JRPG 3/4 de OpenGameArt no encajaban con el búnker
brutalista (ver los descartes). Pasar todo a mosaicos 3/4 queda para después de la entrega.

## 2. Revisión del commit de Nicolain (`0a7100f`)

Comprobado en Godot 4.7.2 con el renderer Compatibility:
- `scenes/levels/almacen/almacen.tscn` (parejas) y `scenes/levels/rompecabezas/rompecabezas.tscn` cargan y se
  ejecutan sin errores ni avisos.
- Las capturas están en `referencias-visuales/mvp/nico_*.png`.

Lo que ya está bien:
- El contrato de [sprints.md](sprints.md) se cumple: `terminado(resultado)` emite `"victoria"`, `"derrota"` o
  `"abandono"`, y el rompecabezas entrega `obtener_recompensa()`, que devuelve `&"tarjeta_bunker_final"`.
- La accesibilidad está cuidada: foco de teclado, `accessibility_name`, y el estado no depende solo del color.
- La paleta (carbón, oliva y ámbar) coincide con la dirección artística. El tema de este PR la reutiliza.
- Las licencias están bien: los iconos de game-icons.net son CC BY 3.0 y aparecen acreditados, y las fuentes llevan
  su licencia OFL. 60 Seconds! se cita solo como referencia de ambientación y no se copió ningún recurso suyo.

Cambios propuestos (no los apliqué: son de su escena y su lógica):
1. **Fondo del almacén:** cambiar el `ColorRect` con `fondo.gdshader` por un `TextureRect` con
   `res://assets/fondos/sala_almacen.png`, `STRETCH_KEEP_ASPECT_COVERED`, filtro `Nearest` y `modulate` de
   alrededor de `Color(1,1,1,0.55)` para que la interfaz siga legible. En el rompecabezas, usar
   `sala_laboratorio.png`, porque el diseño lo sitúa en el laboratorio.
2. **Sonido:**
   - En las cartas, reproducir `carta_voltear.ogg` en `mostrar(ABIERTA)`, `acierto.ogg` al recuperar una pareja,
     `error.ogg` en `DISTINTA` y `cartas_barajar.ogg` en `_iniciar_partida()`.
   - En el rompecabezas, `interfaz/clic.ogg` en `_elegir()` y `acierto.ogg` en la victoria.
   - Basta un `AudioStreamPlayer` por escena.
3. **Créditos:** `assets/rompecabezas/credencial.png` no figura en `assets/parejas/CREDITOS.md`. Hay que añadir que
   es original suya; ya está anotado en `assets/CREDITOS.md`.
4. **Efectos (opcional):** instanciar `vfx/destello.tscn` sobre la pareja recuperada y sobre la credencial armada.
5. **Combate de contención:** todavía no existe. Ya tiene recursos:
   - `mutante.png` (escalarlo ×2 o ×3 con filtro `Nearest`).
   - `dado_tirada.png`: 2 columnas × 5 filas de 32 px, para la animación.
   - `dado_caras.png`: 2 × 6, una cara por fila.
   - `dado.ogg`, `impacto_*.ogg` y `vfx/impacto.tscn`.
6. **Estilo (opcional):** las esquinas de radio 8 se ven suaves al lado del pixel art. Con radio 2, como en
   `tema_matnichan.tres`, queda más coherente.

## 3. Instrucciones de integración

**Para Chanty (mapa, HUD, menú y pantallas finales):**
- **Mapa:**
  - Fondo: `assets/fondos/mapa_exterior.png` (1280×720).
  - Accesos en `assets/fondos/mapa_puntos.json`, en píxeles con margen de ±12: almacén (267, 399), laboratorio
    (627, 246), contención (920, 459) y antena (600, 479). Colocar un `Area2D` en cada uno.
  - Sonido: `estatica_radio.ogg` cuando llegue un mensaje.
- **HUD:**
  - Aplicar `theme = preload("res://assets/ui/tema_matnichan.tres")` al `CanvasLayer`.
  - `ProgressBar` con `show_percentage = false` y un relleno por barra: Agua `#8cd6eb`, Comida `#efc27a`,
    Salud `#f0aa91` y Energía `#c5d9a2`.
  - Iconos: `agua.png`, `racion.png`, `botiquin.png` y `assets/ui/energia.png`. La radio usa `radio.png`.
- **Menú, victoria y derrota:**
  - Fondos: `pantalla_titulo.png`, `pantalla_victoria.png` y `pantalla_derrota.png`, sin texto. El título va en un
    `Label`, como en el escaparate.
  - Música: `fabrica_bucle.ogg` en el menú, `victoria.ogg` en la victoria y `juego/derrota.ogg` en la derrota.
- **Escena principal:** `project.godot` todavía no tiene `run/main_scene`. Hay que fijarla antes de exportar.

**Referencia viva:** `escaparate/escaparate.tscn` (F6, avanzar con flechas o clic) muestra cada recurso ya colocado
en Godot. No es parte del juego y se puede borrar cuando todo esté integrado.

## 4. Verificación

- Godot 4.7.2, renderer Compatibility:
  - Cargan sin errores las escenas de Nicolain, `vfx/demo_vfx.tscn` y `escaparate/escaparate.tscn`.
  - Las capturas están en `referencias-visuales/mvp/`.
- Exportación web: probada con un preset temporal, que no se subió porque la configuración de exportación es de
  Chanty. Genera `index.html` y un `.pck` de 5,6 MB. No se abrió en un navegador porque aún no hay escena principal.
- Licencias: cada recurso externo se revisó en su página de OpenGameArt. Todos son CC0.

## 5. Pendiente para la exposición

- Aprobación visual de Mateo de fondos, mutante, tema y sonidos.
- Integración: mapa, HUD y pantallas (Chanty); fondos y sonidos en los minijuegos, y el combate (Nicolain).
- Fijar la escena principal y probar la exportación web en un navegador.
- Opcional: rótulos en pixel art en lugar del texto 3D de los renders, y mosaicos 3/4 reales tras la entrega.
