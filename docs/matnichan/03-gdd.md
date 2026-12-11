# Diseño del juego (GDD)

> **Aviso:** esta página describe la candidata anterior (`9341d79`). El GDD vigente para la entrega es [`docs/entrega/02-gdd.md`](../entrega/02-gdd.md).

Responsables: Nicolain (minijuegos y balance) y Chanty (mapa y estructura). El documento original es [diseno.md](../diseno.md); su §3 (isométrico) y parte de §6–7 quedaron atrás. Esta página describe **lo que hace la candidata `9341d79`**.

## Bucle

Menú → intro por radio → exterior → entrar a una instalación → minijuego → resultado y documento opcional → exterior → siguiente → restablecer la estación → respuesta de Refugio 07.

## Controles

WASD o flechas para caminar; **E** o Intro en un acceso; botones en los desafíos.

## Instalaciones

| Orden | Lugar | Minijuego | Regla en la candidata | Premio al ganar |
|---|---|---|---|---|
| 1 | Almacén | Parejas de suministros | 6 parejas, 18 intentos; lo encontrado va a la mochila | +25 agua, +20 comida |
| 2 | Laboratorio | Rompecabezas deslizante 3×2 | Reconstruye la credencial del último búnker | +25 salud, credencial |
| 3 | Contención | Dados contra la criatura | d6, 3 PV cada uno; impulso +1 por 5 de energía | +25 energía, llave |

## Supervivencia

- Cuatro barras de 0 a 100: agua, comida, salud, energía. Empiezan en 60.
- Entrar cuesta 10 de agua, 8 de comida y 10 de energía. Abandonar no lo devuelve.
- Perder resta 15 de salud. Salud en 0 termina la expedición.
- Cada premio se aplica una sola vez.

Estado de estas reglas: `PRV` ([JUE-03 a JUE-08](08-decisiones.md#juego)).

## Narrativa dentro del juego

Todo es omitible. La radio parpadea con un contador y se abre cuando el jugador quiere. Nunca aparece nada durante un minijuego. Rutas y eventos: [ruta de revelaciones](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-01/02-ruta.md).

## Espacio

Mapa de Chanty en cuatro piezas, con cámara que sigue al jugador. Accesos: almacén al noroeste, laboratorio al este, contención al suroeste; el noreste está libre para crecer. Hoy solo el borde tiene colisión. Coordenadas: [mapa-integracion.md](https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/mapa-integracion.md).

## Aprendizaje

| Actividad | Competencia |
|---|---|
| Gastar o reservar recursos | Planificación y prioridades |
| Parejas | Atención y memoria visual |
| Rompecabezas | Resolución de problemas |
| Dados con impulso | Riesgo y probabilidad |

El resumen educativo de final de partida que pide diseno.md §4 está sin verificar en la candidata (`VT`).

## Decisiones de Chanty y Nicolain recuperadas

| Quién | Decisión | Fuente |
|---|---|---|
| Chanty | Composición del exterior en cuatro piezas, orientación, cámara y movimiento | [`e8441c8`](https://github.com/popperbin/seriusgamemanisha/commit/e8441c8accc1e3d3cd9d23688cc3de161d2732d2) |
| Nicolain | Tres minijuegos como capas independientes con `terminado(resultado)` | [`44a2330`](https://github.com/popperbin/seriusgamemanisha/commit/44a233002fa3d5f7ee799bb8207d056d5a3b248b) |
| Nicolain | Mochila alimentada por las parejas; rompecabezas deslizante; combate con señal `turno_resuelto` | mismo commit |

Sus preguntas abiertas están en [10](10-equipo.md#chanty-y-nicolain).

## Capítulo 2 (prototipo de texto, no implementado)

«El agua primero»: tres actos, cinco encuentros con salida sin combate y una decisión final con consecuencias. Reutiliza mapa, rompecabezas, parejas y dados; **no pide ningún minijuego nuevo**. Se puede jugar en texto desde [#33](https://github.com/popperbin/seriusgamemanisha/pull/33).

[Estructura y encuentros](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/01-estructura.md) · [Mecánicas que faltan](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/06-recursos.md)
