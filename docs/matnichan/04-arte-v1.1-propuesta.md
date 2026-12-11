# DIR-01 · Propuesta de especificación artística v1.1

**Propuesta histórica descartada por dirección.** El estándar vigente es DIR-01 v1.0. [Muestras de rectificación](../art-rev-01/muestras/README.md). La [v1.0](04-arte.md) documenta la base de INT-02. Se evalúa una densidad doble para los actores manteniendo su tamaño en el escenario y la pantalla de 1280×720.

| Actor | INT-02 | Rejilla propuesta | Pivote de suelo | Comprobación |
|---|---|---|---|---|
| Cartógrafo A | 24×40 | 48×80 | (24,80) | 62 fotogramas en 14 clips, en la partida y en la escena de reproducción |
| El Confinado | 56×66 | 192×132, incluye margen de movimiento | (96,132) | 31 fotogramas en nueve clips, comparados con el sprite inferior de la lámina 0d93324 |

La altura relativa de las celdas es 1,65. El exterior conserva sus cuatro cuadrantes, su cámara, el minimapa y la posición física del cuerpo. En combate, el Cartógrafo usa escala local 0,5 dentro del contenedor ×4. Su tamaño máximo en pantalla sigue siendo 96×160. El Confinado usa el mismo factor. El reposo dibuja 206×230 en pantalla y la mano alcanza una silueta de 300 píxeles de ancho en el contacto. En el exterior, donde el actor puede ocupar menos píxeles que su nueva celda, comprobar primero la silueta de la mochila, la antena y la separación de las botas.

Los bordes usan alfa binario. El latón y el esmalte reciben un toque de luz pequeño, la lona conserva bloques de sombra anchos y el cuero separa las costuras del borde exterior. Revisar los cuatro rumbos sobre los fondos reales con muestreo por vecino más próximo. Cada pieza entrega fuente de dibujo, lámina transparente, fotogramas, recurso SpriteFrames, pivote y tiempos. Conservar en el recurso los nombres de clips, orden de cuadros y velocidades que consumen los eventos del juego.

## Contrato de animación del jefe

| Clip | Cuadros | ms por cuadro |
|---|---:|---:|
| reposo | 4 | 180 |
| impulso | 3 | 75 |
| preparacion | 3 | 90 |
| ataque | 4 | 65 |
| dano | 3 | 85 |
| defensa | 3 | 95 |
| derrota | 4 | 120 |
| victoria | 3 | 120 |
| retirada | 4 | 100 |

El contacto llega en el cuadro 1 de ataque (+65 ms) y el aro toca el suelo en el cuadro 3 de derrota (+360 ms). El encuentro escucha `turno_resuelto` y `terminado`. Para aprobar el nuevo jefe, reproducir esos cuadros con AUD-02 y cotejar la lectura de la cara y las cuatro piezas de equipamiento con ambas referencias de dirección. La [comparativa de producción](../art-rev-01/comparativa-confinado.png) y la [grabación del combate](../art-rev-01/contencion-integral.mp4) acompañan la decisión de dirección.

## Equipo y entorno

Las piezas del inventario se entregan en celdas de 64×64 con margen transparente. El HUD muestra el acceso a 28 px y la mochila presenta los objetos a 32 px. Las esquinas iluminadas identifican foco; la tapa abierta identifica activación y el sobre señala mensajes pendientes. [Catálogo para Nicolain](../art-rev-01/equipo.md)

En Almacén, los naipes presentan los mismos suministros que conserva la mochila. En Laboratorio, conservar la credencial y su marco. En Contención, conservar la puerta y el contraste de los actores sobre el hormigón. Los retratos y el aparato de Sintonía conservan su escala de lectura independiente. Los materiales de capítulos futuros siguen en reserva. [Auditoría por archivo](../art-rev-01/auditoria.csv)

