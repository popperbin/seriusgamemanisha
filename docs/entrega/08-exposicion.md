# Guion de exposición y demostración · INT-04

Duración prevista: **12 minutos** (7 de diapositivas, 5 de demostración) más preguntas. El docente no ha fijado un tiempo conocido: si es menor, saltar las diapositivas 7, 9 y 10.

Las mismas notas están dentro de la [presentación](MATNICHAN-presentacion.pptx), en el panel de notas de cada diapositiva. El reparto de voces es una propuesta.

## Exposición

| # | Diapositiva | Quién | Tiempo | Qué decir |
|---|---|---|---|---|
| 1 | Portada | Mateo | 20 s | «Somos Mateo, Nicolain y Chanty. Esto es MATNICHAN: Última Señal, un videojuego serio sobre decidir cuando los recursos no alcanzan.» |
| 2 | Problema y justificación | Mateo | 40 s | «En una emergencia se decide con poco y con información dudosa, y casi nunca se ha practicado. Un juego deja equivocarse sin consecuencias.» |
| 3 | Objetivos | Mateo | 30 s | Leer el general. «De los específicos, cada uno corresponde a una parte del juego.» |
| 4 | Propuesta educativa | Mateo | 40 s | Recorrer la tabla. «El público que proponemos son jóvenes y adultos desde 14 años, en un aula.» |
| 5 | Concepto | Chanty | 30 s | «Exploras, entras a tres instalaciones, resuelves un desafío en cada una y cuidas cuatro recursos.» |
| 6 | Narrativa | Mateo | 40 s | «Una máquina sigue pidiendo ayuda años después. Descubrir que era una grabación es el final; que alguien conteste, la esperanza.» No contar quién contesta. |
| 7 | Personajes y arte | Chanty | 30 s | Mostrar al Ingeniero, el Confinado y el mapa. «Pixel art en vista tres cuartos.» |
| 8 | Mecánicas | Nicolain | 60 s | Parejas, rompecabezas, dados. «Gastar energía sube la probabilidad de ganar de 50 a 81 %. Esa es la decisión.» |
| 9 | Arquitectura | Nicolain | 30 s | «Cada desafío es una escena que avisa su resultado con una señal. Solo un script toca los recursos.» |
| 10 | Proceso | Chanty | 30 s | «Prototipo, producto mínimo y una segunda versión con audio y arte. Cada tarea en su rama.» |
| 11 | Demostración | Nicolain | 5 min | Pasar al juego. |
| 12 | Pruebas | Nicolain | 30 s | «Pruebas automatizadas y recorridos sobre los ejecutables. Lo que falta: probarlo con usuarios.» |
| 13 | Equipo e IA | Mateo | 40 s | Decir qué hizo cada uno y **declarar el uso de IA sin que lo pregunten**. |
| 14 | Conclusiones | Mateo | 30 s | «Tenemos un juego completo. El siguiente paso es saber si enseña.» |

## Demostración en vivo (5 minutos) · INT-04

**Antes:** abrir `MATNICHAN.exe` de la candidata INT-04 (SHA de la PR), comprobar el volumen, dejarlo en el menú. Haber jugado una partida completa ese mismo día.

| Min | Hacer | Decir |
|---|---|---|
| 0:00 | **Jugar**. Leer la primera transmisión (R00) en la Sintonía | «Esta voz es el motivo del viaje.» |
| 0:30 | Seguir el minimapa hasta el **Almacén**. **Intro** | «El minimapa siempre marca el siguiente destino.» |
| 1:00 | Formar dos o tres parejas, leer un consejo y terminar | «Aquí está el contenido educativo.» |
| 2:00 | Al salir baja el hambre: abrir **Mochila** y comer. Abrir **Radio** y leer D01 | «Supervivencia y archivo: cada objeto tiene un uso.» |
| 2:45 | **Laboratorio**: mover unas piezas | «Resolver por pasos. Da la tarjeta de Contención.» |
| 3:30 | **Contención**: beber agua, aplicar inyección, entrar, **Tirar dados** e **Impulsar** | «Hay que prepararse antes de entrar.» |
| 4:30 | Volver a las diapositivas con las capturas del epílogo y del final | «Al transmitir se descubre que era una grabación: responde Refugio 07.» |

Atajos si se va el tiempo:

- No terminar el rompecabezas: pasar a las diapositivas y narrar el resto.
- La primera derrota en Contención no termina la partida; la segunda sí (regla en revisión).
- Capturas de respaldo: [docs/int-04/capturas](../int-04/capturas).

## Plan sin Internet

El juego **no necesita Internet**. Con Internet también se puede jugar en <https://matnichan.vercel.app>; mientras no se actualice, allí está la versión anterior, que muestra un texto de más en el epílogo. Para la demostración, usar el ejecutable.

1. **Principal:** el ejecutable de Windows, copiado en el computador y en una memoria USB.
2. **Si Windows lo bloquea:** la versión web en local. En la carpeta descomprimida: `python -m http.server 8000 --bind 127.0.0.1` y abrir `http://127.0.0.1:8000`. Requiere Python instalado.
3. **Si nada abre:** las [capturas](07-pruebas.md#recorrido-visual-con-ventana-real) están incluidas en la presentación (diapositiva 11). Conviene grabar antes un video corto de una partida.

## Lista antes de salir

- [ ] Presentación abierta una vez en el computador que se usará
- [ ] `MATNICHAN-Windows-cf9ffb7.zip` descomprimido y probado, en disco y en USB
- [ ] Una partida completa jugada y cronometrada
- [ ] Cargador, adaptador de video y audio
- [ ] [Preguntas probables](09-preguntas.md) leídas por los tres
