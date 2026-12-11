# NAR-04 · Preparación de producción del capítulo 2

Convierte el prototipo narrativo de [NAR-03](../nar-03/README.md) (PR #33) en una **especificación de producción** para Astra, Nicolain, Chanty y Antigravity. Es para revisión de dirección. **No cambia el juego, ni el código, ni los recursos, ni CLOUD-01, ni Vercel, ni ninguna rama.**

## Qué leer

| # | Documento | Responde a |
|---|---|---|
| 1 | [Secuencia y dependencias](01-secuencia-y-dependencias.md) | Secuencia completa del capítulo y qué necesita a qué |
| 2 | [Misiones, decisiones y consecuencias](02-misiones-decisiones-consecuencias.md) | Distribución de misiones, decisiones y su consecuencia |
| 3 | [Transición desde el capítulo 1](03-transicion-desde-el-capitulo-1.md) | Cómo se engancha con el epílogo de Última Señal |
| 4 | [Catálogo de producción](04-catalogo.md) | Escenarios, personajes, enemigos y objetos |
| 5 | [Reutilización](05-reutilizacion.md) | Qué ya existe y qué no se toca |
| 6 | [Contratos de implementación](06-contratos-de-implementacion.md) | Qué entregan Astra, Nicolain y Chanty |
| 7 | [Solicitudes para Antigravity](07-solicitudes-antigravity.md) | Arte sonoro, por prioridad y escena |
| 8 | [Criterios de aceptación y pruebas](08-aceptacion-y-pruebas.md) | Cómo se comprueba cada cosa, con línea base |
| 9 | [Aprobado y pendiente de Mateo](09-decisiones.md) | Lo firme, lo propuesto y las 12 decisiones nuevas |

## Cómo está medido

Los números de esta especificación salen de recorrer [`capitulo2.json`](../../data/narrativa/capitulo2.json) entero con un script (1.604.530 estados), no de la prosa de NAR-03. Resultado: **43 nodos, todos alcanzables; 0 bloqueos; 11 desenlaces de reparto; 0 líneas muertas; cada pueblo siempre tiene su línea en «Un mes después»**. El capítulo funciona. Lo que sigue son las costuras con el juego real.

## Lo que Mateo debería mirar primero

| Hallazgo | Por qué importa | Decisión |
|---|---|---|
| **H-02** · La energía y la salud no condicionan nada; la ruta más cara cuesta 80 con 60 disponibles | La regla «siempre hay una salida sin recursos» solo se cumple porque nada se bloquea | NAR-D24 |
| **H-04** · La subestación cae encima del acceso de Contención | Hay que mover un punto del mapa antes de la muestra | NAR-D27 |
| **H-09** · La «estación» no existe como escena | Dos escenas del capítulo (la primera y la última) no tienen dónde ocurrir | NAR-D33 |
| **H-01** · «Doce años» muestra el número que DEC-14 recomienda no mostrar | Una frase, pero es la primera del capítulo | NAR-D25 |
| **H-13** · Aurelio «corrige erratas» aunque el jugador le dijo que no tocara el manual | Una consecuencia que no se corresponde con la decisión | NAR-D13 |

## Aprobado y pendiente, en una mirada

| Aprobado (no se reabre) | Pendiente de Mateo |
|---|---|
| El agua primero (DEC-24) y el quinto cable (DEC-25) | El resto del guion y los diálogos (NAR-D13) |
| Certificado conservable, peaje en la ruta, UTOPIA dos veces, quinto cable audible (NAR-D18 a 21) | Arcos, facciones y continuidad (NAR-D15, 16, 17) |
| Ocho criaturas, cuatro personajes y sus rostros, encuentros sin combate (DEC-20, 21, 22, 17) | Nombres de los asentamientos (DEC-23) y «año 12» (DEC-14) |
| Medidor de campo, Sintonía, Refugio 07 sin rostro | **Doce decisiones nuevas de producción** (NAR-D22 a NAR-D33) |

Cada una de las doce tiene una recomendación. Se puede responder «sí a todas las recomendaciones, menos…».

## Límites

- Ninguna historia nueva: no hay personajes, enemigos, escenas, misiones ni minijuegos nuevos respecto de NAR-03.
- Los misterios reservados siguen cerrados ([lista](09-decisiones.md#misterios-reservados-siguen-cerrados)).
- Los ID nuevos del catálogo (`LUG-06`, `OBJ-09` a `OBJ-17`, `SON-08`, `SON-11`) son **propuestas**: no se registran en `catalogo.json` hasta que Mateo apruebe.
- DIR-02 sigue siendo complemento de DIR-01 hasta la aprobación visual definitiva.

## Versión

| Versión | Estado |
|---|---|
| 0.1 | Para revisión de dirección |
