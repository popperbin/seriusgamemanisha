# MATNICHAN: Última Señal · Documento de diseño del juego (GDD)

Versión del documento: cierre académico, diciembre de 2026 · Describe el juego **v0.2 (`cf9ffb7`)**.

**Estados:** ✅ Implementado (se puede probar en la v0.2) · 🔧 En integración (hecho en una rama, no incluido) · 💡 Propuesta futura.

## 1. Concepto general

**El mundo dejó de hablar. Algo sigue transmitiendo.**

Aventura narrativa de misterio postapocalíptico y supervivencia estratégica en 2D. Un ingeniero de sistemas oye una transmisión que pide restablecer la conexión. Recorre tres instalaciones abandonadas, resuelve un desafío de mesa en cada una, administra cuatro recursos y descubre quién está al otro lado.

| | |
|---|---|
| Género | Aventura narrativa y supervivencia estratégica, *serious game* |
| Vista | 2D: exterior cenital e interiores en perspectiva 3/4 |
| Plataformas | Windows y navegador |
| Motor | Godot 4.7.2 |
| Duración prevista | 5 a 10 minutos (sin medir con jugadores) |
| Jugadores | Uno |

## 2. Problemática educativa y justificación

*Redactado en este cierre a partir del diseño del 9-dic y de los contenidos que ya están en el juego.*

**Problemática.** En una emergencia hay que decidir con recursos limitados, información incompleta y avisos automáticos que no siempre dicen la verdad. Son decisiones que casi nunca se practican antes de necesitarlas, y las recomendaciones básicas de preparación (qué guardar, dónde refugiarse, cómo informarse) suelen conocerse poco.

**Justificación.** Un videojuego permite equivocarse sin consecuencias reales y repetir. MATNICHAN mete el contenido dentro de la acción: las recomendaciones de preparación aparecen al recuperar cada suministro, y gestionar recursos es la condición para avanzar. La ambientación añade una pregunta para discutir en clase: **si una sociedad delega todas sus decisiones en una máquina, ¿qué le queda cuando la máquina falla?**

## 3. Objetivos

**General.** Desarrollar un videojuego serio que permita practicar la toma de decisiones con recursos limitados y reconocer medidas básicas de preparación ante una emergencia.

**Específicos.**

| # | Objetivo | Dónde se trabaja | Qué observa un evaluador |
|---|---|---|---|
| O1 | Planificar el uso de agua, comida, salud y energía | Coste de entrada y recompensas | Recursos con los que termina la partida |
| O2 | Reconocer suministros de emergencia y para qué sirven | Parejas del Almacén | Parejas encontradas, intentos, dato leído |
| O3 | Resolver un problema espacial paso a paso | Rompecabezas del Laboratorio | Movimientos usados |
| O4 | Valorar un riesgo y decidir cuándo gastar para mejorar la probabilidad | Dados de Contención | Uso del impulso |
| O5 | Distinguir un mensaje automático de una respuesta real | Radio y epílogo | Conversación posterior |

Son objetivos de diseño. **No se ha medido aprendizaje con usuarios.**

## 4. Público objetivo

*Propuesta de este cierre; falta confirmación de Mateo.*

Jóvenes y adultos desde los 14 años, con o sin experiencia en videojuegos. Contexto de uso: aula o taller, una sesión de 15 minutos (jugar y conversar). Requisitos: saber leer en español y usar teclado y ratón.

## 5. Fundamentos pedagógicos

| Principio | Cómo aparece en el juego |
|---|---|
| El aprendizaje es el propósito principal de un juego serio (Michael y Chen, 2006) | Cada desafío corresponde a un objetivo |
| Las mecánicas producen dinámicas y estas una experiencia (marco MDA, Hunicke et al., 2004) | Coste de entrada (mecánica) → reservar recursos (dinámica) → tensión de supervivencia (experiencia) |
| Retroalimentación inmediata | Al formar una pareja aparece su recomendación; cada tirada muestra el resultado y el daño |
| Error seguro y repetición | Perder resta salud y permite reintentar; reiniciar es inmediato |
| Contenido real y verificable | Los datos de emergencia se basan en guías de los CDC |

