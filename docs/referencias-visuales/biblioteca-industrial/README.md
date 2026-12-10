# Biblioteca industrial v01 (componentes reutilizables)

**Estado:** propuesta, depende de la aprobación de ART-001 v02 por Mateo. Herramienta: Blender 4.5.10 LTS · 9 dic 2026 · Autor: Claude · Licencia: propia del proyecto. Solo usa primitivas y nodos procedurales, más las fuentes que trae Blender (Inter y DejaVu Sans Mono).

| Archivo | Qué es |
|---|---|
| [`tools/blender/biblioteca_industrial.py`](../../../tools/blender/biblioteca_industrial.py) | Materiales con desgaste y componentes, como funciones de Python |
| `biblioteca_industrial_v01.blend` | Todos los componentes, cada uno en su colección marcada como *asset*, para arrastrarlos desde el Asset Browser |
| `ref_biblioteca_v01.png` | Ficha con todos los componentes a escala de juego (cámara estándar) |

![ficha](ref_biblioteca_v01.png)

## Convención

Cada componente se construye en coordenadas locales con el frente hacia −y, la espalda contra el muro en y = 0 y el suelo en z = 0, en metros. Para colocarlo:

```python
import biblioteca_industrial as bib
M = bib.materiales_v2()
bib.terminal_sia(col, M).colocar((x, 4.0, 0), "y")    # contra el muro del fondo-derecha
bib.estanteria(col, M, rnd).colocar((-5.0, y, 0), "x") # contra el muro del fondo-izquierda
```

`pieza.a_mundo(punto_local)` devuelve la posición en el mundo de un punto de la pieza. Sirve para poner luces y para exportar puntos de interés (`iso.exportar_puntos`).

## Componentes

| Función | Pieza | Uso previsto |
|---|---|---|
| `pilar_muro` | Pilastra brutalista con zócalo, ménsulas escalonadas y código pintado | Todas las salas |
| `puerta_blindada` | Portal profundo y puerta corredera entreabierta, con rótulo, emblema y placa de mantenimiento | Accesos de búnker |
| `terminal_sia` | Quiosco de asistencia SIA con pantalla verde | Almacén, laboratorio, estación final |
| `tubo_neumatico` | Envío por cápsulas con receptor y trampilla | Almacén, laboratorio |
| `panel_reles` | Armario de relés con pilotos y palanca | Laboratorio (panel reparable), contención |
| `deposito_presion` | Depósito remachado con manómetro | Almacén, laboratorio |
| `valvula_volante`, `manometro`, `tuberia` | Válvula de compuerta, medidor y tubos rectos con codos y bridas | Todas las salas |
| `lampara_jaula` | Aplique con jaula. La escena añade la luz en `LAMPARA_BULBO` | Todas las salas (cambia el color) |
| `estanteria`, `caja_etiquetada` | Estantería arriostrada y cajas R24, AGUA-01, SIA y oxidadas | Almacén, contención |
| `cartel_p08`, `placa`, `emblema_sia` | Propaganda, placas atornilladas y símbolo SIA provisional | Todas las salas (texto según marcas.md) |
| `rejilla`, `mata`, `helecho`, `enredadera`, `escombros`, `papeles` | Detalles de decadencia | Todas las salas |

Materiales (`materiales_v2()`): hormigón visto, liso y de suelo; hierro, acero, latón, cobre y óxido; pintura SIA en metal y en muro, crema, marfil y ámbar; terminal, lámpara, piloto, vegetación, musgo, charco y papel. Los parámetros de desgaste de `material()` son `encofrado`, `chorreones`, `humedad`, `desconchado`, `patina` y `polvo`. Los colores salen del manual §3.

## Repetir la ficha

```bash
"C:/Program Files/Blender Foundation/Blender 4.5/blender.exe" -b --factory-startup --python-exit-code 1 -P tools/blender/biblioteca_industrial.py
```

Tarda menos de un minuto.

## Cómo pasar a ART-002/003/004

Copiar `tools/blender/art001_almacen_v02.py` y cambiar tres cosas:

1. Los objetos de cada sala:
   - Laboratorio: `panel_reles` como panel reparable, terminal y depósitos.
   - Contención: compuerta con `puerta_blindada` y señalética roja.
2. La luz dominante:
   - Laboratorio: verde o azul técnico `#6797A4`.
   - Contención: rojo de emergencia `#B7493D`.
3. El texto de los carteles: P09 y P10 en lugar de P08.

La cámara, la escala, el sol y los materiales no cambian.
