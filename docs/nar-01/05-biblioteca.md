# Biblioteca narrativa

Dos archivos JSON. Se editan con cualquier editor de texto (o desde la web de GitHub), sin abrir Godot ni tocar código, y Git guarda cada cambio.

| Archivo | Contiene |
|---|---|
| [`data/narrativa/mensajes.json`](../../data/narrativa/mensajes.json) | **Lo que se lee**: radio, documentos, diálogos, carteles, y los nombres y frecuencias de los emisores |
| [`data/narrativa/catalogo.json`](../../data/narrativa/catalogo.json) | **Lo que hay que producir**: personajes, instituciones, comunicaciones, propaganda, documentos, objetos, secuencias y sonido |

> **Hoy el juego todavía no lee estos archivos**: los textos siguen escritos dentro de `scripts/flujo.gd`. Conectarlos es parte del [encargo de Astra](08-encargo-astra.md).

## Cambiar un texto

Buscar el `id` y editar `texto`:

```json
{
	"id": "R01",
	"tipo": "automatico",
	"titulo": "Solicitud aprobada",
	"evento": "EV-04",
	"condicion": "tras:almacen",
	"mvp": true,
	"nivel": 1,
	"estado": "propuesto",
	"lineas": [{"quien": "sia", "texto": "Su solicitud de alimentos ha sido aprobada. La entrega se realizará cuando se restablezca el servicio de entregas."}]
}
```

- Aprobar un texto: cambiar `estado` a `aprobado`.
- `quien` debe existir en `emisores`. `tipo` y `condicion`: ver [Sintonía](03-codec.md). `evento` y `nivel`: ver [la ruta](02-ruta.md).
- Una conversación es una lista con varias `lineas`.

## Ficha de un recurso

`id`, `categoria`, `nombre`, `descripcion`, `proposito`, `referencias`, `requisitos`, `prioridad` (P0, P1, P2), `depende_de` (otros recursos o decisiones DEC), `estado` (`pendiente` → `propuesto` → `concepto` → `aprobado`).

Prefijos: `PER` personajes · `INS` instituciones · `COM` comunicaciones · `PRO` propaganda · `DOC` documentos · `OBJ` objetos · `SEC` secuencias · `SON` sonido. Los `ART-…` son los del [catálogo de activos](https://github.com/popperbin/seriusgamemanisha/blob/arte/art-cor-03/docs/catalogo-assets.md), que sigue siendo la referencia de producción artística.

## Comprobar que no se rompió nada

```powershell
python tools/validar_narrativa.py
```

Avisa de comas rotas, ID repetidos, emisores o dependencias que no existen y de cualquier texto de nivel 4 (la verdad de autor).
