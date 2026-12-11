# Mapa exterior de Chanty

El exterior usa el panorámico de `SUPER MAPA.rar`, ajustado al área de juego de 2688 × 1512. La arena, las luces y el calor se animan con las máscaras del archivo. La fábrica tiene humo animado y el vigilante del patio del sureste usa su animación de reposo.

## Cómo probarlo

Abre el proyecto en Godot 4.7.2, espera a que se importen las texturas y pulsa F5. Elige **Jugar** en el menú principal. Acércate a un búnker con WASD o las flechas para ver su terminal de acceso. Usa **Abrir compuerta** o pulsa Enter. Puedes probar el mapa por separado abriendo [mapa_completo.tscn](../scenes/core/mapa_completo.tscn) y pulsando F6.

La escena principal es [juego.tscn](../scenes/core/juego.tscn). `Menu` carga el menú al iniciar, `Jugabilidad` aloja la partida al pulsar **Jugar** y `Cinematicas` queda disponible para agregar cinemáticas. Al terminar la partida, **Volver al menú** abre el menú dentro de `Juego`.

## Estado de integración

El Cartógrafo empieza sobre la carretera que cruza el centro del mapa. En el Almacén, el búnker pequeño del suroeste, se consiguen recursos con Cartas. El Laboratorio entrega la tarjeta de acceso al resolver el Rompecabezas. Contención, el búnker grande del noroeste, abre el combate de Dados cuando la tarjeta está en la mochila.

En el minimapa, el punto verde muestra tu posición y el marcador azul señala el siguiente destino. La línea azul se recalcula al caminar y rodea las zonas bloqueadas. La misión te guía al Almacén, al Laboratorio, a Contención y a la Estación SIA del noreste. El icono **Mochila**, encima del minimapa, abre el inventario, y **Volver al mapa** te deja en la entrada del búnker.

El Almacén y el Laboratorio quedan cerrados cuando completas sus desafíos. Puedes volver a entrar si sales antes de ganar.

El icono **Radio** está disponible desde el inicio del mapa. Tras ganar un minijuego, el contador de señales nuevas parpadea al volver al mapa. Pulsa **Radio** cuando quieras leer la señal. Tras una derrota, los avisos quedan en silencio, y el final de partida perdida apaga la radio.

Los bordes, acantilados y construcciones del panorámico se delimitan en [colisiones_entorno.tscn](../scenes/core/colisiones_entorno.tscn). Las formas editables están agrupadas por cuadrante y los tres búnkeres tienen su propio grupo.

Al llegar a Contención por primera vez, la sed y la resistencia a la infección quedan al 10 %. Usa el agua y la inyección antes de entrar. Tras la primera derrota, el Cartógrafo vuelve a la entrada con la tarjeta, 1 de salud y ambas barras al 50 %. Si lleva un botiquín, el HUD le pide usarlo para recuperar 100 de salud. Sin botiquín puede iniciar el segundo combate con 1 PV. Ganar conserva las barras con los valores que tenían al entrar al combate.

Al vencer al Confinado, la señal de SIA queda guardada en la mochila. Sigue el minimapa hasta la estación del noreste y pulsa **Transmitir señal** o Intro junto a la entrada. El epílogo muestra la respuesta del Refugio 07. Si pierdes el segundo combate, la expedición termina con la estación sin señal. Las dos pantallas tienen un botón **Volver al menú**.

Las cuatro imágenes del prototipo siguen en `assets/mapa_exterior/` y coinciden con las de `MATNICHAN-mapa-Photoshop.zip`. El panorámico y sus recursos de Godot están en `assets/mapa_exterior/panoramico/`. Los archivos fuente carecen de créditos para las imágenes. Su procedencia y permiso de redistribución quedan por confirmar antes de incluirlas en una entrega pública del juego.

## Procedencia de las cuatro piezas de Chanty

Chanty entregó las cuatro piezas en el ZIP de su prototipo. El commit de recuperación `e8441c8accc1e3d3cd9d23688cc3de161d2732d2` fija las imágenes originales, su orden, el movimiento y el encuadre. Cada PNG mide 1344×756. La escena de integración conserva las cuatro posiciones, orientaciones y proporciones.

El 10 de diciembre de 2026, Mateo, como director de MATNICHAN, confirmó que Chanty generó íntegramente los cuatro fondos con inteligencia artificial y autorizó su incorporación y uso en el proyecto y su entrega académica. El nombre de la herramienta y la versión quedan pendientes de confirmación por Chanty. Los PNG originales carecen de metadatos del generador. El alcance documentado de la autorización es su uso en MATNICHAN.

| Pieza | Ubicación | Objeto Git del PNG original |
|---|---|---|
| 1 | Arriba izquierda | `ec2d27a19d15ca4593614b7e2ecbd7192731a83e` |
| 2 | Arriba derecha | `b9e6698c83b58a3b73069ec3bc5659418d8087a0` |
| 3 | Abajo izquierda | `4b33973d4f9b3526b91a5eb3654124ca16c0e151` |
| 4 | Abajo derecha | `7eca03c4d36d3d5c4ee315b0a20e3de0783fd7a0` |

Para comprobar los originales después de clonar, ejecutar `git diff --exit-code e8441c8 HEAD -- assets/mapa_exterior`. Abrir project.godot con Godot 4.7.2 y pulsar F5. [Accesos y límites](mapa-integracion.md).
