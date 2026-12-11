# Versión que describe esta entrega

Todos los documentos de esta carpeta describen **una sola versión del juego**. Si cambia, se actualiza esta ficha primero.

| | Versión | Estado |
|---|---|---|
| **Vigente para la entrega** | **v0.2 · commit `99e52de`** ([PR #35](https://github.com/popperbin/seriusgamemanisha/pull/35)) | Borrador, sin fusionar. Probada el 10-dic ([evidencias](07-pruebas.md)) |
| Respaldo | v0.1 · commit `8522b19`, juego `9341d79` ([PR #15](https://github.com/popperbin/seriusgamemanisha/pull/15)) | Candidata académica anterior, intacta. No muestra los créditos de los iconos |
| En integración, **no incluida** | Revisión de arte `f48e347` ([PR #37](https://github.com/popperbin/seriusgamemanisha/pull/37)): Cartógrafo 48×80 y equipo 64×64 | Espera aprobación de Mateo. El nuevo Confinado está sin dibujar |
| En integración, **no incluida** | Rama de Nicolain `7987546`: colisiones, dado animado y segundo intento con botiquín | Pendiente de portar ([revisión en #31](https://github.com/popperbin/seriusgamemanisha/issues/31)). La regla del botiquín no está aprobada |

## Dónde está

| Qué | Dónde | Estado |
|---|---|---|
| Repositorio (público) | <https://github.com/popperbin/seriusgamemanisha> | Disponible. El juego está en la rama `integracion/int-02`, no en `main` |
| **Jugar en línea** | <https://matnichan.vercel.app> | Publicada el 10-dic, sin necesidad de cuenta. Mismos archivos que el ZIP web ([detalle](04-tecnica.md#publicar-en-vercel)) |
| Web para ejecutar en local | `MATNICHAN-v0.2-Web.zip` | En el equipo de Mateo, carpeta `MATNICHAN-entregas/INT-02-v0.2-99e52de` |
| Ejecutable Windows | `MATNICHAN-v0.2-Windows.zip` | Misma carpeta |

## Huellas SHA-256

Comprobadas el 10-dic contra los archivos locales.

| Archivo | SHA-256 |
|---|---|
| `MATNICHAN-v0.2-Windows.zip` | `2b6120e57b68d8c1ecd341ac454e6f66e710c0bdacf5ae4276ad4701fa6cffd9` |
| `MATNICHAN-v0.2-Web.zip` | `163739a32bd9e9cf10bdfa3857b0e7838ce0eb1da159eabfe4cd53534a8b664a` |

## Si Astra entrega un commit definitivo

1. Anotar el commit y las huellas en esta ficha.
2. Repetir las pruebas de [07](07-pruebas.md) y las capturas con `tools/entrega/capturar.gd`.
3. Revisar en [02](02-gdd.md) la sección de arte y en [08](08-exposicion.md) el guion de demostración.
4. Regenerar presentación y documentos: `python tools/entrega/presentacion.py` y `python tools/entrega/exportar.py`.
