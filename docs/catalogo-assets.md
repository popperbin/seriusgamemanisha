# MATNICHAN — Catálogo de activos y referencias

Une el catálogo inicial preparado con ChatGPT ([PR #3](https://github.com/popperbin/seriusgamemanisha/pull/3), versión de la rama `arte/art-001-blender`) con la [biblioteca de referencias](referencias-visuales/REFERENCIAS_ART_COR_02.md). Se conservan sus IDs, prioridades, rutas y responsables.

Estados: PENDIENTE → CONCEPTO → APROBADO (Mateo) → EXPORTADO → INTEGRADO (captura/prueba de Chanty o Nicolain). PROVISIONAL significa útil para el MVP pero no aprobado como arte final. Prioridades: P0 = necesaria para el recorrido mínimo (puede ser provisional); P1 = refuerzo artístico del MVP; P2 = desarrollo posterior.

## Jerarquía de referencias (decisión de Mateo, ART-COR-03)

| Clave | Referencia | Se usa para |
|---|---|---|
| **T** | Akira Toriyama | Personajes, criaturas, maquinaria y tecnología |
| **CT** | Chrono Trigger | Escenarios, mosaicos, perspectiva 3/4, pixel art, proporciones y animación |
| **MG** | Metal Gear | Tono militar e industrial: instalaciones, compuertas, señalización, equipo e interfaz |

Son material de estudio: ningún píxel, personaje o diseño ajeno entra en el repositorio, Vercel o el APK.

## Activos

| ID | P | Activo | Ruta destino | Creativo / integra | Ref. | Estado |
|---|---|---|---|---|---|---|
| ART-001 | P0 | Búnker de abastecimiento | assets/environments/almacen_bg_v01.png | Mateo / Nicolain | CT, MG | CONCEPTO: calibración 3/4 [ART-COR-03](referencias-visuales/art-cor-03/README.md) (`assets/cor03/`). Respaldos: [ART-COR-02](referencias-visuales/art-cor-02/README.md) y [referencia 3D](https://github.com/popperbin/seriusgamemanisha/blob/arte/art-001-blender/docs/referencias-visuales/art-001/README.md) |
| ART-002 | P0 | Mapa exterior, tres instalaciones | `assets/art_prod_01/exterior.png`, `atlas_montana.png`, `puente.png`, `instalacion_*.png` | Codex Astra / Chanty | CT, Octopath · AB-02/04 | Exportado y probado en muestra |
| ART-003 | P0 | Laboratorio | `assets/art_prod_01/laboratorio.png`, `modulos_industriales.png`, `vapor.png` | Codex Astra / Nicolain | CT, MG · AB-01/04/05/06 | Exportado y probado en muestra |
| ART-004 | P0 | Contención | `assets/art_prod_01/contencion.png`, `compuerta_03.png`, `mascara_luz.png` | Codex Astra / Nicolain | CT, MG · AB-01/04 y ART-COR-03 | Exportado y probado en muestra |
| ART-005 | P1 | Marca MATNICHAN y título Última Señal | assets/branding/matnichan/ | Mateo / Chanty | — | Pendiente |
| ART-006 | P1 | SIA: símbolo, logotipo y monocroma | assets/branding/sia/ | Mateo / ambos | MG | CONCEPTO: emblema de tres nodos en tres tamaños (`assets/cor02/sia_emblema_*`) |
| ART-007 | P2 | UTOPIA: símbolo y logotipo | assets/branding/utopia/ | Mateo / ambos | — | Pendiente |
| ART-008 | P1 | Cartógrafo de señales | `assets/art_char_01/p1/` | Codex Astra / Mateo | T, CT, MG | Concepto A aprobado en el issue 13. [Tres pruebas estáticas para elegir escala](referencias-visuales/art-char-01/p1/README.md). |
| ART-009 | P1 | Criatura de Contención | assets/characters/ | Mateo / Nicolain | T | CONCEPTO: mutante rediseñado, reposo y amenaza. El anterior queda como respaldo |
| ART-010 | P0 | 6 motivos de parejas + reverso | assets/minigames/ | Mateo / Nicolain | T | Pendiente |
| ART-011 | P0 | Rompecabezas de seis piezas | assets/minigames/ | Mateo / Nicolain | CT | Pendiente |
| ART-012 | P0 | Dados y estados de combate | assets/minigames/ | Mateo / Nicolain | CT | Pendiente |
| ART-013 | P0 | Iconos de agua, comida, salud, energía; botones | assets/ui/ | Mateo / Chanty | MG, CT | Pendiente |
| ART-014 | P0 | Icono de radio con estados | assets/ui/ | Mateo / Chanty | MG | Pendiente (hay un boceto del indicador en ART-COR-03) |
| ART-015 | P1 | Cajas, terminal SIA, válvulas, lámpara, raciones | assets/props/ | Mateo / ambos | T, MG | CONCEPTO: terminal, recicladora de agua, cajas, bidones y lámpara. [Piezas 3D](https://github.com/popperbin/seriusgamemanisha/blob/arte/art-001-blender/docs/referencias-visuales/biblioteca-industrial/README.md) como respaldo |
| ART-016 | P1 | Carteles P08/P09/P10 y P02/P03 | assets/propaganda/ | Mateo / ambos | MG | Pendiente (hay cartel de sector y cartel con el lema P13) |
| ART-017 | P2 | Carteles UTOPIA | assets/propaganda/ | Mateo / ambos | MG | Pendiente |
| ART-018 | P1 | Audio: radio, ambiente, interfaz | assets/audio/ | Mateo / ambos | MG | Pendiente |
| ART-019 | P2 | Estación final SIA | assets/environments/ | Mateo / Chanty | CT, MG | Pendiente; un final de texto basta para el MVP |
| ART-020 | P1 | Menú y composición de título | assets/ui/ | Mateo / Chanty | MG | Pendiente |

Prioridad P0 no implica arte indispensable antes de programar: cuadrados, texto y controles base siguen siendo válidos para demostrar funcionalidad.

## Flujo

Concepto de Mateo → recursos modulares, sprites, animaciones y escena de Godot (Claude) → aprobación de Mateo → integración.

## Ficha al producir cada activo

- ID / versión / estado:
- Brief y referencia aprobada:
- Autor o herramienta; fecha; fuente o prompt; licencia:
- Fuente editable:
- Ruta, formato, resolución, transparencia, pivote, escala:
- Escena de uso y responsable de integración:
- Aprobación de Mateo, fecha:
- Prueba en el juego (captura, resolución, incidencias) y commit:

Convención: snake_case, ASCII sin espacios. No cambiar rutas ya usadas sin coordinar. No guardar tokens ni claves en archivos de procedencia.
