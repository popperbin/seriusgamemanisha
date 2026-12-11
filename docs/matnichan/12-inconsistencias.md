# Informe de inconsistencias

Contradicciones, documentos viejos y duplicados encontrados el 10-dic. Cada hallazgo abierto tiene propuesta y responsable; los cerrados están al final.

## Afectan la entrega o una decisión

| ID | Problema | Propuesta | Quién |
|---|---|---|---|
| INC-10 | Hay tres órdenes de fusión distintos: [#10](https://github.com/popperbin/seriusgamemanisha/pull/10#issuecomment-7596158288) (#10 → #14 → integración), [entrega-11dic](https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/entrega-11dic.md) (Chanty→#15, #12→#10, #14, #15, #10) y [despliegue](https://github.com/popperbin/seriusgamemanisha/blob/ff4adf2/docs/despliegue.md)/#18 (#18 → #15 → main) | Usar el de entrega-11dic (el único probado en conjunto) y decidir dónde entra #18 | Equipo |
| INC-14 | Los iconos CC BY 3.0 exigen atribución y el juego no muestra créditos; los ZIP la incluyen, la web no | Antes de publicar en la web, añadir créditos visibles o un archivo servido junto al juego | Equipo |
| INC-19 | La rama pública `PRINCIPAL` (`87b99af`) incluye sprites de Pokémon y un video de terceros | No portarlos (ya lo exige INT-02) y que su autor los quite de la rama | Chanty, Mateo |

## Documentos viejos

| ID | Dice | Vigente | Propuesta |
|---|---|---|---|
| INC-01 | README, diseno.md, marcas.md y sprints.md: vista **isométrica** | Pixel art 3/4 (ART-D01) | Lo corrige #14 |
| INC-11 | En la candidata, la sala de Contención usa un fondo **isométrico** (`assets/fondos/sala_contencion.png`) y no dibuja la criatura | ART-D01, DEC-19 | No tocar antes de la entrega; resolver con ART-ENM-01 |
| INC-09 | diseno.md: rompecabezas de 6 piezas intercambiables, sin desplazamiento libre, «no se exige arte pixelado» | Deslizante, movimiento libre, pixel art | Actualizar al fusionar #15 |
| INC-18 | [art-prod-01.md](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/art-prod-01.md) da a Chanty coordenadas del exterior alternativo | Mapa de Chanty (ART-D08) | Marcarlo como histórico |

## Duplicados y orden

| ID | Problema | Propuesta |
|---|---|---|
| INC-08 | Los textos del juego están en `scripts/flujo.gd` y en `data/narrativa/mensajes.json` | La biblioteca manda; el juego la leerá (TEC-03) |
| INC-13 | Créditos repartidos en seis archivos; el registro maestro no está en la candidata | Unificar al fusionar #10 |
| INC-15 | PR abiertos ya reemplazados (#3, #4) o contenidos en #10 (#5, #7, #8, #9). El bloqueo de #11 se resolvió en #15 y el encargo de #6 se ejecutó | El equipo los cierra sin borrar ramas |
| INC-16 | El README lista tres integrantes y no menciona a Astra ni a Antigravity | Enlazar [10](10-equipo.md) |
| INC-12 | «Capítulo» significa cada instalación (diseno.md) y también la historia siguiente («segundo capítulo») | Adoptar «historia» y «capítulo» como en [01](01-vision.md) |

## Cerradas

| ID | Qué era | Cómo se cerró |
|---|---|---|
| INC-02 | Faltaban la bandeja y las rayas; el confinado parecía una persona | [#28](https://github.com/popperbin/seriusgamemanisha/pull/28), aprobado |
| INC-03 | El anexo daba el protagonista en 24×32 | [Especificación v1.0](https://github.com/popperbin/seriusgamemanisha/blob/3b543d5/docs/matnichan/04-arte.md), aprobada; falta fusionarla |
| INC-04 | El manual fijaba protagonista y mutante anteriores | [Especificación v1.0](https://github.com/popperbin/seriusgamemanisha/blob/3b543d5/docs/matnichan/04-arte.md), aprobada; falta fusionarla |
| INC-05 | Dos bestiarios | DEC-20: el narrativo es canon; el de Astra, reserva |
| INC-06 | Decisiones resueltas que seguían abiertas en NAR-01 | [#33](https://github.com/popperbin/seriusgamemanisha/pull/33) |
| INC-07 | `catalogo.json` con estados viejos y dos ID para la criatura | [#33](https://github.com/popperbin/seriusgamemanisha/pull/33): estados al día; PER-05 es alias de ENM-09 |
| INC-17 | UTOPIA con «centro lleno» | [#33](https://github.com/popperbin/seriusgamemanisha/pull/33): «centro compartido» |
