# El Confinado · producción de Contención

![Encuentro en Godot](encuentro.png)

Godot 4.7.2 · F6 en [encuentro.tscn](../../scenes/arte/contencion/encuentro.tscn). **Tirar dados**, **Impulsar**, **Retirarse** y **Reiniciar** permiten probar los tres resultados. Cada turno lo resuelve la escena de Nicolain. El escaparate escucha sus dos señales. El juego académico sigue teniendo su propia entrada en el proyecto.

[Ver los nueve movimientos](movimientos.gif) · [PNG por cuadro](fotogramas) · [Atlas transparente y SpriteFrames](../../assets/art_enm_02) · [Maestro editable en rejilla](../../tools/arte/confinado.py) · [Antes de producción](https://github.com/popperbin/seriusgamemanisha/blob/0d93324/docs/referencias-visuales/art-enm-01/combate-confinado.png)

La celda mide **56×66 px**, con origen entre los apoyos en **(28,66)**. El Cartógrafo usa su celda aprobada de 24×40. Ambas se muestran a ×4. Un surco bajo oculta el ojo cuando el cuerpo se repliega. La lona termina en el mismo borde irregular que el brazo. El manómetro pivota con el hombro y la abrazadera conserva la abertura durante el contacto. La bandeja queda al pie de la compuerta y dos grupos de rayas se ven cerca de la terminal. La puerta está cerrada.

## Sincronización para Antigravity

El nodo `Interfaz/EscenaActores` emite `marca_audio(evento, cuadro)`. Los índices comienzan en cero. Las marcas siguen la reproducción real del clip. Un turno nuevo cancela la secuencia visual anterior. Un reinicio también cancela su cierre. El temporizador se mide desde la entrada a **cada clip**. La escena de Nicolain ya reproduce la tirada y un sonido de resultado en el instante de resolver. Escuchar la marca para sincronizar capas de movimiento, evitando duplicar esos dos sonidos.

| Evento | Cuadros × ms | Lectura y punto de sincronía |
|---|---|---|
| reposo | 4 × 180 | Respiración en bucle de 720 ms. La marca de entrada se emite una vez. |
| impulso | 3 × 75 | Medidor del Ingeniero y arco local, ms 0. Añade 225 ms antes de la reacción. |
| preparacion | 3 × 90 | Carga del hombro y tensión de la lona, ms 0. Ataque a los 270 ms. |
| ataque | 4 × 65 | La marca adicional **contacto**, cuadro 1, llega a los 65 ms. Con preparación son 335 ms, o 560 ms si hubo impulso. |
| dano | 3 × 85 | Paso del Ingeniero y repliegue del cuerpo, contacto al inicio. Regresa a reposo a los 255 ms. |
| defensa | 3 × 95 | Empate. Se repliega y recupera el apoyo en 285 ms. |
| derrota | 4 × 120 | Cede el torso. **aro_suelo** en cuadro 3, a los 360 ms de este clip. Se sostiene la última pose. |
| victoria | 3 × 120 | El Confinado recupera altura cuando vence. El Ingeniero cae. |
| retirada | 4 × 100 | El Ingeniero gira y retrocede durante 400 ms. La mirada del jefe sigue el desplazamiento. |

`turno_resuelto` lleva los dos dados, impulso y los dos daños. Los daños se leen tal como llegan. `terminado("victoria")` corresponde a la caída del jefe. `terminado("derrota")` corresponde a la caída del Ingeniero. `abandono` inicia la retirada directamente. `cierre_visual` permite retirar la presentación tras la pose final. El pulso de contacto y el arco del medidor son un [efecto reutilizable](../../scenes/arte/contencion/pulso.gd). El jugador conserva los dados y PV visibles durante la reacción.

## Reproducir la comprobación

1. Importar el proyecto con Godot 4.7.2 y ejecutar `godot --fixed-fps 60 --script res://tests/arte_confinado.gd`. El ensayo exige las marcas de contacto y aro, impulso de 5 de energía y los tres resultados reales. Con imagen, guarda la captura inicial.
2. Para rehacer los 31 fotogramas y el atlas, ejecutar `python tools/arte/confinado.py` con Pillow. La paleta y las articulaciones se editan en el maestro.
3. Exportar los presets **Contencion Windows** y **Contencion Web**. Su etiqueta de exportación abre directamente el escaparate. En Windows el ejecutable produjo la [captura del arranque](windows.png). En Chrome, dos pulsaciones de Intro resolvieron dos rondas de la [exportación WebGL 2](web-ronda-02.png). Ambos usaron Compatibility.

La aprobación creativa del sprite producido corresponde a Mateo. [Orden ART-D13](https://github.com/popperbin/seriusgamemanisha/pull/22#issuecomment-7600651283) · [Producción](https://github.com/popperbin/seriusgamemanisha/issues/25)
