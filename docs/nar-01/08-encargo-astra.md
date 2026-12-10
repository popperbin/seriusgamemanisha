# Encargo · Astra: arte original y sistema Sintonía

Independiente del encargo de Sol. **Se hace en dos fases; la segunda solo empieza con el visto bueno de Mateo.**

Lectura: [biblia](01-biblia.md), [ruta](02-ruta.md), [Sintonía](03-codec.md), [biblioteca](05-biblioteca.md).

## Fase 1 · Muestra

1. **Diseño técnico** (una página): cómo se carga `data/narrativa/mensajes.json`, dónde vive el estado leído/sin leer y qué cambia en `scripts/flujo.gd`.
2. **Una pantalla Sintonía funcionando en Godot** con R01 (automático, SIA) y E01 (conversación con el Cartógrafo).
3. **Retrato del Cartógrafo**, expresión neutra, 64×64, fiel al concepto A aprobado.
4. **Emblema SIA** (partiendo del concepto de tres nodos) y **un cartel**, P08.

Publicar capturas a 1280×720 en un PR en borrador y esperar a Mateo.

## Fase 2 · Producción (tras aprobación)

Resto de expresiones y marcos (PER-01 a PER-04), carteles PRO-01 y PRO-02, icono de radio (OBJ-01), registro con documentos guardados y sonido.

## Restricciones técnicas

- Godot 4.7.2, GL Compatibility, 1280×720, filtro Nearest, pixel art según ART-COR-03.
- Partir de la integración (PR #15 en `9341d79` o posterior, o `develop` si ya está fusionado).
- El protagonista se rotula «Ingeniero» hasta que Mateo defina su nombre.
- No tocar `Estado`, el contrato `terminado(resultado)` de los minijuegos ni los PNG del mapa de Chanty.
- Respetar las reglas de interrupción de Sintonía.
- Comprobar que los `.json` entran en las exportaciones Web y Windows (si no, añadir `data/*.json` a `include_filter`).
- Todo original o con licencia registrada. Nada de Metal Gear: ni interfaz, ni retratos, ni tonos.

## Terminado cuando (fase 2)

- `tests/p0_integracion.tscn` pasa.
- Se gana ignorando toda la narrativa y también leyéndola toda; ningún mensaje aparece durante un minijuego; el contador baja al leer; reiniciar limpia el registro.
- Cambiar un texto en el JSON cambia el juego sin tocar código.
- `python tools/validar_narrativa.py` sin errores.