Clasificación según el modelo G/P/S (Djaouti et al., 2011): juego con metas y reglas; propósito educativo y de mensaje; público escolar y general. Referencias completas en [11](11-referencias.md).

## 6. Experiencia de juego

✅ Menú → llamada por radio → exterior → entrar a una instalación → desafío → resultado y documento opcional → exterior → siguiente instalación → restablecer la estación → respuesta de Refugio 07.

Tono: misterio, melancolía, humor negro burocrático y una esperanza pequeña.

## 7. Mecánicas

### 7.1 Exploración ✅

- El ingeniero camina libremente por un mapa de cuatro piezas, con cámara que lo sigue y minimapa.
- Controles: **WASD** o flechas para caminar, **Intro** frente a una puerta. Prólogo narrado antes de la partida, omitible.
- Las instalaciones se completan en orden: Almacén → Laboratorio → Contención.
- ✅ Colisiones y accesos de Nicolain integrados en INT-04; el minimapa marca el siguiente destino.
- ✅ INT-04: supervivencia de Nicolain (salud, hambre, sed, infección) sustituye a los recursos de v0.2 descritos en 7.2; ver [manual](05-manual.md#supervivencia).

### 7.2 Gestión de recursos ✅

Cuatro barras de 0 a 100. Todas empiezan en 60.

| Evento | Agua | Comida | Salud | Energía |
|---|---|---|---|---|
| Entrar a una instalación | −10 | −8 | — | −10 |
| Ganar en Almacén | +25 | +20 | — | — |
| Ganar en Laboratorio | — | — | +25 | — |
| Ganar en Contención | — | — | — | +25 |
| Perder un desafío | — | — | −15 | — |
| Usar el impulso en un turno | — | — | — | −5 |

Abandonar no devuelve el coste de entrada. Cada premio se aplica una sola vez.

**Limitación conocida:** solo la salud en cero termina la partida; agua, comida y energía en cero no tienen consecuencia. 💡 Dar efecto a cada recurso.

### 7.3 Almacén: parejas de suministros ✅

Doce cartas, seis parejas, 18 intentos como máximo. Cada pareja entrega un suministro y una recomendación («Reserva agua embotellada y sellada…»). Entrena memoria visual y presenta el contenido educativo.

### 7.4 Laboratorio: rompecabezas deslizante ✅

Tablero de 3×2 con una casilla vacía. Hay que reconstruir la credencial del último búnker; la mezcla parte del tablero resuelto, así que siempre tiene solución. Sin límite de intentos. Ganar entrega la tarjeta sin la cual no se entra a Contención.

### 7.5 Contención: combate con dados ✅

El ingeniero y el Confinado tienen 3 puntos de vida. Cada turno los dos tiran un dado de seis caras; el mayor quita un punto al otro y el empate no hace daño. Antes de tirar se puede gastar 5 de energía para sumar 1. También se puede retirar.

| Estrategia | Gana el turno | Empata | Pierde | Gana el combate |
|---|---|---|---|---|
| Sin impulso | 15/36 | 6/36 | 15/36 | 50 % |
| Impulso en todos los turnos | 21/36 | 5/36 | 10/36 | 81 % |

(Calculado sobre las reglas del código, suponiendo energía suficiente.)

🔧 Animación de dados de Nicolain. 🔧 Segundo intento usando el botiquín: **regla no aprobada**.

### 7.6 Inventario ✅

La mochila muestra los seis suministros recuperados, con icono y nombre. Es consultable; los objetos no se consumen. 💡 Usar objetos para recuperar recursos.

### 7.7 Radio y Sintonía ✅

Al completar cada instalación llega una transmisión; el botón parpadea con un contador y se escucha cuando el jugador quiere. Cada emisor tiene nombre, frecuencia y firma sonora (SIA 88.0, módulo local 88.4, Refugio 07 07.0). Nunca interrumpe un desafío.

### 7.8 Progresión, victoria y derrota ✅

- **Victoria:** completar las tres instalaciones, pulsar «Restablecer estación» y escuchar el epílogo.
- **Derrota:** la salud llega a 0 (cuatro derrotas desde el inicio).
- **Reinicio:** limpia recursos, progreso, mochila y mensajes. No hay guardado.

## 8. Narrativa y mundo ✅

La sociedad delegó su vida cotidiana en **SIA**. Su rivalidad con **UTOPIA** terminó en una catástrofe conocida como **El Silencio**. Años después quedan instalaciones que siguen funcionando para nadie.

| Momento | Lo que descubre el jugador (opcional) |
|---|---|
| Llamada inicial | SIA pide restablecer la conexión |
| Almacén | Se siguió abasteciendo el subsuelo después de la evacuación oficial |
| Laboratorio | La comunicación entre regiones se cortó por una orden |
| Contención | Hubo organismos que se adaptaron de forma no prevista |
| Epílogo | La llamada era una grabación. El ingeniero habla y alguien contesta |

El juego deja sin respuesta, a propósito, quién ordenó el aislamiento, qué es el Confinado y quién habla desde Refugio 07.

## 9. Personajes y antagonistas

| Personaje | Papel | En la v0.2 |
|---|---|---|
| El Ingeniero (Cartógrafo) | Protagonista. Sin nombre | ✅ Jugable |
| El Confinado | Quien bloquea el paso en Contención | ✅ Combate |
| SIA | Voz amable de trámite que sigue prometiendo servicios | ✅ Radio |
| UTOPIA | Rival de SIA, planificación colectiva | ✅ Solo muestra sonora en el menú |
| Refugio 07 | La voz que responde | ✅ Epílogo, sin rostro |
| Remedios, Aurelio, Tuerca, Iván | Habitantes del mundo | ✅ Solo en «Archivo de personajes» · 💡 Historia siguiente |

## 10. Dirección artística

Retrofuturismo industrial con arquitectura de hormigón, en una región montañosa latinoamericana ficticia. Pixel art en vista 3/4 para personajes e interiores; el exterior son cuatro fondos de Chanty generados con IA.

| Recurso | En la v0.2 ✅ |
|---|---|
| Cartógrafo | 24×40 píxeles por cuadro |
| El Confinado | 56×66 |
| Mochila, radio y objetos | Iconos de Game-icons.net |

Paleta base: carbón `#252A25`, oliva `#646E48`, arena `#BBA982`, óxido `#956449`, verde SIA `#A1BF82`. Tipografías: Barlow Condensed e IBM Plex Mono. Los fondos interiores son provisionales. [Especificación completa](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/docs/matnichan/04-arte.md).

## 11. Dirección sonora ✅

Producción original de Antigravity: 51 pistas (música por lugar, ambientes, efectos de interfaz, pasos, combate y firmas de radio) con buses separados y transiciones. SIA y UTOPIA suenan deliberadamente distintas. Todo lo importante está también escrito: nada depende solo del sonido. 💡 Elegir un único tema principal; hoy el menú ofrece tres variantes.

## 12. Arquitectura técnica ✅

INT-04: el menú (`juego.tscn`) abre la partida (`jugabilidad.gd`), que coordina exterior, supervivencia, mochila, minimapa, desafíos (`minijuegos.gd`), radio y final. El progreso y las transmisiones viven en el autoload `Expedicion`; el audio, en `MusicaFondo`. Detalle en [04](04-tecnica.md).

## 13. Alcance futuro 💡

Resumen de aprendizaje al final; efectos para cada recurso; objetos utilizables; guardado; historia siguiente («El agua primero», hoy solo un prototipo de texto fuera de esta entrega); pruebas con usuarios para medir aprendizaje.
