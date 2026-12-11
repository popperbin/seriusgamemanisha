# 08 · Preguntas para Mateo

Cada pregunta tiene una **recomendación**, pero no se aplica nada hasta que respondas. Puedes contestar «sí a las recomendaciones, menos…». Las respuestas se anotan en [08-decisiones](../matnichan/08-decisiones.md).

| ID | Pregunta | Qué se sabe | Recomendación |
|---|---|---|---|
| **P-01** | ¿DIR-02 sustituye o complementa a DIR-01 v1.0 como especificación vigente? | DIR-01 sigue `APR`; DIR-02 solo la operacionaliza y añade contratos | Complementa. DIR-01 manda donde choquen, hasta que apruebes DIR-02 v1.0 |
| **P-02** | «Ingeniero» y «Cartógrafo A»: ¿es el mismo personaje y cuál es el rótulo oficial en documentos? | El catálogo lo trata como PER-01; el nombre propio es `RSV` (DEC-03) | «Ingeniero (diseño: Cartógrafo A)» en documentos; «Cartógrafo A» solo en referencias de arte |
| **P-03** | (Comparativa en [11 §1](11-comparativa-retratos-iconos-paletas.md#1-retratos-de-sintonía)) Los retratos de Sintonía (64×64) son pinturas reducidas, no píxeles nativos (≈2 700 colores). ¿Se mantienen como están, se redibujan en píxel nativo o se mantienen como excepción de «retrato ilustrado»? | Están `APR` tal como se entregaron; chocan con el lenguaje de sprites y fondos | Mantener como excepción documentada hasta que veas una **muestra** de uno redibujado a 64×64 en 16–24 colores, lado a lado |
| **P-04** | Los fondos isométricos `sala_laboratorio.png` y `sala_contencion.png` siguen referenciados. ¿Se sustituyen por los interiores 3/4 de ART-PROD-01? | ART-D02 los descartó (INC-11); el Laboratorio aún carga el isométrico | Sustituir **después** de la entrega y solo con tu muestra; no tocar `cf9ffb7` |
| **P-05** | (Comparativa en [11 §2](11-comparativa-retratos-iconos-paletas.md#2-iconografía)) ¿Qué familia de iconos y utilería se adopta (píxel 16×16, píxel 24×24 o mantener los blancos)? | Hay tres familias mezcladas; los blancos exigen atribución CC BY 3.0 | Una muestra de 1 icono en 16×16 y 24×24; tú eliges. Los blancos quedan como provisionales hasta entonces |
| **P-06** | El exterior de Chanty no es pixel art nativo (aprobado). ¿Se acepta como excepción permanente o se plantea una versión en píxel? | ART-D08 `APR`; es parte de la identidad actual del juego | Excepción permanente: se coordinan los sprites al exterior con la escala ×2 y no se rehace |
| **P-07** | ART-D16: ¿se quita el dibujo grande del aparato de Sintonía? | `PRP`; la aprobación visual actual conserva el aparato | Sí, pero en una muestra de pantalla, no en lote |
| **P-08** | ¿Se producen sprites de los cuatro secundarios (Remedios, Aurelio, Tuerca, Iván) o solo retratos? | Hoy solo hay retratos | Solo retratos hasta que el capítulo 2 los necesite (DEC-21) |
| **P-09** | Paletas por facción: ver **P-16** (sustituye a esta) | La propuesta original fallaba; corregida | — |
| **P-10** | Rejilla para objetos, VFX y secundarios nuevos | No hay rejilla aprobada | Fijarla solo tras ver las muestras de P-05 |
| **P-11** | Reglas de generación (02 §7) | **Resuelta por dirección:** generación directa permitida si supera los criterios; reconstrucción procedimental con polígonos prohibida | — (se aplica) |
| **P-12** | ¿Quién valida la «semejanza y acabado» de cada muestra de Astra y Antigravity? | ART-REV-01 lo reservó a ti | Tú, con la lista de [09](09-revision-muestras.md) como apoyo |

## Preguntas añadidas en la revisión de dirección

| ID | Pregunta | Qué se sabe | Recomendación |
|---|---|---|---|
| **P-13** | ¿El «sprite de combate inferior» de la lámina `0d93324` es el **sprite de píxel mayor de la fila central** de `confinado.png`? | La lámina tiene dos sprites de píxel (menor: exploración; mayor: combate) y un tercer elemento, la maqueta `combate-confinado.png` | Confirmar que es el mayor. DIR-02 lo usa así. Además: ¿el pantalón fundido con la piel (propuesta de Astra en INC-02) se aprueba o se descarta? La referencia de combate conserva el pantalón |
| **P-14** | ¿Cuál es la referencia visual obligatoria **del Cartógrafo** a escala de sprite? | La lámina A es de tres vistas grandes; la figura de 24×40 aparece pequeña en la lámina del Confinado y en `art-char-01/p1/a_24x40.png` | Usar la lámina A para diseño y `a_24x40.png` + la figura de 24×40 de `0d93324` para escala; validar con captura a ×4 |
| **P-15** | ¿Qué vistas de UI-REV-02 (#41) pasan a interfaces oficiales? | [10](10-revision-ui-rev-02.md): 18 hallazgos; riesgo bajo en Registro y Exploración, alto en Sintonía | Pasar Registro de radio y Exploración (sin minimapa) tras UI-01 y UI-02; el resto, después de sus hallazgos |
| **P-16** | Paletas de facción: ¿v1 corregida (natural + silueta), v2 (separación por tono) o lámina a color antes de fijar? | La v1 de la v0.1 falla la separación ([11 §3](11-comparativa-retratos-iconos-paletas.md#3-paletas-de-facciones)) | Lámina a color por facción |

## Lo que **no** se pregunta porque ya está aprobado

Conceptos del Cartógrafo A y del Confinado B · rejillas 24×40 y 56×66 · retratos 64×64 / 96×96 · 320×180 ×4 con mosaico de 16 px · mapa de Chanty como exterior · emblemas SIA Enlace y UTOPIA Cuota · Refugio 07 sin rostro · fuentes Barlow Condensed e IBM Plex Mono · bestiario narrativo como canon y visual como reserva.
