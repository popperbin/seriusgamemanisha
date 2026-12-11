# 8 · Criterios de aceptación y pruebas narrativas

Cada criterio es comprobable: tiene un método y un resultado esperado. La columna **Hoy** dice qué ocurre *sobre los datos de NAR-03*, medido con un recorrido exhaustivo del JSON (1.604.530 estados), y sirve de línea base: si la producción cambia algo, se compara contra ella.

## Criterios de aceptación

### A-NAR · narrativa

| ID | Criterio | Método |
|---|---|---|
| A-NAR-01 | Ningún texto responde a un misterio reservado: quién inició la guerra, la Última Negociación, la orden de aislamiento, la conciencia de las IA, quién responde desde Refugio 07, el origen de la criatura, qué hay en el subsuelo, el nombre del Ingeniero | Búsqueda de vocabulario + lectura de dirección (P-07) |
| A-NAR-02 | Ninguna decisión se presenta como la correcta ni hay pantalla de derrota | Lectura de dirección en P-14 |
| A-NAR-03 | Ningún personaje sabe lo que no puede saber (Refugio 07, el quinto cable, quién enseñó a soldar al Ingeniero) | Lectura de las líneas de cada uno |
| A-NAR-04 | Toda consecuencia visible en «Un mes después» se puede rastrear hasta una decisión concreta | Tabla del [doc 2](02-misiones-decisiones-consecuencias.md#un-mes-después-de-dónde-sale-cada-línea) |
| A-NAR-05 | Tono: humor burocrático, melancolía y esperanza pequeña; sin burla de quien sufre | Revisión de dirección |
| A-NAR-06 | Ninguna línea de diálogo supera 30 palabras ni ninguna opción 20 | Medición automática |

### A-JUE · jugabilidad e implementación

| ID | Criterio | Método |
|---|---|---|
| A-JUE-01 | Ninguna escena es un callejón sin salida | P-02 |
| A-JUE-02 | En cada encuentro hay una salida sin pelear y sin gastar recursos | P-03 |
| A-JUE-03 | Un minijuego perdido o abandonado nunca bloquea el avance (contratos N-06, N-07) | Partida con fallos forzados |
| A-JUE-04 | Los resultados de dados y minijuegos mapean a los nodos correctos (N-08) | Prueba con resultados forzados |
| A-JUE-05 | Las banderas persisten hasta el final y se pueden leer (N-02) | P-13 |
| A-JUE-06 | Sin errores de GDScript en consola durante una partida completa | Ejecución headless, como las pruebas de CLOUD-01 |
| A-JUE-07 | Duración humana de 20 a 30 minutos | Tres partidas cronometradas por personas que no han leído el guion (como JUE-10) |
| A-JUE-08 | Todo botón es accesible con teclado y `ui_cancel` no salta decisiones (N-17) | Prueba manual |

### A-ART · arte

| ID | Criterio | Método |
|---|---|---|
| A-ART-01 | Cada pieza cumple tamaño, pivote, paleta y filtro Nearest declarados en la muestra aprobada | Revisión de Astra contra la ficha |
| A-ART-02 | Ninguna pieza se reconstruye de forma procedimental; si se genera con herramientas, supera los nueve criterios de DIR-02 | Registro de procedencia de la pieza |
| A-ART-03 | Los cuatro personajes de la reunión son reconocibles junto a sus retratos aprobados | Comparación lado a lado |
| A-ART-04 | Nada dibujado confirma lo reservado (A-NAR-01) | Revisión de dirección |
| A-ART-05 | Legible a 1280×720: opciones, costes y rótulos | Captura a esa resolución |
| A-ART-06 | El mapa de Chanty no cambia | `git diff --exit-code e8441c8 HEAD -- assets/mapa_exterior` sin diferencias (comando de `docs/mapa-chanty.md`) |

### A-AUD · sonido

| ID | Criterio | Método |
|---|---|---|
| A-AUD-01 | Cada recurso nuevo tiene ficha de procedencia, herramienta y derechos | Revisión contra `AUD-02-procedencia` |
| A-AUD-02 | Sin recorte con varios SFX simultáneos | Escena de audición de AUD-02 (el `Master` ya lleva limitador) |
| A-AUD-03 | La firma de SIA se reconoce en C2-07 | Escucha de dos revisores |
| A-AUD-04 | SON-06 no suena a respiración | Escucha de dos revisores, sin contexto previo |
| A-AUD-05 | El capítulo es jugable y comprensible en silencio | Partida con el audio apagado |
| A-AUD-06 | Todas las variantes entregadas se conservan | Lista de archivos antes y después |

### A-MAP · mapa

| ID | Criterio | Método |
|---|---|---|
| A-MAP-01 | Existen los accesos `central`, `puente`, `agua01` y `subestacion` y se activan en el orden del capítulo | Recorrido completo |
| A-MAP-02 | Un acceso fuera de turno muestra el rótulo con «Ahora no» y no entra | Prueba manual |
| A-MAP-03 | Ninguna área de acceso se solapa con otra; entre `subestacion` y `contencion` hay al menos cuatro radios de separación (208 unidades) | Medición sobre la escena |
| A-MAP-04 | El perímetro y el cuerpo del Cartógrafo no cambian | Comparación contra `docs/mapa-integracion.md` |

## Pruebas narrativas

La columna **Hoy** es el resultado medido sobre NAR-03. «Pasa» significa que se cumple con los datos actuales.

| ID | Qué comprueba | Cómo | Resultado esperado | Hoy |
|---|---|---|---|---|
| P-01 | Alcanzabilidad | Recorrido exhaustivo (equivale a `probar.gd`) | 43 de 43 nodos alcanzables; ninguna línea ni opción muerta | **Pasa** |
| P-02 | Sin bloqueos | Desde cada estado alcanzable existe una opción válida | 0 bloqueos | **Pasa** (1.604.530 estados) |
| P-03 | Salida libre | En cada encuentro, con 0 raciones y 0 energía | Al menos una opción de coste cero y sin combate | **Pasa solo porque la energía no bloquea.** Con 0 de energía y 0 raciones, la jauría deja **solo el combate** si la energía bloquea (H-02, [NAR-D24](09-decisiones.md)) |
| P-04 | Una sola vez | `escucho` y `pregunto_sia` no repiten su opción | La opción desaparece tras usarla | **Pasa** |
| P-05 | Todo pueblo tiene su línea | En todos los estados que llegan a «Un mes después» | Exactamente una línea por pueblo; como máximo una del puente | **Pasa** (339.680 estados, 0 incumplimientos) |
| P-06 | Los once desenlaces | Recorrer cada reparto posible | 6 de «dos pueblos», 4 de «cortar», 1 de «turnos»; ninguno con pantalla de derrota | **Pasa** |
| P-07 | Misterios reservados | Buscar en el texto: guerra, conscien-, nuclear, Negociación, aislamiento, Refugio, confinado, criatura, Contención | 0 coincidencias. «Subsuelo» solo en el rótulo aprobado del quinto cable | **Pasa** |
| P-08 | «Año 12» | Buscar «doce» y «año» con sentido de calendario | 0 si Mateo aprueba [NAR-D25](09-decisiones.md) | **Falla (conocido):** «Es la primera vez en doce años que golpean» |
| P-09 | Ortografía | Revisión del texto exportado; mayúsculas con tilde («AUTOMÁTICO», «CONVERSACIÓN», hallazgo UI-04 de UI-REV-02) | 0 faltas | Pendiente de la versión de producción |
| P-10 | Longitud | Palabras por línea y por opción | ≤ 30 / ≤ 20 | **Pasa** (máximos: 25 y 17) |
| P-11 | Presupuesto de energía | Ruta más cara sin combate | Coherente con [NAR-D24](09-decisiones.md) | **No:** la ruta más cara cuesta 80 con 60 disponibles, y se resta sin aviso |
| P-12 | Cobertura del mes | Cada fila de la [tabla del doc 2](02-misiones-decisiones-consecuencias.md#un-mes-después-de-dónde-sale-cada-línea) aparece en algún recorrido | 21 de 21 | **Pasa** |
| P-13 | Herencia | Al llegar a C2-12 existen las 28 variables del estado | Todas, con su valor | A comprobar en implementación |
| P-14 | Lectura de dirección | Un lector jugando cada ruta R1 a R5 | Nadie recibe una «respuesta correcta»; cada consecuencia se entiende | Pendiente |
| P-15 | Regresión | `probar.gd` con 20.000 partidas tras cada cambio de datos | Sin avisos | **Pasa** (según NAR-03) |

### Pruebas de la transición

| ID | Qué comprueba | Resultado esperado |
|---|---|---|
| T-01 | E01 intacto | El texto y el audio del epílogo del capítulo 1 son idénticos antes y después (diferencia vacía) |
| T-02 | Victoria → Continuar (tras NAR-D22) | «Continuar» lleva a la tarjeta del capítulo 2; «Reiniciar» sigue reiniciando el capítulo 1 |
| T-03 | Valores iniciales | Con la opción B de [NAR-D23](09-decisiones.md), el capítulo empieza con 2 raciones, 60 de energía y 60 de salud sin importar cómo terminó el capítulo 1 |
| T-04 | Sin Refugio 07 | C2-01 no menciona la llamada, la respuesta ni a Refugio 07 |

## Recorridos de referencia

Cinco recorridos con sus resultados, **verificados contra el JSON**. Un recorrido es la lista de elecciones; el resultado esperado es lo que ve el jugador en «Un mes después». Se usan para P-14 y como regresión (si un texto cambia, se actualiza aquí).

| | R1 · Todo bien | R2 · A la fuerza | R3 · Turnos | R4 · SIA primero | R5 · Sin recursos |
|---|---|---|---|---|---|
| Ordenanza | Certificado | Borrar su recorrido | Esperar | Certificado | Certificado |
| Polillas | Secador | Ir al grano | Ir al grano | Secador | Ir al grano |
| Errata | Margen | No tocar | Tachar y firmar | Margen | Tachar y firmar |
| Rueda | Fabricarla | Pedirla prestada | Fabricarla | Fabricarla | Pedirla prestada |
| Peaje | Arreglar la bomba | Pelear (pierde) | Mostrar la pantalla | Mostrar la pantalla | Mostrar la pantalla |
| Filtro | Enfriar | Quemar | Lámpara | Enfriar | Quemar |
| Perros | Otro timbre | Pelear (pierde) | Silencio | Darles de comer | Silencio |
| Quinto cable | Escucharlo | — | — | Escucharlo | — |
| Decisión | Terraza y Depósito | Cortar el cable: Terraza, Depósito, Antena | Turnos | SIA, luego Terraza y Taller | Depósito y Antena |
| **Raciones / energía / salud** | 1 / 15 / 60 | 2 / 60 / 15 | 2 / 5 / 60 | 0 / 30 / 60 | 2 / 45 / 60 |

| Resultado | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| La Terraza | Agua clara | Sabe a quemado | Una semana de agua | Agua clara | Agua marrón |
| El Depósito Seco | Aurelio corrige | Aurelio corrige | Un estante por semana | **Polillas en Medicina** | Aurelio corrige |
| El Taller del Puente | Casas cerradas, con nota | Cerradas, sin nota | La mitad se fue | La bomba no para | Cerradas, sin nota |
| La Antena Madre | Dinamo | Iván preguntó | Martes de la tercera semana | Dinamo | Iván preguntó |
| El puente | Venden agua | Barricada | Dos con chaleco | Dos con chaleco | Dos con chaleco |
| Extras | Contador girando | Inundación; «Restablecimiento: en espera» | Contador girando | «Cliente preferente» en la turbina; contador girando | Contador girando |

**Notas de los recorridos:** R2 y R4 enseñan los dos casos que el equipo debe mirar con calma. En R2 el jugador **no tocó el manual** y aun así Aurelio «corrige erratas con lámpara» (H-13). En R4 el jugador secó el archivo y aun así acaba con polillas: el secador no es permanente, tiene lógica, pero conviene confirmarla. R3 gasta 55 de 60 de energía; con el secador en lugar de «ir al grano» serían 65 de 60 y la energía quedaría en 0 sin aviso (H-02).

## Cómo se ejecuta cada prueba

| Tipo | Dónde | Quién |
|---|---|---|
| Datos (P-01 a P-07, P-10, P-12, P-15) | Un script en `tools/` o la ampliación de `probar.gd`; sin cambiar código del juego | Claude o Nicolain |
| Partida (A-JUE, P-13, P-14, T-01 a T-04) | Compilación local o la de CLOUD-01, sin modificarla | Nicolain, equipo, Mateo |
| Arte y audio (A-ART, A-AUD) | Capturas y escenas de audición | Astra, Antigravity |
| Dirección | Lectura y partida de Mateo | Mateo |
