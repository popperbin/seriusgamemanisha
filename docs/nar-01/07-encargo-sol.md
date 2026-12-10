# Encargo · Sol: investigación y auditoría de recursos

Independiente del encargo de Astra: se puede hacer en paralelo. Sol no produce arte ni toca el juego.

## Objetivo

Saber qué recursos ya tiene MATNICHAN, con qué derechos, y qué se puede reutilizar para la narrativa.

## Tareas

1. **Auditar lo que ya está** en las ramas de los PR #10, #12 y #15: `assets/CREDITOS.md`, `assets/parejas/CREDITOS.md`, `assets/art_prod_01/CREDITOS.md`, `scenes/levels/contencion/CREDITOS.md`, `assets/rompecabezas/CREDITOS.md`, `vfx/`, y la biblioteca ART-RES-01.
2. **Cerrar los pendientes de procedencia** que encuentre. Conocidos:
   - Fondos de Chanty: generados con IA y autorizados por Mateo para MATNICHAN; falta el nombre y la versión de la herramienta, y sus condiciones de uso.
   - Iconos de game-icons.net (CC BY 3.0): exigen atribución. Comprobar si el juego exportado la muestra.
3. **Buscar candidatos** (CC0 u OFL de preferencia) para: SON-01 a SON-03, textura de papel y cinta, dial y medidores analógicos, tipografía para documentos. Primero revisar lo que ya está en el repo (Barlow Condensed, IBM Plex Mono, sonidos CC0).
4. **Referencias de estudio**, solo como enlaces y notas: Codec de *Metal Gear Solid* (qué función cumple cada elemento), radios de taller, propaganda comercial y de planificación. Nada de ese material entra al repo ni al juego.
5. **Revisar colisiones de nombres**: SIA, UTOPIA, Sintonía, Ración 24, AGUA-01, Vitalis.

## Entrega

`docs/nar-01/inventario-recursos.md`, una fila por recurso:

| Recurso | Dónde está / URL | Autor | Licencia | Obligaciones | Veredicto (usar · solo referencia · descartar · falta dato) | ID del catálogo |
|---|---|---|---|---|---|---|

Más una lista corta de huecos sin candidato. PR propio hacia `develop`.

## Terminado cuando

Cada recurso del juego tiene licencia o aparece marcado como «falta dato», y cada ID `SON-*` tiene al menos un candidato o consta como hueco.
