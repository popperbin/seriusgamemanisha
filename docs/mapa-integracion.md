# Exterior jugable · integración P0

## Escala para QA P1

Con la ventana a 1280×720, Pantalla/Mundo renderiza 640×360 y Pantalla amplía el resultado 2× con vecino más próximo. El zoom uniforme (0.5, 0.5) conserva 1280×720 unidades visibles. El terreno sigue a escala mundial 1:1. El detalle fino del fondo se simplifica y cada píxel renderizado ocupa un bloque de 2×2 en la captura. El menú y los niveles usan su propio renderizado.

Para comparar héroes, sitúa el Sprite2D bajo Pantalla/Mundo/Avatar con escala (2, 2), filtro nearest y los pies sobre el punto del marcador. Oculta el polígono provisional al capturar. El tamaño esperado en pantalla para 24×32, 24×40 y 32×48 es 48×64, 48×80 y 64×96 respectivamente. Usa la misma pose, ventana y coordenadas en cada prueba. La comparativa privada del reescalado usa el acceso del almacén. Las tres capturas del Cartógrafo usan el origen y una misma cámara.

## Recorrido

Origen del jugador (0, 0). Las flechas o la cruceta mueven el marcador a 100 unidades por segundo. Pulsa E o la acción ui_accept dentro del área circular de radio 52. La raíz emite acceso(id: String) al interactuar. Los rótulos señalan las entradas.

| ID | Centro mundial (x, y) | Dirección desde el origen |
|---|---|---|
| almacen | (-1008, -468) | Noroeste |
| laboratorio | (1080, 84) | Este |
| contencion | (-976, 484) | Suroeste |

El perímetro físico está en x = ±1344 e y = ±756. El cuerpo mide 20×20. Los cuatro extremos accesibles de su centro son aproximadamente ±1334 y ±746. El movimiento interior sigue siendo libre.

## Ciclo de vida y prueba

Instancia scenes/core/mapa_completo.tscn una vez por partida y conecta acceso al controlador. Llama a activar_exterior(false) al entrar al nivel y activar_exterior(true) al regresar. La posición física reside en CharacterBody2D, hijo de la raíz. Su RemoteTransform2D sincroniza Avatar y la cámara suavizada en el subviewport.

Los cuatro PNG privados son opcionales para importar. Si están disponibles localmente en assets/mapa_exterior, Godot importa las piezas y el mapa las carga por ruta en sus posiciones originales. El flujo de juego muestra la pantalla de instalación cuando faltan. Para probar la geometría sin fondos, ejecuta directamente la escena del mapa.

Validado en Godot 4.7.2 con recorrido entre las tres entradas, interacción, suspensión y regreso, colisión contra cada borde y prueba tests/p0_integracion.tscn. Una copia sin caché ni PNG privados importó y arrancó el proyecto. La escena del mapa también pasó el recorrido en esa copia.
