# Cartógrafo de señales · animación 24×40

Mateo aprobó la representación A de 24×40 para producción. El primer cuadro de reposo sur conserva píxel por píxel el PNG aprobado. Los perfiles muestran el casco de lado y la mochila detrás del torso. Al girar hacia el norte se ven el correaje y el rollo de la mochila.

![Reposos, pasos y gestos del Cartógrafo](movimiento.gif)

[Hoja PNG](../../../../assets/art_char_01/cartografo/acciones.png) · [Fotogramas recortados y tiempos para Godot](../../../../assets/art_char_01/cartografo/acciones.tres) · [Personaje con pivote](../../../../assets/art_char_01/cartografo/cartografo.tscn)

Cada celda mide 24×40. El origen local está entre las botas, en (12,40) desde la esquina superior izquierda. El atlas se lee de izquierda a derecha por fila. Las celdas sobrantes son transparentes.

| Filas desde 1 | Animación | Cuadros por fila | FPS | Reproducción |
|---|---|---:|---:|---|
| 1–2 | Reposo y caminar sur | 2 / 6 | 1,5 / 8 | Bucle |
| 3–4 | Reposo y caminar norte | 2 / 6 | 1,5 / 8 | Bucle |
| 5–6 | Reposo y caminar este | 2 / 6 | 1,5 / 8 | Bucle |
| 7–8 | Reposo y caminar oeste | 2 / 6 | 1,5 / 8 | Bucle |
| 9 | Radio | 5 | 5 | Una vez, mantiene la escucha |
| 10 | Interacción | 5 | 7 | Una vez, vuelve al apoyo |
| 11 | Sorpresa | 5 | 7 | Una vez |
| 12 | Victoria | 6 | 6 | Una vez |
| 13 | Daño | 4 | 7 | Una vez |
| 14 | Derrota | 5 | 5 | Una vez, queda de rodillas |

En Godot 4.7.2, abrir la escena [escaparate/cartografo.tscn](../../../../escaparate/cartografo.tscn) y pulsar F6 para ver las 14 secuencias. Para verificar el recurso automáticamente, ejecutar desde la raíz:

~~~sh
godot --headless --fixed-fps 60 res://escaparate/cartografo.tscn -- --verificar
~~~

La prueba espera la señal de fin de cada gesto y la de ciclo completo de cada reposo y marcha. Las pruebas iniciales de escala se conservan en [P1](../p1/README.md).
