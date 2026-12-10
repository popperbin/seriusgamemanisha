# Catálogo

La ficha de cada recurso (requisitos, prioridad, dependencias) vive en [catalogo.json][cat] (67 recursos, PR #20). Los archivos de arte se asocian a esos ID en [archivos.json][arch] (PR #19). Aquí solo el índice y su estado según [08](08-decisiones.md); donde `catalogo.json` dice otra cosa, ver [INC-07](12-inconsistencias.md).

Para tamaños, pivotes, maestros y entregas de producción, consultar la [especificación artística v1.0](04-arte.md#catálogo-de-producción-y-procedencia).

## Personajes

| ID | Nombre | Estado |
|---|---|---|
| PER-01 | El Ingeniero (diseño: Cartógrafo de señales) | `APR`; nombre `RSV` |
| PER-02 | Voz de Refugio 07 | `APR`, sin rostro |
| PER-03 | Presencia de SIA | `PRP` |
| PER-04 | Señal desconocida | `PRP` |
| PER-06 | Un rostro por facción | `APR` el concepto (DEC-17); retratos en revisión |
| PER-07 | Presencia de UTOPIA | `PRP` |
| PER-08 a 11 | Remedios Quispe, Aurelio Paz, Nélida «Tuerca» Rojas, Iván Soto | `APR` los personajes (DEC-22); aplicación visual en revisión |

## Criaturas y amenazas

| ID | Nombre | Familia | Estado |
|---|---|---|---|
| ENM-09 (= PER-05) | El confinado | Jefe de Contención | `APR` el concepto; silueta 56×66 aprobada; sprite producido en revisión |
| ENM-01, 02 | El Ordenanza, la Barredora | Centinelas de protocolo | `APR` (DEC-20) |
| ENM-03, 04 | Jauría del timbre, pájaros de cobre | Fauna adaptada | `APR` (DEC-20) |
| ENM-05, 06 | Musgo filtro, polillas de archivo | Continuidad biológica | `APR` (DEC-20) |
| ENM-07, 08 | Los del peaje, la cuadrilla del turno | Supervivientes hostiles | `APR` (DEC-20) |

ART-ENM-01 propone además doce figuras sin ID, en otras familias ([INC-05](12-inconsistencias.md)).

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
| COM-03 | Medidor de campo (Sintonía) | `APR` |
| OBJ-07, 08 | Folio de guardia, Receptor de manivela | Conservados `APR`; uso `PRP` |
| OBJ-01 | Radio portátil | Pendiente |
| OBJ-02 | Credencial del último búnker | `PRV`, en el juego |
| OBJ-03, 04 | Suministros etiquetados, huellas de facciones | `PRP`; dirección visual `APR` (ART-D12) |
| OBJ-05, 06 | Terminal académica, credencial profesional | Pendientes |
| DOC-01 | Documentos D01 a D03 | `PRV`, en el juego |
| DOC-04 | Certificado académico | Historia `APR`; arte pendiente |

## Lugares

`catalogo.json` no tiene categoría de lugares; esta es su lista.

| Lugar | Dónde | Estado |
|---|---|---|
| Exterior (mapa de Chanty) | — | `APR` |
| Almacén | Noroeste | En el juego |
| Laboratorio | Este | En el juego |
| Contención | Suroeste | En el juego |
| Estación central SIA | Epílogo | En el juego, como pantalla |
| Central hidroeléctrica | Noreste | Capítulo 2, `PRP` |
| Planta AGUA-01 y subestación | Capítulo 2 | `PRP` |
| El subsuelo | Bajo la central | `RSV` |
| La Terraza, Depósito Seco, Taller del Puente, Antena Madre | Asentamientos | `PRP` (DEC-23) |

## Resto

Comunicaciones (`COM`), propaganda (`PRO`), secuencias (`SEC`), sonido (`SON`) y pistas ambientales (`AMB`): en [catalogo.json][cat].

[cat]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/data/narrativa/catalogo.json
[arch]: https://github.com/popperbin/seriusgamemanisha/blob/9eabe16/docs/referencias-visuales/art-nar-01/archivos.json
