# Exterior jugable · integración P0

## Escala para QA P1

Con la ventana a 1280×720, Pantalla/Mundo renderiza 640×360 y Pantalla amplía el resultado 2× con vecino más próximo. El zoom uniforme (0.5, 0.5) conserva 1280×720 unidades visibles. El terreno sigue a escala mundial 1:1. El detalle fino del fondo se simplifica y cada píxel renderizado ocupa un bloque de 2×2 en la captura. El menú y los niveles usan su propio renderizado.

El Cartógrafo aprobado de 24×40 se dibuja a 48×80 de pantalla con los pies sobre la posición del cuerpo.

## Recorrido

Origen del jugador (0, 0). Las flechas o la cruceta mueven el Cartógrafo a 100 unidades por segundo. Pulsa E o la acción ui_accept dentro del área circular de radio 52. La raíz emite acceso(id: String) al interactuar. Los rótulos señalan las entradas.

| ID | Centro mundial (x, y) | Dirección desde el origen |
|---|---|---|
| almacen | (-1008, -468) | Noroeste |
| laboratorio | (1080, 84) | Este |
| contencion | (-976, 484) | Suroeste |

El perímetro físico está en x = ±1344 e y = ±756. El cuerpo mide 20×20. Los cuatro extremos accesibles de su centro son aproximadamente ±1334 y ±746. El movimiento interior sigue siendo libre.

## Ciclo de vida y prueba

Instancia scenes/core/mapa_completo.tscn una vez por partida y conecta acceso al controlador. Llama a activar_exterior(false) al entrar al nivel y activar_exterior(true) al regresar. La posición física reside en CharacterBody2D, hijo de la raíz. Su RemoteTransform2D sincroniza Avatar y la cámara suavizada en el subviewport.

Las cuatro texturas están referenciadas directamente en la escena y se incluyen en las exportaciones. [Procedencia y autorización](mapa-chanty.md).
