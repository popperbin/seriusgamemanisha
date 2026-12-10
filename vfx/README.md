# Efectos visuales pixel art (ART-002, fase 3)

Efectos atmosféricos y de respuesta para MATNICHAN, adaptados a Godot desde
[Sprite Fusion Pixel Art VFX](https://www.spritefusion.com/pixel-art-vfx) (MIT, ver
[LICENCIA-spritefusion.txt](LICENCIA-spritefusion.txt)). Sin dependencias, sin coste
y sin imágenes: cada efecto se dibuja por código, así que se recolorea desde el Inspector.

Solo dibujan: no leen ni cambian el estado del juego. Quien integra decide cuándo instanciarlos.

![Banco de pruebas](../docs/referencias-visuales/vfx/demo_vfx.png)

| Escena | Tipo | Uso propuesto en el juego | Original |
|---|---|---|---|
| `niebla.tscn` | Bucle (shader) | Contención, mapa exterior | Fog |
| `polvo.tscn` | Bucle | Motas en la luz de las lámparas del búnker; `color_luz` por sala | Fireflies (solo las lejanas) |
| `chispas.tscn` | Bucle | Calderas, hornos, cuadros eléctricos rotos | Embers |
| `lluvia.tscn` | Bucle | Mapa exterior | Rain |
| `destello.tscn` | Disparo, 2,5 s | Objeto interactivo, pieza de puzle encajada, pareja de cartas | Sparkle |
| `recogida.tscn` | Disparo | Recurso que vuela a su barra del HUD (`destino`, `objeto`: racion/agua/pieza) | Pickup |
| `impacto.tscn` | Disparo, 0,2 s | Golpes del combate de tablero contra el mutante | Impact (hit) |

## Uso

```gdscript
var fx := preload("res://vfx/recogida.tscn").instantiate()
fx.position = posicion_del_objeto
fx.destino = barra_agua.global_position + barra_agua.size / 2
fx.objeto = "agua"
add_child(fx)   # se borra solo al acabar; emite `terminado`
```

- Los bucles se paran con `detener()`: dejan de generar y se apagan solos.
- Las medidas van en píxeles a 1280×720, como el original. Cada punto mide `px` (2).
  Si la resolución base cambia, escala el nodo en vez de tocar los números.
- `semilla` cambia la variación; `precalentar` simula segundos al aparecer.
- Probar: abrir `vfx/demo_vfx.tscn` y F6. Teclas 1 destello, 2 impacto, 3 recogida (en el ratón), 4 detener ambientes.

## Qué no está

- Rayo (Lightning) y Veneno (Poison): candidatos para terminales averiadas y contaminación en
  contención, pendientes porque son los más largos de adaptar.
- Capas delante/detrás del original: aquí cada efecto es un nodo; para poner niebla delante de un
  personaje, añade una segunda instancia con `z_index` mayor.
