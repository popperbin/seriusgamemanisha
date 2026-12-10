# Exterior de Chanty

Chanty entregó las cuatro piezas en el ZIP de su prototipo. El commit de recuperación `e8441c8accc1e3d3cd9d23688cc3de161d2732d2` fija las imágenes originales, su orden, el movimiento y el encuadre. Cada PNG mide 1344×756. La escena de integración conserva las cuatro posiciones, orientaciones y proporciones.

El 10 de diciembre de 2026, Mateo, como director de MATNICHAN, confirmó que Chanty generó íntegramente los cuatro fondos con inteligencia artificial y autorizó su incorporación y uso en el proyecto y su entrega académica. El nombre de la herramienta y la versión quedan pendientes de confirmación por Chanty. Los PNG originales carecen de metadatos del generador. El alcance documentado de la autorización es su uso en MATNICHAN.

| Pieza | Ubicación | Objeto Git del PNG original |
|---|---|---|
| 1 | Arriba izquierda | `ec2d27a19d15ca4593614b7e2ecbd7192731a83e` |
| 2 | Arriba derecha | `b9e6698c83b58a3b73069ec3bc5659418d8087a0` |
| 3 | Abajo izquierda | `4b33973d4f9b3526b91a5eb3654124ca16c0e151` |
| 4 | Abajo derecha | `7eca03c4d36d3d5c4ee315b0a20e3de0783fd7a0` |

Para comprobar los originales después de clonar, ejecutar `git diff --exit-code e8441c8 HEAD -- assets/mapa_exterior`. Abrir project.godot con Godot 4.7.2 y pulsar F5. [Accesos y límites](mapa-integracion.md).
