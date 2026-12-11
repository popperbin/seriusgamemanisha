# INT-06 · Prólogo narrado, voces de radio y WASD (rama `nicolain`)

Se integran los dos commits que Nicolain subió a la rama `nicolain` el 11-dic-2026: `c78d351` («Agrega voces de radio y recursos del mapa») y `2f83796` («Integra el prólogo narrado y los controles WASD»). La fusión es un merge normal, sin reescribir historia.

## Qué entra

- **Prólogo narrado.** Tiene cuatro fragmentos con ilustración y voz, aparece entre el menú y la partida y se puede omitir con «Omitir» o **Esc**. Al usar «Probar dados» se salta.
- **Voces de radio.** R00 (emergencia) y las transmisiones del Almacén, el Laboratorio y Contención suenan al abrirlas desde la radio. La voz se corta al cerrar la transmisión.
- **Controles.** Se puede caminar con WASD o con las flechas; también con la cruceta y la palanca izquierda de un mando.
- **Recursos narrativos.** Una terminal y dos carteles de propaganda.

## Cómo se resolvieron los conflictos

| Archivo | Resolución |
|---|---|
| `scripts/radio_hud.gd`, `scripts/senal_recibida.gd` | Se conserva la radio de INT-04: catálogo de `mensajes.json`, registro consultable, transmisiones de varias líneas y estado en `Expedicion`. Se le añaden las voces de Nicolain, que se guardan por transmisión y se reproducen al abrirla. |
| `scripts/menu_principal.gd` | Se mantiene la carga síncrona tras la cortina de INT-04, que evitaba el cuelgue intermitente. Se adopta la señal `partida_solicitada(escena, probar_dados)` de Nicolain, que da paso al prólogo. |
| `scripts/character_body_2d.gd` | Se usan las acciones `mover_*` de Nicolain y se conserva `direccion_visual` de INT-04. |
| `export_presets.cfg` | La carpeta `SUPER MAPA/` (17 MB) es un mapa en curso que ninguna escena usa. Sigue en el repositorio, pero se excluye de los paquetes Web y Windows. Se vuelve a incluir quitando ese filtro cuando se conecte al juego. |

## Pruebas

Las pruebas se adaptaron sin relajar ninguna comprobación. P0 recorre los cuatro rumbos con las acciones `mover_*`. El recorrido INT-04 comprueba además que el prólogo aparece, tiene texto y se puede omitir, y que R00 y R01 reproducen su voz grabada.

## Pendiente

- Procedencia de los sprites de máquinas `SUPER MAPA/MAQUINAS/x180p_Spritesheets`: no tienen ficha de origen. No van en los paquetes mientras no se usen.
- La radio estilo códec que se había anunciado no viene en estos commits: estos traen voces y prólogo.
