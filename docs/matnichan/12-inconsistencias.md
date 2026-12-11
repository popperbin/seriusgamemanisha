# Informe de inconsistencias

Contradicciones, documentos viejos y duplicados encontrados el 10-dic. La [especificación artística v1.0](04-arte.md) resuelve INC-03 e INC-04. DEC-20 resuelve INC-05. La producción de las pistas de INC-02 y el fondo 3/4 de INC-11 se puede revisar en [ART-ENM-02](https://github.com/popperbin/seriusgamemanisha/pull/28). Las tablas conservan los hallazgos de la auditoría inicial.

## Afectan la entrega o una decisión

| ID | Problema | Propuesta | Quién |
|---|---|---|---|
| INC-10 | Hay tres órdenes de fusión distintos: [#10](https://github.com/popperbin/seriusgamemanisha/pull/10#issuecomment-7596158288) (#10 → #14 → integración), [entrega-11dic](https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/entrega-11dic.md) (Chanty→#15, #12→#10, #14, #15, #10) y [despliegue](https://github.com/popperbin/seriusgamemanisha/blob/ff4adf2/docs/despliegue.md)/#18 (#18 → #15 → main) | Usar el de entrega-11dic (el único probado en conjunto) y decidir dónde entra #18 | Equipo |
| INC-14 | Los iconos CC BY 3.0 exigen atribución y el juego no muestra créditos; los ZIP la incluyen, la web no | Antes de publicar en la web, añadir créditos visibles o un archivo servido junto al juego | Equipo |
| INC-02 | La muestra de [#22](https://github.com/popperbin/seriusgamemanisha/pull/22) (actualizada en `0d93324`, ya reconoce DEC-19) trae el horario, los guantes, las lámparas y la ficha, pero no las dos pistas añadidas en [#21](https://github.com/popperbin/seriusgamemanisha/issues/21#issuecomment-7600023675): la bandeja y las rayas. El confinado es bípedo, con cabestrillo y ropa; Astra propone fundir paño y piel para no cerrar su pasado | Añadir las dos pistas y aplicar ese ajuste antes de aprobar | Astra |
| INC-05 | Conviven dos bestiarios: NAR-02 (8 criaturas en 4 familias) y el de doce figuras de ART-ENM-01 (farol de ronda, cangrejo de sifón…), con otras familias y sin ID. #22 ya dibuja una figura por cada familia narrativa, pero no dice qué pasa con las doce | Mateo elige cuál es la base antes de DEC-20 | Mateo, Astra, Claude |

## Documentos viejos

| ID | Dice | Vigente | Propuesta |
|---|---|---|---|
| INC-01 | README, diseno.md, marcas.md y sprints.md: vista **isométrica** | Pixel art 3/4 (ART-D01) | Lo corrige #14 |
| INC-11 | En la candidata, la sala de Contención usa un fondo **isométrico** (`assets/fondos/sala_contencion.png`) y no dibuja la criatura | ART-D01, DEC-19 | No tocar antes de la entrega; resolver con ART-ENM-01 |
| INC-03 | [Anexo pixel](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/manual-pixel-3-4.md): protagonista 24×32 aprobado | 24×40 (ART-D06) | Astra, en la especificación v1.0 |
| INC-04 | [Manual v0.2](https://github.com/popperbin/seriusgamemanisha/blob/893d1b0/docs/direccion-artistica.md) §4: ART-COR-03 fija protagonista y mutante | Cartógrafo A y el confinado | Igual |
| INC-09 | diseno.md: rompecabezas de 6 piezas intercambiables, sin desplazamiento libre, «no se exige arte pixelado» | Deslizante, movimiento libre, pixel art | Actualizar al fusionar #15 |
| INC-06 | [09-decisiones.md](https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-01/09-decisiones.md) deja abiertas DEC-07, 08 y 10; NAR-01 habla de «15 decisiones» (son 25) | Acta de #19; [08](08-decisiones.md) | Claude, al continuar NAR |
| INC-07 | catalogo.json: SIA en «concepto», UTOPIA y facciones en «propuesto»; SON-01 «pendiente» aunque el archivo existe; la criatura tiene dos ID (PER-05 y ENM-09) | Acta de #19 | Claude; dejar PER-05 como alias de ENM-09 |
| INC-17 | UTOPIA con «centro **lleno**» (fichas NAR-01) | «Centro **compartido**» (acta #19) | Claude |
| INC-18 | [art-prod-01.md](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/art-prod-01.md) da a Chanty coordenadas del exterior alternativo | Mapa de Chanty (ART-D08) | Marcarlo como histórico |

## Duplicados y orden

| ID | Problema | Propuesta |
|---|---|---|
| INC-08 | Los textos del juego están en `scripts/flujo.gd` y en `data/narrativa/mensajes.json` | La biblioteca manda; el juego la leerá (TEC-03) |
| INC-13 | Créditos repartidos en seis archivos; el registro maestro no está en la candidata | Unificar al fusionar #10 |
| INC-15 | PR abiertos ya reemplazados (#3, #4) o contenidos en #10 (#5, #7, #8, #9). El bloqueo de #11 se resolvió en #15 y el encargo de #6 se ejecutó | El equipo los cierra sin borrar ramas |
| INC-16 | El README lista tres integrantes y no menciona a Astra ni a Antigravity | Enlazar [10](10-equipo.md) |
| INC-12 | «Capítulo» significa cada instalación (diseno.md) y también la historia siguiente («segundo capítulo») | Adoptar «historia» y «capítulo» como en [01](01-vision.md) |
