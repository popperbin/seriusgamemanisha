# 7 · Solicitudes para Antigravity (arte sonoro)

Antigravity responde de AUD-01 y AUD-02. Estas solicitudes se apoyan en esa arquitectura y **no cambian** buses, API del orquestador ni recursos existentes.

## Reglas

| Regla | Origen |
|---|---|
| Se conservan todas las variantes y todos los recursos entregados; no se elige un tema principal único mientras Mateo no lo decida | Acta audiovisual del 10-dic, AUD-02 §1 |
| El motivo «Última Señal» (D4–A4–B♭4–A4–F4–E4–D4) y su tratamiento son el hilo; no se crea un tema nuevo para el capítulo | AUD-02 |
| Buses existentes (`Master`, `Musica`, `Ambiente`, `SFX`, `UI`, `Sintonia`) y compatibilidad con `Radio` y `Efectos` | AUD-02 §2 |
| **El capítulo se prueba en silencio:** el audio no bloquea ninguna entrega de arte ni de código | NAR-03 |
| Sin voz ni rasgos humanos en criaturas; nada que confirme qué hay en el subsuelo | DEC-19, DEC-25 |
| Cada recurso nuevo lleva su ficha de procedencia, con herramienta, versión y derechos, como en `AUD-02-procedencia` | AUD-02 |
| Nombres: los fija Antigravity con el patrón existente (`aud02_<tipo>_<contexto>`); los ID `SON-nn` de esta tabla son los del catálogo | AUD-02 |

## Prioridad 0 · acompaña la muestra (C2-07)

