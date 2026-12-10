# ART-PROD-01 · Recursos para el MVP

Los tres escenarios se pueden revisar en Godot 4.7.2 con `escaparate/art_prod_01.tscn` (F6). **1–3** elige escenario, **E** alterna la iluminación y el vapor, y **Espacio** prueba la compuerta en Contención.

| Escenario | Lectura y reutilización | Capturas de Godot |
| --- | --- | --- |
| Laboratorio 07 | Tránsito marcado desde el umbral hasta la consola. Las rejillas y franjas identifican el servicio a la izquierda. Tiny Factory aporta módulos de piso, el conjunto Pipe Tileset aporta tramos y uniones, y el vapor de hatmix queda como capa aparte sobre la M-3. | [Sin efectos](referencias-visuales/art-prod-01/laboratorio_sin_efectos.png) · [Con efectos](referencias-visuales/art-prod-01/laboratorio_con_efectos.png) |
| Contención 12 | Eje central de acceso con equipo en los costados y luces de emergencia en los laterales. La compuerta conserva el rótulo 03 de la pieza original. Guarda sus cuatro estados de izquierda a derecha, con testigo rojo, ámbar, abertura parcial y paso libre con testigo verde. | [Sin efectos](referencias-visuales/art-prod-01/contencion_sin_efectos.png) · [Con efectos](referencias-visuales/art-prod-01/contencion_con_efectos.png) · [Tira de estados](../assets/art_prod_01/compuerta_03.png) |
| Exterior montañoso | Dos terrazas enlazadas por el puente, roca y vegetación de Ansimuz desaturadas. El almacén tiene cubierta achaflanada, el laboratorio una antena parabólica y Contención dos torres. El sendero contrasta con la roca y el fondo queda en un valor más bajo. | [Sin efectos](referencias-visuales/art-prod-01/exterior_sin_efectos.png) · [Con efectos](referencias-visuales/art-prod-01/exterior_con_efectos.png) |

## Contrato de integración

- Fondos RGBA de **320 × 180**, retícula de arte de **16 px** y filtro **Nearest**. La muestra centra la imagen y, con el viewport de 1280 × 720, amplía ×4. Los puntos de apoyo se dan en coordenadas del fondo.
- **Chanty.** Puntos de acceso propuestos en el exterior: almacén `(56, 104)`, laboratorio `(233, 91)`, contención `(285, 127)`. El eje del puente entra por `(124, 110)` y sale por `(187, 110)`. Estos puntos pertenecen al fondo de 320 × 180 y requieren configurar las áreas en la escena de juego. Se conserva la estática existente en `assets/audio/ambiente/estatica_radio.ogg`. En el remoto `chanty` y `develop` estaban en `13a3ffe` al comprobar la entrega y su `project.godot` seguía sin `run/main_scene`.
- **Nicolain.** Terminal con punto de apoyo `(229, 101)`, acceso de laboratorio `(178, 173)`, lector de contención `(201, 84)` y compuerta en `(128, 31)` con origen superior izquierdo. La tira usa cuatro celdas consecutivas de **64 × 62**. La lógica de cruce debe habilitarse cuando el estado sea abierto y permanece a cargo de la escena de juego. Se pueden reutilizar `assets/audio/juego/acierto.ogg`, `error.ogg` e `impacto_metal.ogg` para las señales que ya estén en los contratos de interacción. El contrato de los minijuegos sigue documentado en [sprints.md](sprints.md).
- Los fondos y módulos están exportados. La muestra sirve para revisar arte y efectos. Colisiones, navegación, interacción, eventos de audio y el arranque completo del juego se integran en las escenas del equipo.

## Reproducción y procedencia

`py -3.12 -B tools/arte/art_prod_01.py <ruta a ART-RES-01>` regenera las imágenes desde las copias de Sol con Pillow y NumPy. El generador resuelve referencias con rutas relativas y verifica los 33 archivos de la biblioteca y las nueve imágenes de ART-COR-03 antes de generar. Las cuatro entradas de Ansimuz en el inventario de Sol ya apuntan a los nombres relativos que usa la biblioteca extraída.

`godot --path . res://escaparate/art_prod_01.tscn -- --capturas=<ruta absoluta>` genera los seis PNG de revisión en el renderer Compatibility.

Verificado en Godot 4.7.2: importación, cambio de escenario, alternancia de efectos, secuencia completa y reposición de la compuerta. La calibración ART-COR-03, parejas y rompecabezas también cargaron por separado en ejecución sin interfaz.

Se incorporaron AB-01, AB-02, AB-04, AB-05 y AB-06. AB-03 y AB-07 se reservaron porque las familias de roca y muros ya estaban cubiertas. AB-08, AB-09 y AB-10 se reservaron para interfaces y rótulos que requieran una familia distinta de la que ya usa el MVP. [Créditos y cambios por archivo](../assets/CREDITOS.md#art-prod-01--escenarios-para-el-mvp) · [Catálogo](catalogo-assets.md)
