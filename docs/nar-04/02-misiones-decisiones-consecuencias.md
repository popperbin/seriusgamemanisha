# 2 · Misiones, decisiones y consecuencias

Todo lo de abajo sale de [`capitulo2.json`](../../data/narrativa/capitulo2.json). Los efectos son los del prototipo; cualquier cifra distinta en producción exige pasar por [NAR-D23 y NAR-D24](09-decisiones.md).

## Misiones

El capítulo tiene **una misión principal** con seis objetivos y **cuatro peticiones** que se resuelven al repartir la energía. No hay misiones secundarias: ninguna historia nueva entra con este capítulo.

### Misión principal · «Encender la central»

| # | Objetivo (texto del registro de misión) | Escena | Se cumple cuando | Obstáculo |
|---|---|---|---|---|
| 1 | Entrar a la central | C2-02 | Cualquiera de las tres salidas de `puerta` | Ordenanza (ENM-01) |
| 2 | Reconstruir el plano | C2-03 | Resolver `errata` (las tres opciones cumplen) | Polillas (ENM-06) |
| 3 | Conseguir la rueda dentada | C2-04 | `fabricada` o `prestada` | Tuerca |
| 4 | Llegar a la planta de agua | C2-05 → C2-06 | Resolver `peaje` y luego `filtro` | Peaje (ENM-07), musgo (ENM-05) |
| 5 | Reconectar el cable de la subestación | C2-07 | Resolver `perros` | Jauría (ENM-03) |
| 6 | Repartir la energía | C2-08 a C2-10 | Pulsar «Encender» en `reparto`, o escribir los turnos | Ninguno: decide el jugador |

Los textos del registro de misión son **propuesta**: hoy el juego no tiene registro de misiones (solo «Objetivo · …» en el menú, `scripts/flujo.gd`). El contrato para Nicolain pide reutilizar esa línea, no un sistema nuevo.

### Las cuatro peticiones

| Quién | Pide | Avance antes del reparto | Se cumple del todo si… | Si no |
|---|---|---|---|---|
| Remedios (Aislados) | Agua limpia | `filtro_sano` (C2-06); `aislados` +1 si preguntó por la niña | Recibe energía y el filtro está sano | Fiebre en La Terraza |
| Aurelio (Custodios) | Secar el archivo | `archivo_seco` (C2-03); `custodios` +1 a +4 según cómo trató la errata | Recibe energía | Polillas en Medicina |
| Tuerca (Recuperadores) | La bomba de su pueblo | `pieza_nueva` (+2) o `pieza_prestada` (−1) | Recibe energía y no le pidió prestada la rueda | Pueblo cerrado |
| Iván (Restauradores) | La antena | Ninguno | Recibe energía | Dinamo a pedal |

Observación para la revisión de Mateo (NAR-D13): Iván no tiene ningún avance previo al reparto, porque sus rasgos solo se activan en la reunión y en la opción de SIA. No es un error; es una asimetría que conviene saber antes de producir sus escenas.

## Decisiones, una por una

Código `Dnn` solo para este documento. **Coste** es lo que sale de los recursos del jugador; **consecuencia** es lo que se ve después y dónde.

| # | Decisión | Escena | Opciones y coste | Consecuencia inmediata | Consecuencia diferida (dónde se ve) |
|---|---|---|---|---|---|
| D1 | ¿Preguntar por la niña antes que por el agua? | C2-01 | Sí (gratis) / no (gratis) | Remedios deja de mirar la antena | `aislados` +1 (relación) |
| D2 | ¿Qué hacer con el Ordenanza? | C2-02 | Dar el certificado / esperar (−10 energía) / borrar su recorrido | Cambia el diálogo | Sin título: líneas de Aurelio y Tuerca. Borrado: `custodios` −1 y el pasillo deja de barrerse |
| D3 | ¿Secar las polillas? | C2-03 | Secador (−10 energía) / ir al grano | — | `archivo_seco`: Aurelio lo agradece en la reunión; `custodios` +1 |
| D4 | ¿Cómo armar el plano? | C2-03 | Armarlo / pedir su copia a Aurelio (ambos con minijuego) | — | `custodios` +1 solo si lo arma |
| D5 | ¿Qué se hace con la errata? | C2-03 | Tachar y firmar / anotar al margen / no tocar | Aurelio reacciona | **Obedecer:** `inundacion`, la sala se inunda al encender y otra vez «llegó la primavera» en el mes. **Margen:** `custodios` +2 y Aurelio escribe «cerrar» |
| D6 | ¿Cómo se consigue la rueda? | C2-04 | Fabricarla (−10 energía, parejas) / pedirla prestada | Tuerca reacciona | **Fabricada:** `recuperadores` +2. **Prestada:** `recuperadores` −1; reproche en la reunión; si el Taller no recibe energía, no hay nota |
| D7 | ¿Cómo se cruza el puente? | C2-05 | Pagar (1 ración) / arreglar la bomba (−15 energía, exige `recuperadores`≥1) / mostrar la pantalla apagada (gratis) / pelear | Cada salida tiene su escena | Una línea en el mes: puesto de agua, dos con chaleco o barricada |
| D8 | ¿Cómo se carga el musgo? | C2-06 | Enfriar (−10 energía) / lámpara (−20 energía) / quemar (gratis, mala) | Cambia el agua | `filtro_sano` o `filtro_pobre`: estado de la niña en el mes. Quemar: `aislados` −1 |
| D9 | ¿Cómo se pasa la jauría? | C2-07 | Otro timbre lejos (1 ración) / silencio (−15 energía) / darles de comer (2 raciones) / pelear | Cada salida tiene su escena | `perro`: «Cliente preferente» duerme junto a la turbina |
| D10 | ¿Se escucha el quinto cable? | C2-08 | Sí (gratis, una vez) / abrir la puerta | La aguja sube de noche | `escucho` solo evita repetirlo. **No cambia nada más**: es aprobado (NAR-D21) y no revela nada |
| D11 | ¿Cómo se reparte la energía? | C2-10 | Elegir a dos / turnos / cortar el quinto cable (alcanza para tres) / que decida SIA | Ver tabla siguiente | Toda la línea de «Un mes después» |

