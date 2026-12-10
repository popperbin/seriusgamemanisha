# MATNICHAN — Catálogo inicial de activos

Inventario de producción, no de archivos ya existentes. Las rutas son objetivos propuestos; a esta revisión solo se han creado directorios, guías y briefs, sin imágenes, modelos ni audio finales. Mantenerlo actualizado mediante PR.

Estados: PENDIENTE → CONCEPTO → APROBADO (Mateo) → EXPORTADO → INTEGRADO (captura/prueba de Chanty o Nicolain). PROVISIONAL significa útil para el MVP pero no aprobado como arte final. Registrar cambios y origen/licencia. Prioridades: P0 = necesaria para recorrido mínimo (puede ser provisional); P1 = refuerzo artístico del MVP si hay tiempo; P2 = desarrollo posterior.

| ID | Prioridad | Activo / salida sugerida | Ruta destino | Responsable creativo / integración | Estado |
|---|---|---|---|---|---|
| ART-001 | P0 | Búnker de abastecimiento, fondo PNG; capas opcionales | assets/environments/almacen_bg_v01.png | Mateo / Nicolain | CONCEPTO: referencia v02 en [art-001](referencias-visuales/art-001/README.md) (v01 = bloqueo técnico); pendiente de aprobación de Mateo ([decisiones](referencias-visuales/art-001/decisiones.md)) |
| ART-002 | P0 | Mapa exterior, fondo PNG con tres instalaciones identificables | assets/environments/mapa_bg_v01.png | Mateo / Chanty | Pendiente |
| ART-003 | P0 | Laboratorio, fondo PNG | assets/environments/laboratorio_bg_v01.png | Mateo / Nicolain | Pendiente |
| ART-004 | P0 | Contención, fondo PNG | assets/environments/contencion_bg_v01.png | Mateo / Nicolain | Pendiente |
| ART-005 | P1 | Marca MATNICHAN y título Última Señal, SVG + PNG | assets/branding/matnichan/ | Mateo / Chanty | Pendiente |
| ART-006 | P1 | SIA, símbolo, logotipo y variante monocroma | assets/branding/sia/ | Mateo / ambos | Pendiente |
| ART-007 | P2 | UTOPIA, símbolo y logotipo | assets/branding/utopia/ | Mateo / ambos | Pendiente |
| ART-008 | P1 | Ingeniero, concepto y sprite neutral/idle si procede | assets/characters/ | Mateo / integrador a acordar | Pendiente |
| ART-009 | P1 | Criatura de Contención, retrato/sprite estático | assets/characters/ | Mateo / Nicolain | Pendiente |
| ART-010 | P0 | 6 motivos de parejas + reverso; 12 cartas instanciadas | assets/minigames/ | Mateo / Nicolain | Pendiente |
| ART-011 | P0 | Imagen de rompecabezas dividida en seis piezas coherentes | assets/minigames/ | Mateo / Nicolain | Pendiente |
| ART-012 | P0 | Dados, caras 1–6 y estados de combate | assets/minigames/ | Mateo / Nicolain | Pendiente |
| ART-013 | P0 | Iconos de agua, comida, salud, energía; botones y estados | assets/ui/ | Mateo / Chanty | Pendiente |
| ART-014 | P0 | Icono radio con estados y contador, registro y emisor | assets/ui/ | Mateo / Chanty | Pendiente |
| ART-015 | P1 | Cajas, terminal SIA, válvulas, lámpara y raciones aisladas | assets/props/ | Mateo / ambos | CONCEPTO: [biblioteca industrial v01](referencias-visuales/biblioteca-industrial/README.md) (piezas 3D en Blender; sprites aislados pendientes) |
| ART-016 | P1 | Carteles P08/P09/P10 y P02/P03 según escenario | assets/propaganda/ | Mateo / ambos | Pendiente |
| ART-017 | P2 | Carteles UTOPIA / referencias al otro bloque | assets/propaganda/ | Mateo / ambos | Pendiente |
| ART-018 | P1 | Estática de radio, ambiente industrial y efectos de interfaz | assets/audio/ | Mateo / ambos | Pendiente |
| ART-019 | P2 | Estación final SIA, fondo PNG | assets/environments/ | Mateo / Chanty | Pendiente; final de texto suficiente para MVP |
| ART-020 | P1 | Menú y composición de título | assets/ui/ | Mateo / Chanty | Pendiente |

Prioridad P0 no implica una tarea artística indispensable antes de programar: cuadrados, texto y controles base siguen siendo válidos para demostrar funcionalidad. No animar personaje ni criatura para el MVP si no está en el alcance.

## Ficha al producir cada activo

- ID / versión / estado:
- Brief y referencia aprobada:
- Autor o herramienta; fecha; fuente o prompt; licencia/condiciones de uso:
- Fuente editable / enlace:
- Ruta de exportación, formato, resolución, transparencia, pivote, escala:
- Escena/uso previsto y responsable de integración:
- Aprobación visual de Mateo, fecha:
- Prueba in-game (captura/enlace, resolución, incidencias) y commit:

Convención: snake_case, ASCII sin espacios, nombre estable para importaciones acordadas; versiones en catálogo y Git. Si se usa sufijo v01 durante exploración, acordar nombre de producción antes de referenciarlo desde una escena. No cambiar rutas usadas sin coordinación. No guardar tokens ni claves de servicios en archivos de procedencia.

Siguiente paso: [ART-001](referencias-visuales/art-001-abastecimiento.md). Ver [manual](direccion-artistica.md) para proyección y paletas.
