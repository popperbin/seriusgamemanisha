# DIR-02 · Homologación de la identidad artística de MATNICHAN

**Estado: borrador para revisión de Mateo** · Responsable: Claude · Dirección creativa: Mateo
Base funcional: `cf9ffb7954b79f7d210706a568ee09da5a3c292a` (candidata académica v0.2) · Rama: `diseno/dir-02-homologacion`

> Este paquete **solo contiene documentación**. No toca código, escenas jugables ni recursos de producción, no reabre el cierre académico y no fusiona ramas. El PR #37 (ART-REV-01) se conserva íntegro como biblioteca de experimentación; nada de lo que contiene se da por aprobado aquí.

## Qué es y cómo se usa

DIR-02 es la **especificación operativa** que Astra y Antigravity deben seguir para que personajes, objetos, interfaz y sonido parezcan salir del mismo juego. No sustituye a [DIR-01 v1.0](../matnichan/04-arte.md): lo recupera, lo audita contra lo que hoy hay en el juego y lo convierte en contratos de producción.

Tres reglas gobiernan todo el paquete:

1. **La imagen manda sobre el texto.** Si una referencia visual original y su descripción escrita discrepan, vale la imagen ([DIR-02 §0](02-sistema-visual.md#0-orden-de-autoridad)).
2. **No se reinterpreta ni se sustituye una decisión creativa existente.** Lo que Mateo aprobó (ver [08-decisiones](../matnichan/08-decisiones.md)) se cita, no se rediseña. Cuando algo choca con lo aprobado, se registra como pregunta para Mateo, no se resuelve aquí.
3. **No hay resoluciones definitivas nuevas sin validación visual.** Cada valor que no esté ya aprobado se marca `PRP` (propuesto) y exige una muestra a tamaño real en Godot, revisada por Mateo, antes de pasar a producción ([PRO-03](../matnichan/08-decisiones.md#proceso-y-propiedad)).

## Índice

| Doc | Fase | Contenido |
|---|---|---|
| [01 · Auditoría](01-auditoria.md) | 1 | Fuentes recuperadas, diferencias concepto ↔ juego, clasificación de recursos |
| [02 · Sistema visual maestro](02-sistema-visual.md) | 2 | Lenguaje pixel art, identidad, paletas, rejillas, tipografía, SIA/UTOPIA, criterios generativos |
| [03 · Contrato UI/UX](03-contrato-ui.md) | 3 | Componentes de interfaz |
| [04 · Contrato de personajes y sprites](04-contrato-personajes.md) | 3 | Cartógrafo/Ingeniero, Confinado, secundarios, retratos |
| [05 · Contrato de objetos e iconografía](05-contrato-objetos.md) | 3 | Utilería, inventario, iconos, señalética |
| [06 · Contrato de animación y sincronía audiovisual](06-contrato-animacion-audiovisual.md) | 3 | Animación, tiempos, marcas para audio |
| [07 · Matriz de aprobación y trazabilidad](07-matriz-trazabilidad.md) | 3 | Recurso → fuente → estado → responsable → evidencia |
| [08 · Preguntas para Mateo](08-preguntas-mateo.md) | 1–4 | Lo que requiere decisión o validación visual |
| [09 · Revisión de muestras](09-revision-muestras.md) | 4 | Lista de comprobación y registro de hallazgos para Astra y Antigravity |
| [evidencia/concepto-vs-recurso.png](evidencia/concepto-vs-recurso.png) | 1 | Comparación visual concepto aprobado ↔ recurso en la candidata |

## Hallazgos principales (resumen)

- **Los dos personajes aprobados sí están bien en la candidata.** El Cartógrafo A (24×40) y el Confinado B (56×66) conservan la silueta, la paleta y los rasgos de sus láminas. El problema de ART-REV-01 no fue que los originales estuvieran mal, sino que se **rehicieron a otra escala** (Cartógrafo 48×80; Confinado en celdas de 192×132) y perdieron la identidad de píxel.
- **Los retratos de Sintonía no son pixel art nativo.** Son los maestros pintados reducidos a 64×64 (≈2 700 colores, sin paleta fija). Fueron aprobados como entregados, pero son el recurso que más se aleja del lenguaje de los sprites. Se plantea a Mateo, no se corrige ([P-03](08-preguntas-mateo.md)).
- **Quedan recursos con estilo rechazado en el juego.** Los fondos isométricos `sala_laboratorio.png` y `sala_contencion.png` (ART-D02 `DES`, INC-11) siguen referenciados por escenas. El resto de la mezcla de lenguajes (iconos blancos de game-icons.net, objetos pintados de 160 px, fondo del almacén a 1280×720 con luz) está clasificado como provisional.
- **No existe paleta por facción.** Las láminas de facciones son dibujos a línea; las marcas son monocromas (#262C29). Las paletas de facción de este paquete son propuestas.
- **Hay ambigüedad de nombres a confirmar:** «Ingeniero» (PER-01, rótulo del jugador) y «Cartógrafo A» (diseño visual) son el mismo personaje según el catálogo; los documentos nuevos usan «Ingeniero (diseño Cartógrafo A)».

## Comunicación con Astra y Antigravity

El PR en borrador es el canal de coordinación. Cada contrato (03–06) termina con una sección **Entregable y criterio de aceptación** que cada agente puede confirmar o disputar con un comentario en el PR. Las dependencias entre ambos (tiempos de animación ↔ marcas de audio) están en el [contrato 06](06-contrato-animacion-audiovisual.md).

## Versionado

| Versión | Estado | Cambio |
|---|---|---|
| 0.1 | Borrador | Fases 1–3 completas; Fase 4 con lista de comprobación lista y sin muestras que revisar todavía |
| 1.0 | — | Se emite **solo** tras la aprobación expresa de Mateo; consolida el manual artístico versionado (Fase 4) |
