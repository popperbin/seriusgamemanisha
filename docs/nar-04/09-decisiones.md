# 9 · Lo aprobado y lo pendiente de Mateo

Mateo puede responder «sí a todas las recomendaciones, menos…». Nada de lo pendiente avanza por defecto: **sin respuesta no se produce ni se implementa**. Cada respuesta se anota en el [registro maestro](https://github.com/popperbin/seriusgamemanisha/blob/docs/dir-01-consolidacion/docs/matnichan/08-decisiones.md); los ID nuevos continúan la serie (`NAR-D22` en adelante) y no reutilizan ninguno.

## 1 · Aprobado: no se reabre

| ID | Qué está aprobado | Fuente |
|---|---|---|
| DEC-24 | El segundo capítulo es «El agua primero», con los personajes de visita | Acta 10-dic |
| DEC-25 | Hay un quinto cable al subsuelo; no se revela qué hay | Acta 10-dic |
| NAR-D18 | El certificado se puede conservar; la puerta de la central tiene tres salidas | Revisión de NAR-03, 10-dic |
| NAR-D19 | El peaje está en la ruta principal | Revisión de NAR-03, 10-dic |
| NAR-D20 | UTOPIA habla dos veces: al elegir turnos y en la escena final | Revisión de NAR-03, 10-dic |
| NAR-D21 | El quinto cable se puede escuchar, sin revelar qué hay | Revisión de NAR-03, 10-dic |
| DEC-20 | Las cuatro familias y las ocho criaturas del bestiario son canon | Acta 10-dic |
| DEC-21 | Hay encuentros sin combate desde el capítulo 2; el combate actual no cambia | Acta 10-dic |
| DEC-22 · DEC-17 | Los cuatro personajes, sus nombres y sus rostros | Acta 10-dic |
| DEC-19 | La criatura de Contención es el confinado; nunca se confirma qué era | Acta 10-dic |
| DEC-02 · 04 · 15 | Sintonía y sus frecuencias; Refugio 07 es una voz sin rostro ni nombre | Acta 10-dic |
| DEC-07 · 08 · 10 | Emblemas de SIA y UTOPIA y bases visuales de las cuatro facciones | Acta 10-dic |
| DEC-13 | El Codec es el Medidor de campo | Acta 10-dic |
| ART-D01 · D08 | Pixel art 3/4; el mapa de Chanty es el exterior | Actas |
| ART-D11 · D13 · D17 · D18 | Retratos, el Confinado, interfaces y los cuatro retratos, especificación v1.0 | Actas, #29 y #30 |
| Acta audiovisual | Se conservan todas las variantes de audio; no hay tema principal único todavía | Acta 10-dic |

**Aprobado no significa visualmente definitivo.** Lo anterior fija *qué* es el capítulo. La aprobación artística definitiva de cada pieza (nivel D de DIR-02) sigue pendiente; ninguna escena nueva la hereda.

## 2 · Propuesto por NAR-03 y aún por revisar

NAR-04 **asume estas propuestas tal como están**. Si Mateo cambia alguna, se actualizan `capitulo2.json` y los documentos afectados.

| ID | Qué se propone | Qué cambia en NAR-04 si no se aprueba |
|---|---|---|
| NAR-D13 | Resto de escenas y diálogos | Escenas C2-01 a C2-12 y los recorridos de referencia |
| NAR-D15 | Arcos y relaciones de los cuatro personajes | Contratos de Astra (poses) y las líneas de la reunión |
| NAR-D16 | Relación con las facciones en cuatro niveles y su efecto en el mapa | N-15 y los objetos del mapa del capítulo 3 |
| NAR-D17 | Evolución de instalaciones, pueblos y regiones hasta el capítulo 4 | Qué datos hereda el capítulo 3 |
| DEC-23 | Nombres de los asentamientos (La Terraza, el Depósito Seco, el Taller del Puente, la Antena Madre) | Todos los rótulos de «Un mes después» |
| DEC-09 · NAR-D10 · NAR-D11 | Nombres y frases de las facciones; uso del Folio y del Receptor | Rótulos y objetos opcionales |
| DEC-14 | No mostrar «año 12» | Primera línea de C2-01 (ver [NAR-D25](#3--decisiones-nuevas-que-surgen-de-nar-04)) |

## 3 · Decisiones nuevas que surgen de NAR-04

| ID | Pregunta | Opciones | Recomendación | Bloquea |
|---|---|---|---|---|
| **NAR-D22** | ¿Se añade el botón «Continuar» tras la victoria y una tarjeta de capítulo? | **Sí**, con tarjeta A (solo el título), B («Unos días después») o C («Doce años y unas semanas»). **No**: el capítulo 2 sigue fuera del juego entregado | **Sí, tarjeta A** | N-18, T-02 |
| **NAR-D23** | ¿Con qué recursos empieza el capítulo 2? | **A** heredar las barras del capítulo 1 con un mínimo · **B** valores fijos: 2 raciones, 60 de energía, 60 de salud | **B** | N-03, T-03 |
| **NAR-D24** | ¿Qué hacen la energía y la salud en el capítulo 2? | **A** bloquean opciones y cada encuentro conserva una salida de coste cero (para eso, el silencio ante la jauría pasa a coste 0); la salud tiene un mínimo de 1 y no hay derrota · **B** no bloquean y a 0 hay un efecto narrativo (contenido nuevo) · **C** se quitan las cifras de coste | **A** | N-13, N-14, P-03, P-11 |
| **NAR-D25** | ¿Se quita «doce años» de la primera línea? | **A** mantener · **B** *«Es la primera vez que golpean la puerta de la estación.»* | **B** | P-08 |
| **NAR-D26** | ¿Se abre el orden de plano, rueda y filtro? | **Lineal** (NAR-03) · **libre** | **Lineal** | Pantallas y pruebas |
| **NAR-D27** | ¿Dónde está la subestación? | **A** sur-sureste, lejos de Contención · **B** suroeste, con desplazamiento claro respecto de Contención · **C** donde Chanty encuentre algo ya dibujado en el fondo | **C**, aprobada sobre la captura anotada | Contrato de Chanty |
| **NAR-D28** | ¿Valen estas tres reglas del capítulo 2? (1) Almacén y Laboratorio se abren sin orden obligatorio ni coste de barras · (2) perder el rompecabezas continúa por la «copia de Aurelio» · (3) perder las parejas vuelve a la elección de la rueda | Sí a las tres · cambiar alguna | **Sí a las tres** | N-06, N-07, N-09 |
| **NAR-D29** | ¿El certificado es una bandera del estado (`certificado = true`)? | Sí · no (el texto no lo comprueba) | **Sí** | N-04 |
| **NAR-D30** | Alcance de arte de personajes y piezas: (a) figura de cuerpo estática de los cuatro · (b) seis caras nuevas para las parejas · (c) segunda expresión de los retratos | Cada una, sí o no | **(a) y (b) sí; (c) no hasta ver la muestra** | Fase 2 de Astra |
| **NAR-D31** | ¿Cómo se resuelve «nueve pedazos» frente al rompecabezas de seis casillas? | Cambiar el texto a «seis» · ampliar el rompecabezas a 3×3 (cambia código y JUE-05) | **Cambiar el texto** | Un texto del JSON |
| **NAR-D32** | ¿Cuántas viñetas tiene «Un mes después»? | 8 (NAR-03) · **9** · 14 | **9** | Fase 3 de Astra |
| **NAR-D33** | ¿Se crea una escena de estación (LUG-06)? | Sí, un fondo con dos tintes · no: C2-01 y C2-12 se hacen sobre la pantalla del Medidor | **Sí** | Fase 1 de Astra |

## Hallazgos de coherencia que requieren decisión

Cosas que NAR-03 daba por resueltas o que no encajan con el juego actual. Ninguna rompe el capítulo; todas conviene decidirlas antes de producir.

| ID | Hallazgo | Evidencia | Qué se propone | Decisión |
|---|---|---|---|---|
| H-01 | La primera línea muestra «doce años», y DEC-14 recomienda no mostrar «año 12» | `capitulo2.json`, nodo `visita` | Quitar la cifra | NAR-D25 |
| H-02 | La energía y la salud **no condicionan nada**. La ruta más cara cuesta 80 de energía con 60 disponibles y se resta sin aviso. Además, la regla «siempre hay una salida sin recursos» solo se cumple porque la energía no bloquea: con 0 de energía y 0 raciones, la jauría deja únicamente el combate | Recorrido exhaustivo del JSON (P-03, P-11) | Bloquear con aviso y hacer gratis el silencio | NAR-D24 |
| H-03 | El prototipo usa «raciones»; el juego tiene `agua`, `comida`, `salud`, `energia` y salud 0 termina la partida (JUE-07) | `scripts/estado.gd` | Valores fijos y sin derrota en el capítulo 2 | NAR-D23, NAR-D24 |
| H-04 | La subestación está «al suroeste», donde ya está el acceso de Contención `(-976, 484)` | `docs/mapa-integracion.md` | Que Chanty proponga el punto | NAR-D27 |
| H-05 | En el capítulo 1 las instalaciones se abren en orden y cuestan barras (JUE-03, JUE-07); el capítulo 2 usa Laboratorio antes que Almacén con otros costes | `scripts/estado.gd` | Reglas propias del capítulo 2 | NAR-D28 |
| H-06 | El certificado no existe en el estado del juego (DOC-04 está pendiente) | `catalogo.json`, `estado.gd` | Una bandera | NAR-D29 |
| H-07 | «Capítulo» significa a la vez cada instalación y la historia siguiente (INC-12, abierta). Este documento usa «capítulo» como en el encargo | Informe de inconsistencias | No se resuelve aquí | INC-12 |
| H-08 | La pantalla de victoria solo tiene «Reiniciar» | `flujo.gd`, `victoria()` | Añadir «Continuar» tras aprobar | NAR-D22 |
| H-09 | NAR-03 daba por reutilizable «la estación del final»; el juego no tiene escena de estación (es menú y Medidor) | `flujo.gd`, árbol de `assets/` | Crear LUG-06 mínima | NAR-D33 |
| H-10 | El plano está en «nueve pedazos»; el rompecabezas es 3×2 (seis) | `scripts/rompecabezas/rompecabezas.gd`, JUE-05 | Cambiar el texto | NAR-D31 |
| H-11 | En el reparto no se puede deshacer una asignación: un clic equivocado obliga a reiniciar el capítulo | Opciones `reparto` con `sin luz_*` | Permitir deshacer antes de «Encender» (contrato N-11). Mejora de uso, sin decisión de historia | — |
| H-12 | Las caras de las parejas son suministros; «piezas que combinen» pide caras de piezas | `assets/parejas/` | Seis caras nuevas | NAR-D30 |
| H-13 | Si el jugador elige «No tocar el manual», Aurelio igualmente «corrige erratas con lámpara» en el mes (basta recibir energía). Y el secador no tiene efecto duradero (R4) | Recorridos R2 y R4 | Variante propia: *«El Depósito Seco: Aurelio copia con lámpara, y sigue cumpliendo el manual.»* cuando recibe energía con `inundacion` | NAR-D13 |

## Orden de aprobación

| Fase | Qué empieza | Qué debe estar aprobado antes |
|---|---|---|
| **0 · Muestra** | Escena C2-07 (arte) y prioridad 0 de sonido | Que Mateo autorice la muestra y [NAR-D27](#3--decisiones-nuevas-que-surgen-de-nar-04) |
| **1 · Escenarios y presencias** | Arte de LUG-01 a 04, LUG-06, ENM-01, 05, 07; sonido de prioridad 1 | Muestra aprobada; NAR-D13, 15, 26, 33 |
| **2 · Detalle** | Figuras de cuerpo, objetos, caras de parejas | Fase 1 aprobada; NAR-D30 |
| **Mapa** | Captura anotada de accesos, luego el código | NAR-D27; NAR-D19 ya aprobado |
| **Implementación** | Contratos N-01 a N-18 | NAR-D13, 22 a 25, 28, 29, 31 |
| **3 · Un mes después** | Viñetas | NAR-D16, 17, 32 |
| **Sonido, prioridad 2** | Música contextual | Capítulo jugable |

## Lo que NAR-04 no añade

No hay personajes, enemigos, escenas, misiones ni minijuegos nuevos respecto de NAR-03. Lo único nuevo son **elementos de producción** que ya estaban implícitos y que aquí se nombran (la escena de estación, los objetos interactivos, un modo de lectura del Medidor, las caras de las parejas). Cada uno entra en el catálogo solo si Mateo lo aprueba.

## Misterios reservados: siguen cerrados

Quién inició la guerra · la Última Negociación · quién dio la orden de aislamiento · si alguna IA está consciente · quién responde desde Refugio 07 · el origen de la criatura y qué era · qué hay en el subsuelo · el nombre del Ingeniero, quién le enseñó a soldar y sus primeros inviernos.
