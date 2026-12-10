# Integración del MVP · issue 13

| Contribución | Revisión de origen | Alcance |
| --- | --- | --- |
| develop | 13a3ffe01245c6d65b56f0a5f29d7c1261050c67 | Base de integración, diseño y guion |
| Nicolain | 44a233002fa3d5f7ee799bb8207d056d5a3b248b | Parejas y mochila, rompecabezas deslizante, credencial y combate de Contención |
| Chanty | e8441c8accc1e3d3cd9d23688cc3de161d2732d2 | Composición del exterior, cámara, movimiento y piezas privadas para probar |
| ART-PROD-01 | 704e755 | Interiores provisionales y compuerta |

## Prueba local con Godot 4.7.2

En una copia de esta rama, recuperar las cuatro piezas originales desde la rama de Chanty para revisión privada. El comando de restauración se usa en una copia nueva o con la carpeta ausente. La carpeta está excluida de Git en esta rama. El ZIP entregado al equipo carece de créditos. La exportación que contenga las piezas y las capturas del exterior quedan pendientes de acreditar su redistribución.

~~~powershell
git fetch origin chanty
git restore --source=e8441c8accc1e3d3cd9d23688cc3de161d2732d2 --worktree -- assets/mapa_exterior
godot --headless --editor --path . --import
godot --path .
~~~

[Plano, accesos y ensayo de recorrido](mapa-integracion.md). Mateo aprobó el Cartógrafo de 24×40. El exterior usa sus cuatro marchas con los pies en la posición del jugador, a dos unidades de mundo por píxel. El flujo reproduce los gestos de radio, acceso y resultado. La hoja y la prueba visual están en el [PR artístico #12](https://github.com/popperbin/seriusgamemanisha/pull/12). Para revisar la integración con los cambios de Chanty y Nicolain se debe respetar la historia de sus aportaciones. El PR ya contiene el commit de Nicolain. Si Chanty incorpora su prototipo a develop, conciliar project.godot y la escena de mapa antes de fusionar y revisar la licencia de los fondos también en la rama destino.

## Contrato del recorrido

Cada capa comunica su propio resultado. El almacén recupera suministros para la mochila, el laboratorio expone la tarjeta y Contención expone la energía efectivamente gastada. El mapa retoma su posición y las recompensas se aplican una vez. Se ha fijado un máximo de 18 intentos en parejas y salud cero termina la expedición. Se puede ignorar la radio.

## Pruebas para la revisión

- Abrir el proyecto con F5. Desde el menú se puede consultar Cómo jugar y pasar por la introducción hasta el exterior. Las áreas de acceso se activan con E o Intro. El avance sigue almacén, laboratorio y contención.
- La prueba de integración se ejecuta con `godot --headless --path . res://tests/p0_integracion.tscn`. Las pruebas automatizadas acortan los tiempos de decisión. La duración de 5–10 minutos queda pendiente de una partida humana cronometrada.
- [Prueba de las tres capas de Nicolain](evidencias-integracion/minijuegos.log.txt). Se resolvieron las seis parejas y el tablero deslizante con movimientos legales. Se comprobaron la tarjeta, la salida por abandono y las tiradas de victoria y derrota con impulso.
- [Recorrido y cuatro bordes físicos](evidencias-integracion/recorrido.log.txt) · [Flujo de integración](evidencias-integracion/flujo.log.txt) · [Arranque web en Chrome](evidencias-integracion/menu-web.png).
- La posición final de los accesos espera validación de Chanty. Los permisos de las cuatro imágenes siguen pendientes. El ejecutable web con esos fondos se probó localmente y queda en la máquina de revisión.

Capturas de las escenas de Nicolain a 1280 × 720. [Parejas](evidencias-integracion/almacen.png) · [Rompecabezas](evidencias-integracion/laboratorio.png) · [Dados](evidencias-integracion/contencion.png).
