# Hoja de sincronía · Antigravity

Los tiempos empiezan en el primer cuadro de cada gesto. La hoja del Cartógrafo usa duración uniforme; Godot emite `AnimatedSprite2D.frame_changed` al cambiar de cuadro. La columna de acento propone dónde ensayar la capa de sonido. Los índices empiezan en cero.

| Movimiento del Cartógrafo | Duración nativa | Acento para AUD-01 |
|---|---|---|
| Marcha en cuatro rumbos | 6 × 125 ms, ciclo 750 ms | Probar apoyos en cuadros 0 y 3 (0 y 375 ms). Vincular al desplazamiento real y cortar al entrar en reposo. |
| Reposo | 2 × 667 ms | Ambiente continuo. El contorno oscila sin pisada. |
| Radio | 5 × 200 ms | Alzar el medidor en 0 ms. Probar el contacto del mando en cuadro 2, 400 ms. |
| Interacción y sorpresa | 5 × 143 ms | Un roce de material en la extensión del brazo, cuadro 2, unos 286 ms. |
| Daño | 4 × 143 ms | Ataque del sonido en el primer cuadro del retroceso. |
| Victoria | 6 × 167 ms | Gesto completo de 1 s. Reservar el cierre para cuadro 5, unos 833 ms. |
| Derrota | 5 × 200 ms | Descenso en el primer cuadro y apoyo en el cuadro 4, 800 ms. |

En combate los gestos del Cartógrafo se sincronizan con el jefe y pueden terminar antes que el clip nativo. Usar como reloj compartido las marcas de **contacto**, **aro_suelo** y el comienzo de cada pose del Confinado. El encuentro puede reiniciarse, se puede abandonar y una tirada rápida interrumpe la presentación anterior. [Tiempos efectivos y encaminamiento de eventos de combate](https://github.com/popperbin/seriusgamemanisha/tree/arte/art-enm-02/docs/art-enm-02)

| Evento de interfaz | Punto de enganche | Temporización |
|---|---|---|
| Foco de teclado y confirmación | `Control.focus_entered` y `Button.pressed` | Foco suave al cambiar de control, confirmación al activar. El foco inicial se establece al abrir la pantalla. |
| Radio pendiente | Regreso al exterior con mensajes sin leer | El aviso sube en 900 ms y baja en 900 ms. Si se añade un aviso audible, emitirlo una vez por llegada. |
| Lectura en Sintonía | Apertura de R01–R03 o avance de línea en E01 | El cambio visual es inmediato. La lectura la avanza el jugador. Refugio 07 usa señal y rótulo. |
| Inventario | Botón Mochila y retorno al exterior | Cambio inmediato de pantalla. Un sonido breve de cierre puede terminar tras el retorno. |

Los audios existentes de tirada/resultado ya se reproducen en el controlador de Nicolain. Los acentos propuestos corresponden a producción de sonido pendiente de Antigravity. [SpriteFrames del Cartógrafo](../../assets/art_char_01/cartografo/acciones.tres)
