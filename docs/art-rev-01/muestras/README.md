# El Confinado · tres muestras para dirección

Desde el menú de MATNICHAN, abrir **Muestras de Contención** y elegir la rejilla. Cada botón cambia únicamente el dibujo del antagonista. El Cartógrafo A usa sus animaciones originales de 24×40. El recinto, la cámara, el punto entre los pies y el factor entero ×4 son comunes a las tres capturas. **Volver** regresa al menú. **Jugar** abre la campaña con los recursos de combate de INT-02.

![Comparativa a tamaño de juego](comparativa.png)

| Propuesta | Lectura a 1280×720 | Captura completa |
|---|---|---|
| 48×56 | El brazo libre deja más aire junto al torso. El ojo y el cobre de la muñeca destacan a distancia. | [48×56](contencion_48x56.png) |
| 56×56 | La misma altura y ocho columnas más ensanchan la espalda y cargan el peso sobre el cabestrillo. | [56×56](contencion_56x56.png) |
| 56×66 | Las diez filas adicionales alargan el brazo libre y separan mandíbula, rodillas y dedos. Recupera la relación de alturas de DIR-01 v1.0. | [56×66](contencion_56x66.png) |

**Fuente y construcción.** Astra trazó las tres poses en sus rejillas finales a partir del [sprite de combate inferior](../maestros/confinado-modelo.png) de la [lámina de dirección](https://github.com/popperbin/seriusgamemanisha/blob/0d93324/docs/referencias-visuales/art-enm-01/confinado.png). Las masas de color forman el lomo encorvado, la mano caída, la lona ocre y el aro abierto. El perfil del ojo, la dentadura y la aguja se resuelven en píxeles enteros. Los PNG tienen alfa binario. [Maestro de trazado](../../../tools/art_rev_01/muestras.py) · [PNG nativos](../../../assets/art_rev_01/muestras)

**Equipo de campo.** La mochila de lona tiene solapa con dos hebillas, la radio conserva antena y dial, y una banda clara identifica el botiquín. Cada pieza se dibujó en una matriz de 24×24. La franja del selector permite ver las tres juntas a ×2. El exterior y el inventario usan los mismos dibujos, incluidos foco y mensajes pendientes. [Exterior y HUD](exterior.png) · [Inventario con seis objetos](mochila.png) · [Matrices editables](../../../tools/art_rev_01/equipo_muestra.py)

**Verificación.** Godot 4.7.2 Compatibility abrió las tres opciones, comprobó su escala y pivote, y volvió al menú con el mismo saldo. P0 pasó los tres desenlaces del combate y la recuperación de suministros. El recorrido integrado atravesó las tres puertas de Chanty y alcanzó el epílogo. Chrome/WebGL2 abrió el selector en la exportación Web y dibujó la muestra 56×66 con el mismo resultado que el motor de escritorio en el área del jefe. [Captura Web](contencion-web.png)

Para repetir la captura, ejecutar `godot --fixed-fps 60 --script res://tests/muestras_contencion.gd` desde el proyecto y después `python tools/art_rev_01/lamina_muestras.py`. La aprobación de la silueta y del equipo corresponde a Mateo antes de retomar la animación.
