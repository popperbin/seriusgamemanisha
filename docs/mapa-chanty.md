# Mapa exterior de Chanty

La rama recupera el mapa del prototipo local de Chanty. La escena conserva la disposición de las cuatro piezas del terreno, la cámara y el movimiento libre. El Cartógrafo camina y queda en reposo en las cuatro direcciones.

## Cómo probarlo

Abre el proyecto en Godot 4.7.2, espera a que se importen las texturas y pulsa F5. Elige **Jugar** en el menú principal. Recorre el mapa con las flechas y pulsa Enter cerca de un búnker. Puedes probar el mapa por separado abriendo [mapa_completo.tscn](../scenes/core/mapa_completo.tscn) y pulsando F6.

## Estado de integración

Jugabilidad hereda el terreno, la cámara y el jugador del prototipo. El jugador empieza sobre la carretera que cruza el centro del mapa. En el Almacén, el búnker pequeño de abajo a la izquierda, se consiguen recursos con Cartas. El Laboratorio está arriba a la derecha y entrega la tarjeta de acceso al resolver el Rompecabezas. Contención, el búnker grande de arriba a la izquierda, abre el combate de Dados cuando la tarjeta está en la mochila.

El minimapa de la esquina inferior izquierda muestra la posición del jugador. Las colisiones de los tres búnkeres vienen de `PRINCIPAL` y las entradas se colocan delante de las paredes. El botón **Volver al mapa** devuelve al jugador a la entrada y la mochila conserva los objetos durante la partida.

Los bordes del mapa, los acantilados, las rocas grandes y las construcciones se delimitan en [colisiones_entorno.tscn](../scenes/core/colisiones_entorno.tscn). Las formas están agrupadas por cuadrante para poder ajustarlas al editar el mapa.

Si lleva el botiquín del Almacén, la primera derrota en Contención lo consume y devuelve al jugador a la entrada con la tarjeta. Si pierde el segundo intento o pierde sin botiquín, puede empezar otra partida desde la pantalla de derrota.

Las cuatro imágenes se recuperaron byte por byte del ZIP entregado por Chanty y se conservan como arte de prototipo. El ZIP carece de créditos para las imágenes. Su procedencia y permiso de redistribución quedan por confirmar antes de incluirlas en una entrega pública del juego.
