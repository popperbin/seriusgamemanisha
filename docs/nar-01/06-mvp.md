# Contenido prioritario para el MVP

La entrega es el **11 de diciembre**. Antes de esa fecha solo vale la pena tocar texto.

## P0 · Antes de entregar: devolver las frases recortadas

**Hecho** el 10-dic en `9341d79` (PR #15). La tabla queda como registro de lo que faltaba. Los ejecutables publicados son anteriores y hay que volver a exportarlos.

En `scripts/flujo.gd` de la rama `integracion/astra-mvp-01` (PR #15). Solo cambian cadenas de texto.

| Dónde | Falta | Por qué importa |
|---|---|---|
| Intro (R00) | «No dejen que esta sea nuestra última señal.» | Es la frase que da título al juego |
| Epílogo (E01) | «Era una grabación. Lleva años repitiéndose.» y quién dice cada línea | Es **la revelación**: hoy el jugador no se entera de que la llamada era automática |
| D01 | «SIA solicita mantener el abastecimiento de las instalaciones subterráneas.» | Es la pista del capítulo I: alguien se quedó dentro |
| D02 | «Las estaciones continúan operativas.» · «Autor de la orden: acceso restringido.» | Convierte la avería en misterio |
| D03 | «Los organismos han desarrollado una capacidad de adaptación no prevista.» · «Solicitud de revisión: en espera.» | Explica la criatura |
| R02 | «[Interferencia]» | Corta la voz |
| R03 | «La seguridad de los ocupantes constituye nuestra prioridad.» | Sin ella se pierde la ironía |

El texto exacto está en `mensajes.json`. Después de cambiarlo: correr `tests/p0_integracion.tscn` y mirar que los paneles no se desborden.

## P1 · Primera iteración tras la entrega

1. El juego lee `data/narrativa/mensajes.json`.
2. La radio muestra emisor, rótulo de tipo y frecuencia; los documentos quedan guardados.
3. Muestra de la pantalla Sintonía → **aprobación de Mateo** → resto.
4. Carteles P02, P08, P09 y P10 y emblema de SIA.
5. Estática al llegar un mensaje.

## P2 · Ampliaciones

Dial y frecuencias que se descubren, emisiones R10–R15 y archivos H01–H06, viñetas de prólogo y epílogo, UTOPIA y las cuatro facciones.

## Dónde va cada cosa (Chanty y Nicolain)

| Quién | Qué | Dónde | Cuidado |
|---|---|---|---|
| Chanty | P02 y una antena | Cerca del punto de partida (0, 0), visible sin caminar | Sprite encima del mapa; los cuatro PNG originales no se editan |
| Chanty | Señal con el nombre de cada instalación | Junto a los tres accesos | Sin tapar el área de interacción (radio 52) |
| Chanty | Aviso pintado de los Aislados (P2) | Borde del mapa | Premia explorar; no bloquea |
| Nicolain | P08 | Fondo del juego de parejas | Detrás del tablero, sin competir con las cartas |
| Nicolain | P09 y emblema SIA | Panel del rompecabezas; la credencial puede llevar el emblema | No cambiar las piezas: se tienen que seguir distinguiendo |
| Nicolain | P10 | Fondo del combate | No tapar dados ni vida |

Regla para los dos: dentro de un minijuego solo hay arte fijo. Nada de ventanas ni mensajes.

## Cómo saber que quedó bien

- Se gana igual ignorando todo o leyéndolo todo.
- Una persona que juegue y lea puede contar con sus palabras: «la llamada era una grabación, pero alguien contestó».
- Nadie sale sabiendo quién empezó la guerra.
