# Catálogo

La ficha de cada recurso (requisitos, prioridad, dependencias) vive en [catalogo.json][cat] (77 recursos, PR #33). Los archivos de arte se asocian a esos ID en [archivos.json][arch] (PR #19). Aquí solo el índice y su estado según [08](08-decisiones.md); Tamaños, pivotes y entregas: [especificación artística v1.0](https://github.com/popperbin/seriusgamemanisha/blob/3b543d5/docs/matnichan/04-arte.md).

## Personajes

| ID | Nombre | Estado |
|---|---|---|
| PER-01 | El Ingeniero (diseño: Cartógrafo de señales) | `APR`; nombre `RSV` |
| PER-02 | Voz de Refugio 07 | `APR`, sin rostro |
| PER-03 | Presencia de SIA | `PRP` |
| PER-04 | Señal desconocida | `PRP` |
| PER-06 | Un rostro por facción | `APR` |
| PER-07 | Presencia de UTOPIA | `PRP` |
| PER-08 a 11 | Remedios Quispe, Aurelio Paz, Nélida «Tuerca» Rojas, Iván Soto | Personajes y [retratos](https://github.com/popperbin/seriusgamemanisha/pull/29) `APR`; arcos `PRP` |

## Criaturas y amenazas

| ID | Nombre | Familia | Estado |
|---|---|---|---|
| ENM-09 (= PER-05) | El confinado | Jefe de Contención | `APR`, con [sprite y nueve animaciones](https://github.com/popperbin/seriusgamemanisha/pull/28) |
| ENM-01, 02 | El Ordenanza, la Barredora | Centinelas de protocolo | `APR`; arte pendiente |
| ENM-03, 04 | Jauría del timbre, pájaros de cobre | Fauna adaptada | `APR`; arte pendiente |
| ENM-05, 06 | Musgo filtro, polillas de archivo | Continuidad biológica | `APR`; arte pendiente |
| ENM-07, 08 | Los del peaje, la cuadrilla del turno | Supervivientes hostiles | `APR`; arte pendiente |

Las doce figuras de ART-ENM-01 quedan como reserva visual (`RSV`), sin entrar al canon.

## Instituciones y facciones

| ID | Nombre | Estado |
|---|---|---|
| INS-01 | SIA, emblema «Enlace» | `APR` |
| INS-02 | UTOPIA, emblema «Cuota» | `APR` |
| INS-03 a 06 | Aislados, Custodios, Recuperadores, Restauradores | Base visual `APR`; nombres `PRV` |
| INS-07 | Instituto SIA de Competencias | Nombre `APR`; sello pendiente |
| INS-08 | Oficina de estudios de UTOPIA | `PRP` |

## Objetos

| ID | Nombre | Estado |
|---|---|---|
| COM-03 | Medidor de campo (Sintonía) | `APR`, con [interfaz](https://github.com/popperbin/seriusgamemanisha/pull/29) |
| OBJ-07, 08 | Folio de guardia, Receptor de manivela | Conservados `APR`; uso `PRP` |
| OBJ-01 | Radio portátil | Pendiente |
| OBJ-02 | Credencial del último búnker | `PRV`, en el juego |
| OBJ-03, 04 | Suministros etiquetados, huellas de facciones | `PRP`; dirección visual `APR` (ART-D12) |
| OBJ-05, 06 | Terminal académica, credencial profesional | Pendientes |
| DOC-01 | Documentos D01 a D03 | `PRV`, en el juego |
| DOC-04 | Certificado académico | Historia `APR`; arte pendiente |

## Lugares

Los lugares del capítulo 2 tienen ID `LUG` en `catalogo.json`; los anteriores, solo aquí.

| Lugar | Dónde | Estado |
|---|---|---|
| Exterior (mapa de Chanty) | — | `APR` |
| Almacén | Noroeste | En el juego |
| Laboratorio | Este | En el juego |
| Contención | Suroeste | En el juego |
| Estación central SIA | Epílogo | En el juego, como pantalla |
| La central y su tablero (LUG-01, 02) | Noreste | Capítulo 2, `PRP`; el quinto cable `APR` |
| Puente del peaje, planta AGUA-01, subestación (LUG-03 a 05) | Capítulo 2 | `PRP` |
| El subsuelo | Bajo la central | `RSV` |
| La Terraza, Depósito Seco, Taller del Puente, Antena Madre | Asentamientos | `PRP` (DEC-23) |

## Resto

Comunicaciones (`COM`), propaganda (`PRO`), secuencias (`SEC`), sonido (`SON`) y pistas ambientales (`AMB`): en [catalogo.json][cat].

[cat]: https://github.com/popperbin/seriusgamemanisha/blob/36d4fd7/data/narrativa/catalogo.json
[arch]: https://github.com/popperbin/seriusgamemanisha/blob/9eabe16/docs/referencias-visuales/art-nar-01/archivos.json
