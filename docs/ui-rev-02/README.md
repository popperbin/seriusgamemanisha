# MATNICHAN · Homologación UI-REV-02

Revisión de Astra para Mateo. Base jugable `cf9ffb7954b79f7d210706a568ee09da5a3c292a`. Referencia visual [DIR-01 v1.0](https://github.com/popperbin/seriusgamemanisha/blob/3b543d5d7f877ba7b900a97d813e8d6dd5ea46bc/docs/matnichan/04-arte.md).

## Demostración jugable

Desde la raíz del proyecto con Godot 4.7.2, ejecutar `godot revision/ui_rev_02/exterior.tscn`. Las teclas F1 a F4 reinician la partida de demostración en el exterior, la mochila, Contención y el registro de radio respectivamente. Cada destino también tiene su propia escena en [revision/ui_rev_02](../../revision/ui_rev_02). Flechas para explorar, E para entrar, Tab para mover el foco e Intro para activar. Esc cierra la consulta de mochila o retrocede en la radio.

**Datos de prueba.** F1 empieza una partida nueva. F2 y F4 simulan un almacén completado, una transmisión recibida y los seis suministros del catálogo de cartas. F3 habilita la entrada a Contención con la tarjeta y los dos primeros desafíos completados. A partir de esos puntos se ejecutan las escenas, reglas y transmisiones del juego. Cambiar de escaparate descarta el progreso de esa demostración.

## Comparativas a 1280 × 720

Cada par comparte estado inicial, escena, cámara, semilla y personajes. Las capturas proceden del viewport de Godot Compatibility. Abrir cada imagen para verla a escala nativa.

| Escena | Base funcional | Propuesta | Cambio que debe evaluar dirección |
|---|---|---|---|
| Exploración y minimapa | [Antes](capturas/exterior-antes.png) | [Después](capturas/exterior-despues.png) | Cada cifra comparte fila con su escala. La placa termina por encima del minimapa y el foco comienza en la radio. Los destinos numerados del mapa siguen siendo pequeños al reducir la ventana. |
| Mochila llena | [Antes](capturas/mochila-antes.png) | [Después](capturas/mochila-despues.png) | Las filas originales exhiben iconos y nombres sin foco individual. Ahora se recorre una cuadrícula de dos columnas, se consulta una ficha y se vuelve con Esc. El contador distingue la mochila vacía de la llena. |
| Encuentro de Contención | [Antes](capturas/contencion-antes.png) | [Después](capturas/contencion-despues.png) | Los datos compiten por espacio en la franja inferior. Los marcos separan ambos combatientes y el foco comienza en la tirada normal. Revisar el tamaño de las instrucciones sobre el tablero. |
| Registro | [Antes](capturas/radio-antes.png) | [Después](capturas/radio-despues.png) | El foco original comienza en la salida. La propuesta enfoca la primera transmisión y muestra recibidas y pendientes con cifras y texto. |
| Sintonía | [Antes](capturas/sintonia-antes.png) | [Después](capturas/sintonia-despues.png) | Placa estable y lectura monoespaciada de mayor tamaño. Se conservan el aparato, el dial, el emisor y el texto. |

## Resto del recorrido en la base

| Pantalla | Hallazgo para dirección |
|---|---|
| [Menú principal](capturas/menu.png) | El título domina claramente. Las acciones secundarias ocupan el mismo ancho y peso que Jugar. |
| [Almacén y cartas](capturas/almacen.png) | El tablero y la lista lateral distinguen juego y colección. Los números de intento y los índices de cartas tienen poco peso frente al título. |
| [Laboratorio](capturas/laboratorio.png) | La tarjeta de referencia permite comparar el patrón. El texto de ayuda compite con las líneas y letras de la credencial. |
| [Derrota](capturas/derrota.png) y [victoria](capturas/victoria.png) | Se entiende cómo reiniciar. Ambas composiciones comparten casi toda su estructura y dependen sobre todo del encabezado y del gesto para distinguir el resultado. |
| [Epílogo](capturas/epilogo.png) | Siguiente y Ver resultado ocupan dos filas equivalentes. El foco distingue la continuación del salto al desenlace. |

## Componentes y contratos pendientes

La [biblioteca](../../revision/ui_rev_02/instrumentos.gd) deriva el tema de campo para compartir placas, bordes, foco, estados de botón, barras, ranuras y lecturas. El diálogo y los controles de combate y radio se componen con ese tema en el escaparate. Las barras combinan magnitud y cifra. El indicador de mensajes combina cantidad y estado escrito. Barlow Condensed identifica acciones e IBM Plex Mono presenta datos. El foco conserva el contorno ámbar de DIR-01.

- **Nicolain** · Confirmar navegación por ranura, consulta, retorno con Esc y foco de la mochila vacía. La vista consume el catálogo mediante `guardar_objeto` y `obtener_objetos`. El mismo ID se registra una sola vez. La consulta no consume ni equipa objetos.
- **Claude** · Para DIR-02, revisar lectura de la franja inferior de combate, densidad del HUD, tamaños de datos y tratamiento de las dos acciones del epílogo. Registrar qué patrones aprueba Mateo.
- **Antigravity** · Revisar foco audible al cambiar de vista y sincronía del golpe y del aro al caer. El combate usa los actores y las señales de la base.
- **Mateo** · Seleccionar los cambios que pueden pasar a interfaces oficiales. La integración de personajes queda pendiente de los maestros aprobados y su ficha de rejilla, pivote y tiempos.

## Reproducción de pruebas

Desde la raíz, importar con `godot --headless --import`. Ejecutar:

```sh
godot --headless --script revision/ui_rev_02/verificar.gd
godot --headless --fixed-fps 60 --script tests/int02_recorrido.gd
godot --headless --fixed-fps 60 tests/p0_integracion.tscn
godot --resolution 1280x720 --fixed-fps 60 --audio-driver Dummy --script revision/ui_rev_02/capturar.gd
```

La última orden requiere pantalla gráfica y escribe las 16 capturas. La prueba específica ejerce Tab, Intro, Esc y los cuatro atajos, verifica el foco, la consulta de objetos, la lectura de radio y la separación geométrica del minimapa. El recorrido INT-02 verifica accesos, minijuegos, marcas audiovisuales, epílogo y reinicio. P0 verifica victoria, derrota y abandono de Contención. Las tres pruebas funcionales pasaron. P0 emitió avisos de recursos durante el cierre del motor. La accesibilidad comprobada cubre teclado, foco y encuadre a 1280 × 720.

## Fase 2 · Revisión de DIR-02

El minimapa utiliza el mismo terreno y las mismas coordenadas a 1,55×. Cada recurso tiene cifra, pista con borde y relleno de 14 px; el indicador pasa a ámbar al 25 % y a coral al 10 %. Los títulos usan crema y el foco conserva su contorno ámbar. Las reglas del encuentro se leen a 22 px y Tab recorre tirada, impulso y retirada. La ventana utiliza el escalado del viewport de la base. La prueba recorre 960×540, 1024×768 y 1280×720.

| Vista | Base | Revisión |
|---|---|---|
| Menú | [Antes](capturas/menu.png) | [Acción principal](capturas/menu-despues.png) |
| Epílogo | [Antes](capturas/epilogo.png) | [Emisor y acciones](capturas/epilogo-despues.png) |
| Victoria | [Antes](capturas/victoria.png) | [Contacto restablecido](capturas/victoria-despues.png) |
| Derrota | [Antes](capturas/derrota.png) | [Fin de expedición](capturas/derrota-despues.png) |
| Inventario | [Vacío](capturas/mochila-vacia.png) | [Seis suministros](capturas/mochila-despues.png) |

Los pares anteriores de exterior, Contención, radio y Sintonía muestran el refinamiento de fase 2. Para revisar el arte, el inspector del escaparate permite asignar texturas por ID de suministro, reemplazos por textura de radio y un recurso SpriteFrames con acciones del actor. Los valores vacíos usan los recursos de la base. La presentación conserva los eventos del gesto original. La posición de los combatientes y las nuevas marcas de audio requieren revisión conjunta con Nicolain y Antigravity.
