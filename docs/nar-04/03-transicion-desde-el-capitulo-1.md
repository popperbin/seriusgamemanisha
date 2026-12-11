# 3 · Transición desde el epílogo del capítulo 1

Regla de esta transición: **no se toca ningún texto ni mecánica de Última Señal**. El capítulo 2 se engancha *después* de lo que ya está aprobado y entregado.

## Cómo termina hoy el capítulo 1

Del código actual (`scripts/flujo.gd`, rama de integración v0.3) y de [`mensajes.json`](../../data/narrativa/mensajes.json):

| Paso | Qué ocurre | Fuente |
|---|---|---|
| 1 | Con las tres instalaciones recuperadas aparece el botón «Restablecer estación» | `flujo.gd`, menú |
| 2 | Se abre el epílogo **E01 «Última señal»**: *Ingeniero:* «Era una grabación. Lleva años repitiéndose.» → «Aquí estación central SIA. Si alguien puede escucharme… responda.» → *Refugio 07:* «Aquí refugio 07. Te escuchamos.» | `mensajes.json`, E01 |
| 3 | Pantalla de victoria: «Tres instalaciones recuperadas. Salud restante · N / 100» con un solo botón, **Reiniciar** | `flujo.gd`, `victoria()` |
| Audio | El epílogo usa `aud02_mus_epilogo_silencio`: la firma de SIA se apaga y queda el vacío | AUD-02 |

El estado que queda al terminar (`scripts/estado.gd`): cuatro barras (`agua`, `comida`, `salud`, `energia`, de 0 a 100), `completados` (las tres instalaciones), `tarjeta`, `llave` y los objetos de la mochila.

## Lo que el capítulo 2 puede dar por sentado

| Hecho | Cómo lo usa el capítulo 2 |
|---|---|
| La estación funciona y alguien contestó | La visita de Remedios ocurre en una estación «que quedó encendida» (NAR-02) |
| El Ingeniero tiene un certificado sellado | Es el único papel que puede entregar al Ordenanza (aprobado, NAR-D18) |
| Tres instalaciones recuperadas | Almacén y Laboratorio se vuelven a visitar (reutilización, [doc 5](05-reutilizacion.md)); Contención **no se vuelve a abrir** en este capítulo |
| Refugio 07 contestó | **No se menciona.** Es un misterio reservado |

## Lo que el capítulo 2 no puede decir

- Quién es Refugio 07, ni siquiera de forma indirecta («los de la radio», «los de abajo»).
- Que Remedios, Aurelio, Tuerca o Iván vengan *por* esa respuesta. Remedios llega por el agua. Ninguno de los cuatro puede saber quién habla desde Refugio 07 (ya fijado en [NAR-03 · personajes](../nar-03/02-personajes.md#lo-que-ninguno-sabe)).
- Que el Silencio terminó. La estación vuelve a funcionar; el mundo no.

## Propuesta de enlace (3 pasos)

```
E01 sin cambios ──► Victoria («Salud restante…») ──► [Continuar] ──► Tarjeta «Capítulo 2 · El agua primero» ──► C2-01
```

| Paso | Qué es | Cambio respecto de hoy | Quién lo toca |
|---|---|---|---|
| T0 | E01 | Ninguno | Nadie |
| T1 | Victoria | Un segundo botón **«Continuar»** junto a «Reiniciar». El texto no cambia | Nicolain, **tras aprobar** [NAR-D22](09-decisiones.md) |
| T2 | Tarjeta de capítulo | Pantalla negra con el título y, opcionalmente, una línea de tiempo | Astra (tipografía y composición), Nicolain (pantalla) |
| T3 | C2-01 | La estación, de mañana; suenan golpes en la puerta | Astra, Antigravity |

**Hasta que Mateo apruebe NAR-D22, el botón «Continuar» no se añade.** El capítulo 2 se prueba por una entrada de desarrollo (contrato en el [doc 6](06-contratos-de-implementacion.md#nicolain--implementación)), no desde el juego entregado.

### La línea de tiempo (decisión de Mateo)

| Opción | Texto de la tarjeta | A favor | En contra |
|---|---|---|---|
| **A** | Solo «Capítulo 2 · El agua primero» | No inventa cronología (DEC-14 pide no mostrar «año 12») | El salto queda sin marcar |
| **B** | «Unos días después» | Marca el salto sin dar cifra | Fija una duración, que hoy no existe |
| **C** | «Doce años y unas semanas» | Ancla el calendario | Choca con DEC-14 |

**Recomendación: A.** Solo se añade tiempo si Mateo lo pide.

### La primera línea de C2-01

Hoy el guion dice: *«Es la primera vez en doce años que golpean.»* Eso muestra el número 12, que DEC-14 recomienda **no mostrar** (la decisión está abierta, no cerrada). Propuesta de texto equivalente y sin cifra: *«Es la primera vez que golpean la puerta de la estación.»* Queda en [NAR-D25](09-decisiones.md); mientras tanto se mantiene la línea tal como está en NAR-03.

## Qué hereda el capítulo 2 del estado del capítulo 1

El prototipo empieza con 2 raciones, 60 de energía y 60 de salud, sin relación con el estado en que Última Señal termine. El juego real tiene cuatro barras. Hay dos formas de resolverlo ([NAR-D23](09-decisiones.md)):

| | A · Heredar | B · Valores fijos |
|---|---|---|
| Cómo | Las barras del capítulo 1 pasan al 2, con un mínimo de seguridad | El capítulo 2 empieza siempre en 2 raciones, 60 de energía y 60 de salud |
| Ventaja | Lo jugado importa | Partida reproducible; las pruebas dejan de depender de cómo se terminó el capítulo 1 |
| Riesgo | Un jugador que terminó con salud baja arranca el capítulo en mal estado | Lo jugado no pesa |
| Coste | Mapear `comida` y `agua` a «raciones» | Ninguno |

**Recomendación: B.** El capítulo 2 trata de a quién va la energía, no de cuánto sobrevivió el jugador al capítulo 1. En B las barras `agua` y `comida` se conservan sin usarse (no se pierde ningún dato por si Mateo prefiere A más adelante).

## El certificado

El capítulo 2 depende de que el Ingeniero *tenga* un certificado para entregar (o conservar). Hoy el juego no lo registra: DOC-04 está **pendiente** en el catálogo y `estado.gd` no tiene ningún campo para él. La propuesta es añadir una sola bandera, `certificado = true`, al empezar el capítulo 2 ([NAR-D29](09-decisiones.md)). No hace falta un objeto nuevo en la mochila.

## Qué ve el jugador, de punta a punta

| Momento | Pantalla | Sonido (propuesta, a confirmar por Antigravity) |
|---|---|---|
| Fin del E01 | Retrato de Refugio 07 ausente; solo texto | `aud02_mus_epilogo_silencio` hasta su fin |
| Victoria | Pantalla actual | Silencio breve, sin música nueva |
| Tarjeta | Negro, título | Un ambiente de radio muy bajo; no se usa la firma de SIA: en C2-07 es la que atrae a los perros y debe reconocerse al oírla allí por primera vez |
| C2-01 | Estación, de mañana | Ambiente de estación; golpes en la puerta (`SON-08`, nuevo) |

## Prueba de la transición

Criterios en [doc 8 · T-01 a T-04](08-aceptacion-y-pruebas.md#pruebas-narrativas).
