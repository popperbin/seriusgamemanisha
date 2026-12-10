# Propuesta de integración de los PR acumulados

10 de diciembre de 2026. Es una propuesta: no se ha fusionado ni cerrado nada.

## Situación

Las ramas de arte están encadenadas. El PR de ART-COR-03 (`arte/art-cor-03`) ya contiene todo esto:

| PR | Qué aporta | ¿Incluido en ART-COR-03? |
|---|---|---|
| #5 | Efectos pixel art (`vfx/`) | Sí |
| #7 | Audio y recursos CC0, fondos, escaparate y el trabajo de Nicolain (parejas, rompecabezas) | Sí |
| #8 | Muestra ART-COR-01 | Sí |
| #9 | ART-COR-02 y correcciones de la auditoría | Sí |
| #3 | Manual artístico steampunk, catálogo inicial | No |
| #4 | Estándar isométrico y piezas 3D de Blender (va sobre #3) | No |

Comprobado en `arte/art-cor-03`: las 5 escenas de `scenes/` arrancan sin errores. Al sumar #3 o #4 hay un solo conflicto, `docs/catalogo-assets.md`.

## Pasos, solo después de la revisión visual

1. **Fusionar únicamente el PR de ART-COR-03 en `develop`**, con *Create a merge commit* (no *squash* ni *rebase*). Entran #5, #7, #8 y #9 de una vez, y GitHub debería marcarlos como fusionados. Con *squash* quedarían abiertos y se duplicaría el trabajo.
2. **No fusionar #3 ni #4 tal como están:** declaran la vista isométrica, que Mateo reemplazó por la 3/4 con mosaicos. Rescatar en un PR pequeño:
   - `docs/direccion-artistica.md` (contiene la paleta vigente), cambiando la perspectiva a 3/4;
   - la redacción steampunk y brutalista de `lore.md`, `marcas.md` y `diseno.md`, con el mismo cambio;
   - `docs/.gdignore` y `tools/.gdignore`, para que Godot deje de importar la documentación.
3. **Cerrar #3 y #4 sin borrar sus ramas.** Los archivos de Blender y los renders (unos 12 MB) quedan ahí como respaldo y el catálogo ya los enlaza.

Si la revisión rechaza ART-COR-03 pero hace falta lo demás para la entrega, se puede fusionar #7 solo (incluye #5 y el trabajo de Nicolain).

## Recursos

| Recurso | Lo usa | Decisión propuesta |
|---|---|---|
| `assets/parejas/`, `assets/rompecabezas/` | El juego | Conservar |
| `assets/audio/`, `assets/ui/`, `assets/sprites/`, `vfx/` | Escaparate; listos para integrar | Conservar |
| `assets/cor03/` | Calibración vigente | Conservar; base del arte si se aprueba |
| `assets/cor02/` | Calibración anterior | Respaldo. Ojo: `cor03.py` importa funciones y el emblema de `cor02.py` |
| `assets/fondos/`, `escaparate/escaparate.*` | Escaparate | Respaldo para la entrega académica |
| `assets/muestra_3_4/` | Nada | Borrar después de la entrega (queda en el historial) |

Después de la entrega: mover lo común de `cor02.py` a un módulo propio, llevar el emblema SIA a `assets/branding/sia/` cuando se apruebe y retirar los generadores sin uso.

## Reglas para no duplicar

- **Un solo catálogo:** `docs/catalogo-assets.md`. Cada recurso nuevo se anota bajo su ID `ART-0xx`.
- **Biblioteca de Codex:** en `docs/referencias-visuales/biblioteca-codex/`, en rama propia salida de `arte/art-cor-03` (o de `develop` ya fusionado). Cada recurso con fuente y licencia; el material protegido va solo como enlace.
- **Una sola versión activa por sala.** Las anteriores son respaldo y no se editan.
- **Nada se borra antes de la entrega** del 11 de diciembre.

## Aviso para la entrega

`project.godot` no define escena principal en ninguna rama (`main`, `develop`, `chanty`, `nicolain`). Sin ella el juego no arranca al ejecutarlo ni al exportarlo. Corresponde a la integración (Chanty); desde arte no se ha modificado.