| ID | Qué | Cuándo suena | Forma | Bus | Restricción |
|---|---|---|---|---|---|
| SON-02 | Firma de SIA | Al reconectar el cable: «la subestación saluda» | **Ya entregada** (#27). Sin cambios | `Sintonia` | Debe **reconocerse**: es la que atrae a los perros |
| SON-04 | Otro timbre, lejano | Salida «otro timbre, lejos» | Una ráfaga corta con eco de quebrada | `SFX` | Que se entienda que viene de lejos y que es otro, no el de SIA |
| nuevo | Ambiente de subestación nocturna | Toda la escena | Cama continua baja: zumbido de transformador, viento, grillos escasos | `Ambiente` | Deja hueco para el silencio de «esperar a que se aburran» |
| nuevo | Perros: jadeo, gemido, patas en grava | Aparición y estados de la jauría | Capas cortas, sin ladrido de ataque | `SFX` | **Dar lástima antes que miedo** (ficha de ENM-03) |
| nuevo | Collar con placa | Salida «darles de comer» | Un tintineo breve | `SFX` | — |

## Prioridad 1 · escenas del capítulo

| ID | Escena | Qué | Forma | Bus | Restricción |
|---|---|---|---|---|---|
| **SON-08** (nuevo) | C2-01 | Golpes en la puerta de la estación | Tres golpes espaciados, mano de adulto | `SFX` | Deben sentirse como **algo nunca oído** en el juego |
| nuevo | C2-01, C2-12 | Ambiente de estación de mañana y de noche | Dos camas de la misma sala | `Ambiente` | La noche termina con el Medidor, ver SON-11 |
| nuevo | C2-02 | Ordenanza: ruedas, choque contra la pared caída, sello, apagado a media disculpa | Cuatro sonidos cortos | `SFX` | Sin voz sintetizada |
| nuevo | C2-02 | Sala de espera | Cama de pasillo barrido, reloj de turno | `Ambiente` | «Su turno es el 4.113» no se locuta |
| nuevo | C2-05 | Bomba del peaje que tose y saca agua | Arranque inestable que se estabiliza | `SFX` | Es el momento más cálido del peaje |
| nuevo | C2-05 | Pantalla de SIA apagada | **Silencio o un clic seco** al tocarla | `UI` | Que no encienda nada: el vacío es el chiste |
| nuevo | C2-06 | Agua demasiado clara; musgo | Goteo limpio; una textura húmeda y quieta | `Ambiente` | No debe sonar a monstruo (ENM-05 es amable) |
| **SON-05** | C2-08 | **El silencio antes** y la turbina que arranca | Dos o tres segundos de silencio real, y un arranque que sube | `SFX` | Es el momento feliz del capítulo, antes del tablero |
| nuevo | C2-08 | Agua que corre; sala que se llena hasta los tobillos | Dos capas | `Ambiente` | Solo si `inundacion` |
| **SON-06** | C2-08 | Zumbido del quinto cable | Bucle regular con dos intensidades (día/noche) para la lectura del Medidor | `Ambiente` + `Sintonia` | **No debe sonar a respiración.** Que no insinúe una máquina ni un ser |
| nuevo | C2-09 | Sala llena: cuatro personas, un módulo | Murmullo y silla | `Ambiente` | No se locuta nada |
| nuevo | C2-10 | Interruptores del tablero | Un clic por pueblo; un clic final | `UI` | Sin celebración |
| nuevo | C2-10 | UTOPIA al elegir turnos | Su firma **sale de un altavoz que nadie encendió** | `Sintonia` | Que inquiete sin explicar. Firma aprobada (DEC-08) |
| **SON-11** (nuevo) | C2-12 | La aguja del Medidor llega a 24.0 y habla UTOPIA | Barrido de dial que se detiene | `Sintonia` | **Frecuencia 24.0, sin explicarla**. Línea de UTOPIA: «Hemos calculado que usted habría elegido otra cosa» |

## Prioridad 2 · música contextual

El capítulo no pide un tema nuevo: pide **cinco tratamientos del motivo ya aprobado**, que Antigravity puede construir con los recursos existentes y variaciones nuevas. Se aprueban uno a uno.

| Contexto | Función emocional | Referencia existente |
|---|---|---|
| `central` (C2-02 a C2-04, C2-08) | Burocracia fría con una esperanza pequeña | `sia_espera_bucle` |
| `encendido` (C2-08) | Alivio breve, antes del tablero | `aud02_mus_victoria_estacion` (**no** repetirla: resolución más corta y sin cierre) |
| `reunion` (C2-09) | Cuatro personas que quieren lo mismo y no caben | `aud02_mus_ingeniero_motivo` |
| `decision` (C2-10) | Suspensión: el motivo sin resolver | `aud02_mus_epilogo_silencio` |
| `mes` (C2-11) | Mirada atrás, sin juicio | `aud02_mus_exterior_exploracion` |

## Cuatro motivos de personaje (aplazado)

`SON-07` (un motivo corto por personaje) está previsto para el capítulo 3. **No se pide ahora.**

## Hooks que pedirá el juego

Son **propuestas** de nombre para que Nicolain y Antigravity las cierren juntos ([contrato N-16](06-contratos-de-implementacion.md#audio-y-presentación)). Ninguna altera el orquestador actual.

| Evento | Cuándo |
|---|---|
| `contexto("central")`, `contexto("peaje")`, `contexto("subestacion")`, `contexto("reunion")`, `contexto("mes")` | Al entrar en cada escena |
| `reproducir_sintonia(&"sia_880")` | Reconexión de la subestación (C2-07) |
| `reproducir_sintonia(&"utopia_240")` | Turnos (C2-10) y cierre (C2-12) |
| `silencio(segundos)` | Antes de SON-05 y en «esperar a que se aburran» |
| `medidor(lectura: float)` | Modo lectura de C2-08 y barrido de C2-12 |

## Entrega

| Entrega | Contenido | Condición |
|---|---|---|
| A | Prioridad 0 | Antes de la muestra |
| B | Prioridad 1 | Tras aprobar la muestra |
| C | Prioridad 2 | Después de B, con el capítulo jugable |

Cada entrega en OGG y WAV maestro, con procedencia y una escena de audición en el escaparate de AUD-02. **Hecho cuando** cumple los criterios de [A-AUD](08-aceptacion-y-pruebas.md#criterios-de-aceptación).
