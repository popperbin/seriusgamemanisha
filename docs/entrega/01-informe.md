# MATNICHAN: Última Señal

**Videojuego serio sobre decisiones con recursos limitados y preparación ante emergencias**

Diseño y Desarrollo de Videojuegos · Ingeniería en Informática · Universidad de Caldas

Equipo: Mateo, Nicolain y Chanty · 11 de diciembre de 2026

## Resumen

MATNICHAN: Última Señal es un videojuego serio en 2D desarrollado en Godot 4.7.2 para Windows y navegador. El jugador es un ingeniero que, años después de una catástrofe, sigue una transmisión de radio a través de tres instalaciones abandonadas. En cada una resuelve un desafío (parejas, rompecabezas y combate con dados) mientras administra agua, comida, salud y energía. El producto mínimo viable se puede completar de principio a fin, con rutas de victoria y de derrota. En este documento se presentan el problema, los objetivos, el diseño, el proceso de desarrollo, las pruebas y las limitaciones.

## 1. Problemática

En una emergencia hay que decidir con recursos limitados, información incompleta y avisos automáticos que no siempre dicen la verdad. Son decisiones que casi nunca se practican antes de necesitarlas, y las recomendaciones básicas de preparación (qué guardar, dónde refugiarse, cómo informarse) suelen conocerse poco.

## 2. Justificación

Un videojuego permite equivocarse sin consecuencias reales y volver a intentarlo. MATNICHAN incorpora el contenido dentro de la acción: las recomendaciones aparecen al recuperar cada suministro y administrar recursos es la condición para avanzar. Su ambientación plantea además una pregunta para el aula: si una sociedad delega todas sus decisiones en una máquina, ¿qué le queda cuando la máquina falla?

## 3. Objetivos

**General.** Desarrollar un videojuego serio que permita practicar la toma de decisiones con recursos limitados y reconocer medidas básicas de preparación ante una emergencia.

**Específicos.**

1. Planificar el uso de cuatro recursos que se consumen y se recuperan.
2. Reconocer suministros de emergencia y su utilidad.
3. Resolver un problema espacial paso a paso.
4. Valorar un riesgo y decidir cuándo gastar un recurso para mejorar la probabilidad de éxito.
5. Distinguir un mensaje automático de una respuesta humana.

## 4. Público objetivo

Jóvenes y adultos desde los 14 años, con o sin experiencia en videojuegos, en un aula o taller: unos 10 minutos de juego y una conversación posterior.

## 5. Fundamentos pedagógicos

Un juego serio es el que tiene la educación como propósito principal (Michael y Chen, 2006). Para diseñarlo se usó la relación entre mecánicas, dinámicas y experiencia del marco MDA (Hunicke et al., 2004): un coste de entrada obliga a reservar recursos y eso produce tensión de supervivencia. El diseño aplica retroalimentación inmediata, error seguro y repetición. Según el modelo G/P/S (Djaouti et al., 2011), es un juego con metas y reglas, de propósito educativo, dirigido a público escolar y general. Los consejos de emergencia se basan en guías de los Centers for Disease Control and Prevention (CDC).

## 6. El videojuego

Una voz pide por radio: «Restablezcan la conexión. No dejen que esta sea nuestra última señal». El ingeniero recorre el mapa y entra en tres instalaciones, en orden.

![Exterior](evidencias/05-exterior.png)

| Instalación | Desafío | Aprendizaje | Premio |
|---|---|---|---|
| Almacén | 6 parejas en 18 intentos | Suministros de emergencia y memoria visual | Agua y comida |
| Laboratorio | Rompecabezas deslizante | Resolución de problemas | Salud y tarjeta de acceso |
| Contención | Dados contra el Confinado | Riesgo y probabilidad | Energía y llave |

![Almacén](evidencias/06-almacen.png)

En el combate, gastar energía para sumar 1 al dado sube la probabilidad de ganar el encuentro del 50 % al 81 %. El jugador decide si ese gasto vale la pena.

![Contención](evidencias/14-contencion.png)

Al final descubre que la llamada era una grabación. Habla él, y alguien contesta.

## 7. Proceso de desarrollo

