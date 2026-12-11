# Versión que describe esta entrega

Todos los documentos de esta carpeta describen **una sola versión del juego**. Si cambia, se actualiza esta ficha primero.

> **Actualización INT-04 (11-dic-2026).** La candidata pasa a ser la **integración definitiva**: el juego jugable de Nicolain (`main`, `037e0f1`) con la línea académica (`cf9ffb7`, PR #41–#45 y este cierre, PR #38). Rama `mateo2/gallant-bardeen-tk6bci`; el SHA exacto, los paquetes Web y Windows, sus SHA-256 y la preview de Vercel figuran en la PR consolidada. Informe completo: [docs/int-04](../int-04/README.md). Mientras Mateo no apruebe la candidata, <https://matnichan.vercel.app> sigue sirviendo v0.2 y las tablas de abajo describen la entrega anterior.

| | Versión | Estado |
|---|---|---|
| **Candidata final académica** | **v0.2 · commit `cf9ffb7`** ([PR #40](https://github.com/popperbin/seriusgamemanisha/pull/40))<br>`cf9ffb7954b79f7d210706a568ee09da5a3c292a` | Adoptada por dirección. Borrador, sin fusionar. Probada el 10-dic ([evidencias](07-pruebas.md)). **Auditoría independiente de Sol: pendiente** |
| Publicada hoy en la web | v0.2 · `99e52de` ([PR #35](https://github.com/popperbin/seriusgamemanisha/pull/35)) | Anterior. Se reemplaza cuando Sol audite y dirección autorice; queda como respaldo |
| Respaldo anterior | v0.1 · commit `8522b19`, juego `9341d79` ([PR #15](https://github.com/popperbin/seriusgamemanisha/pull/15)) | Intacta. No muestra los créditos de los iconos |
| **Excluida** de esta entrega | ART-REV-01 ([PR #37](https://github.com/popperbin/seriusgamemanisha/pull/37)) | Decisión de dirección |
| No incluida | Rama de Nicolain `7987546`: colisiones, dado animado y segundo intento con botiquín | Pendiente de portar ([revisión en #31](https://github.com/popperbin/seriusgamemanisha/issues/31)). La regla del botiquín no está aprobada |

## Qué cambió respecto de `99e52de`

| Commit | Cambio |
|---|---|
| `a850101` ([PR #39](https://github.com/popperbin/seriusgamemanisha/pull/39)) | El epílogo ya no muestra `<null>` junto al Ingeniero: si quien habla no tiene frecuencia, no se escribe |
| `cf9ffb7` ([PR #40](https://github.com/popperbin/seriusgamemanisha/pull/40)) | Integración final de Chanty: al caminar en diagonal, el personaje mira según la tecla pulsada y prioriza arriba o abajo ([comparación completa](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/docs/int-02/chanty-final.md)) |

Del juego solo cambian tres archivos: `flujo.gd`, `mapa.gd` y `character_body_2d.gd`.

## Dónde está

| Qué | Dónde | Estado |
|---|---|---|
| Repositorio (público) | <https://github.com/popperbin/seriusgamemanisha> | Disponible. La candidata está en la rama `integracion/int02-chanty`, no en `main` |
| **Jugar en línea** | <https://matnichan.vercel.app> | Pública, sin cuenta. **Todavía sirve la versión anterior**; la actualización está [preparada sin publicar](04-tecnica.md#publicar-en-vercel) |
| Web para ejecutar en local | `MATNICHAN-Web-cf9ffb7.zip` | En el equipo de Mateo, carpeta `seriusgamemanisha/revision-privada-issue-13/INT02-Chanty` |
| Ejecutable Windows | `MATNICHAN-Windows-cf9ffb7.zip` (contiene `MATNICHAN.exe`) | Misma carpeta |

## Huellas SHA-256

Publicadas por Astra en el [PR #38](https://github.com/popperbin/seriusgamemanisha/pull/38) y comprobadas el 10-dic contra los archivos locales, incluida la integridad de los ZIP.

| Candidata final `cf9ffb7` | SHA-256 |
|---|---|
| `MATNICHAN-Windows-cf9ffb7.zip` | `04ebb8c8456f7bc77ec57f6387319ffe158b51f6aa8b09d8dc1e5b5bb9b05dfc` |
| `MATNICHAN-Web-cf9ffb7.zip` | `36e16a4b01872412b480624c455584b23959fc461bb61a90474efeadc7e28ab7` |

| Versión anterior `99e52de` (respaldo) | SHA-256 |
|---|---|
| `MATNICHAN-v0.2-Windows.zip` | `2b6120e57b68d8c1ecd341ac454e6f66e710c0bdacf5ae4276ad4701fa6cffd9` |
| `MATNICHAN-v0.2-Web.zip` | `163739a32bd9e9cf10bdfa3857b0e7838ce0eb1da159eabfe4cd53534a8b664a` |
