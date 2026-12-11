# DIR-02 · Homologación de la identidad artística de MATNICHAN

**Estado: borrador v0.2, tras la revisión de dirección** · complementa a DIR-01 hasta la aprobación visual definitiva · Responsable: Claude · Dirección creativa: Mateo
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
| [10 · Revisión de UI-REV-02](10-revision-ui-rev-02.md) | 4 | 18 hallazgos de coherencia, jerarquía y UX sobre el PR #41 |
| [11 · Comparativa de retratos, iconos y paletas](11-comparativa-retratos-iconos-paletas.md) | 4 | Material de decisión para P-03, P-05 y P-16 |
| [evidencia/](evidencia/) | 1, 4 | Comparaciones visuales (concepto ↔ recurso, sprite de combate del Confinado, retratos, iconos, paletas) |

## Revisión de dirección (v0.2): qué cambió

1. **Tres niveles de aprobación** ([02 §0.1](02-sistema-visual.md#01-niveles-de-aprobación)): concepto (C), funcional histórico (F) y artístico definitivo (D). Ninguna pieza tiene D todavía.
2. **Cartógrafo y Confinado: homologación no resuelta.** La v0.1 los daba por fieles; esa conclusión se retira.
3. **Referencia obligatoria del Confinado:** el sprite de combate de la mitad inferior de la lámina `0d93324`. El sprite de la candidata no la cumple (postura, cabeza con mechones, lona, brazo, pantalón) y se construyó con polígonos por script.
4. **Producción directa con ImageGen u otras herramientas generativas: permitida** si supera los criterios de aceptación. **Reconstrucción procedimental con polígonos: prohibida** ([02 §7](02-sistema-visual.md#7-criterios-de-producción-con-herramientas-generativas)).
5. **UI-REV-02 (#41) revisado:** 18 hallazgos (9 Mayores, 9 Menores).
6. **Paletas de facción corregidas:** la propuesta v0.1 fallaba la separación de color (cobre de Restauradores a ΔE 1,1 del Confinado).

## Hallazgos que se mantienen

- ART-REV-01 rehízo los personajes a otra escala (Cartógrafo 48×80; Confinado en celdas de 192×132) y perdió la identidad de píxel.
- Los retratos de Sintonía son pinturas reducidas a 64×64 (≈2 700 colores), no píxel nativo. Están aprobados como se entregaron; se plantea P-03.
- Los fondos isométricos descartados (`assets/fondos/sala_*.png`) siguen referenciados por escenas.
- No existe paleta de facción decidida: las de este paquete son propuestas.
- «Ingeniero» (PER-01) y «Cartógrafo A» (diseño) son el mismo personaje según el catálogo; se usa «Ingeniero (diseño Cartógrafo A)».

## Comunicación con Astra y Antigravity

El PR en borrador es el canal de coordinación. Cada contrato (03–06) termina con una sección **Entregable y criterio de aceptación** que cada agente puede confirmar o disputar con un comentario en el PR. Las dependencias entre ambos (tiempos de animación ↔ marcas de audio) están en el [contrato 06](06-contrato-animacion-audiovisual.md).

## Versionado

| Versión | Estado | Cambio |
|---|---|---|
| 0.1 | Borrador | Fases 1–3 completas; lista de comprobación de la Fase 4 |
| 0.2 | Borrador | Revisión de dirección: niveles C/F/D, Confinado con referencia obligatoria, política de generación, UI-REV-02 revisado, comparativa de retratos/iconos/paletas, paletas de facción corregidas |
| 1.0 | — | Se emite **solo** tras la aprobación expresa de Mateo; consolida el manual artístico versionado (Fase 4) |