Desarrollo iterativo con prototipos y un producto mínimo viable. Cada tarea se hizo en una rama con su *pull request*, para revisar antes de integrar.

| Fecha | Etapa | Resultado |
|---|---|---|
| 9-dic | Concepto | Identidad, universo, diseño inicial y plan de trabajo |
| 10-dic, mañana | Prototipos | Pruebas de arte; minijuegos de parejas y rompecabezas |
| 10-dic, tarde | MVP (v0.1) | Mapa exterior, tres desafíos y final integrados |
| 10-dic, noche | v0.2 | Arte del protagonista y del enemigo, interfaz, radio, audio y créditos |
| 10-dic, cierre | Versión final | Corrección del epílogo e integración final del recorrido de Chanty |

Herramientas: Godot 4.7.2, GDScript, Git y GitHub, y agentes de inteligencia artificial para arte, audio, código y documentación, bajo dirección y aprobación humana.

Arquitectura: un controlador central cambia de pantalla, un estado global es el único que modifica los recursos y cada desafío es una escena independiente que comunica su resultado mediante señales.

## 8. Pruebas y resultados

> **INT-04 (11-dic-2026):** la versión final integra el juego jugable de Nicolain con la línea académica. Un recorrido automatizado de 67 comprobaciones (del menú al epílogo, derrota, botiquín y reinicio) pasa en Godot y en Chromium; se generan paquetes Web y Windows con SHA-256. Ver [pruebas](07-pruebas.md) y [informe INT-04](../int-04/README.md).

| Prueba | Resultado |
|---|---|
| Cinco pruebas automatizadas del proyecto, incluida una de audio | Superadas |
| Recorrido completo sobre los paquetes de Windows y Web | Llega al final en ambos |
| Recorrido con ventana real, victoria y derrota | 24 capturas; sin cierres inesperados |
| Paquete web final en un navegador (en local) | Menú, introducción y exterior sin errores en consola |
| Prueba con jugadores humanos | **No realizada** |

Un defecto visible en el epílogo, un dato vacío junto al nombre del Ingeniero, se detectó en las pruebas y se corrigió en la versión final.

## 9. Equipo y herramientas

| Integrante | Aporte principal |
|---|---|
| Mateo | Dirección creativa, narrativa, identidad y aprobación; coordinación |
| Nicolain | Minijuegos, combate con dados e inventario |
| Chanty | Mapa exterior y su recorrido |

Se usaron Claude (documentación, narrativa, arte inicial y despliegue), Astra (arte e integración), Antigravity (audio) y ChatGPT (apoyo creativo). Chanty generó los fondos del exterior con inteligencia artificial.

## 10. Limitaciones

No se ha medido el aprendizaje ni la duración con jugadores. Solo la salud en cero produce la derrota; los otros recursos en cero no tienen efecto. No hay resumen educativo al final ni guardado de partida.

## 11. Conclusiones y trabajo futuro

Se construyó un producto mínimo viable completo que une narrativa, tres mecánicas distintas y gestión de recursos. Separar cada desafío en una escena con un contrato de señales permitió que varias personas y herramientas trabajaran en paralelo. La principal tarea pendiente es probarlo con usuarios para saber si cumple sus objetivos educativos. Después: resumen de aprendizaje, consecuencias para cada recurso y objetos utilizables.

## Referencias

- Centers for Disease Control and Prevention. (s. f.). *Prepárese para emergencias por radiación*. <https://www.cdc.gov/radiation-emergencies/es/features/para-todos.html>
- Djaouti, D., Alvarez, J., y Jessel, J.-P. (2011). Classifying serious games: The G/P/S model. En P. Felicia (Ed.), *Handbook of research on improving learning and motivation through educational games*. IGI Global.
- Hunicke, R., LeBlanc, M., y Zubek, R. (2004). MDA: A formal approach to game design and game research. *AAAI Workshop on Challenges in Game AI*.
- Michael, D., y Chen, S. (2006). *Serious games: Games that educate, train, and inform*. Thomson Course Technology.

Jugar en línea: <https://matnichan.vercel.app>

Repositorio: <https://github.com/popperbin/seriusgamemanisha>