## La decisión final

| Elección | Alcanza para | Efecto en los datos | Lo que queda | Lo que el juego no dice |
|---|---|---|---|---|
| Dos pueblos | 2 de 4 | `libres`=2; dos `luz_*` | Los otros dos se resienten | — |
| Turnos | Todos, a medias | `turnos`=1 | A ninguno le alcanza; UTOPIA felicita por la decisión («nadie encendió ese altavoz») | Quién encendió el altavoz |
| Cortar el quinto cable | 3 de 4 | `corte`=1; `libres`=3 | El contador deja de girar; aparece «Restablecimiento: en espera» | Qué hay abajo |
| Que decida SIA | Ninguno | `pregunto_sia`=1, `restauradores` +1 | El módulo se asigna todo y devuelve la decisión | Nada (SIA es amable y vacía) |

Ninguna se presenta como correcta (aprobado en NAR-03). No hay pantalla de derrota: la consecuencia es lo que se ve un mes después.

## Un mes después: de dónde sale cada línea

Cada pueblo tiene variantes. Esta tabla fija la **cobertura que debe tener cualquier implementación**; la prueba P-12 del [doc 8](08-aceptacion-y-pruebas.md) la comprueba.

| Lugar | Variante | Condición |
|---|---|---|
| La Terraza | Agua clara, la niña juega con el termómetro | Recibió energía y `filtro_sano` |
| La Terraza | Agua con sabor a quemado | Recibió energía y `filtro_pobre` |
| La Terraza | Hierven agua marrón | Sin energía y sin turnos |
| La Terraza | Una semana de agua, tres de ollas | `turnos` |
| El Depósito Seco | Aurelio corrige erratas con lámpara | Recibió energía |
| El Depósito Seco | Polillas en Medicina | Sin energía y sin turnos |
| El Depósito Seco | Un estante por semana | `turnos` |
| El Taller del Puente | La bomba no para, hay lechugas | Recibió energía |
| El Taller del Puente | Casas cerradas con llave inglesa y nota «Vuelvo con la lluvia» | Sin energía, sin turnos, sin `pieza_prestada` |
| El Taller del Puente | Casas cerradas, sin nota | Sin energía, sin turnos, con `pieza_prestada` |
| El Taller del Puente | La mitad se fue | `turnos` |
| La Antena Madre | Iván preguntó: «Su consulta es importante» | Recibió energía |
| La Antena Madre | Dinamo a pedal | Sin energía y sin turnos |
| La Antena Madre | Emite los martes de la tercera semana | `turnos` |
| El puente | Venden agua, primera taza gratis | `peaje_amigo` |
| El puente | Dos con chaleco, pantalla apagada | `peaje_roto` |
| El puente | Barricada | `peaje_golpeado` |
| Turbina | «Cliente preferente» duerme junto a ella | `perro` |
| Sala de control | Se inundó otra vez | `inundacion` |
| Tablero | El contador sigue girando | Sin `corte` |
| Tablero | «Restablecimiento: en espera» | `corte` |

Pagar el peaje no deja línea propia: es una salida neutra y así debe quedar. Si Mateo quiere que deje huella, es una línea más, no una escena.

## Economía de recursos (lo que el prototipo hace y lo que no)

Valores iniciales del prototipo: **2 raciones, 60 de energía, 60 de salud**.

| Recurso | Entra en | Gasto máximo sin combate | Observación |
|---|---|---|---|
| Raciones | Peaje (1), perros (1 o 2) | Demanda máxima 3 (peaje 1 + perros 2) contra 2 disponibles: no se pueden elegir a la vez las dos salidas más caras | Las opciones con ración **sí** se bloquean si faltan |
| Energía | Seis puntos del recorrido | **80** en la ruta más cara (10+10+10+15+20+15) contra 60 disponibles | **Ninguna opción se bloquea por falta de energía**; el valor se detiene en 0 sin aviso |
| Salud | Dos combates | −10/−20 en el peaje y −10/−25 en los perros: máximo −45 | Con 60 no llega a 0, pero heredando valores bajos del capítulo 1 sí podría |

Es el hallazgo H-02: el capítulo no se rompe (siempre hay una salida sin recursos y la prueba exhaustiva no encuentra bloqueos), pero energía y salud son **decorado**. La decisión sobre cómo deben comportarse es [NAR-D24](09-decisiones.md).
