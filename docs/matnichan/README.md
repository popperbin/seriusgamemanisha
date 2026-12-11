# MATNICHAN · Documentación maestra

> **Entrega académica del 11-dic:** el paquete vigente, que describe el juego v0.2 (`cf9ffb7`), está en [`docs/entrega`](../entrega/README.md).

**v1.1 en borrador** · DIR-01 · corte: 10 de diciembre de 2026 · Consolida: Claude · Aprueba: Mateo.

MATNICHAN es el videojuego *Última Señal* y el universo que puede crecer a partir de él. Esta carpeta dice **qué está decidido, dónde vive cada cosa y qué falta**. No repite los documentos que ya existen: los enlaza.

## Índice

| # | Documento | Responde | Responsable |
|---|---|---|---|
| 01 | [Visión](01-vision.md) | Qué es MATNICHAN y hacia dónde va | Mateo |
| 02 | [Biblia narrativa y canon](02-canon.md) | Qué es verdad en el mundo | Mateo |
| 03 | [Diseño del juego (GDD)](03-gdd.md) | Cómo se juega | Nicolain y Chanty |
| 04 | [Dirección artística](04-arte.md) | Cómo se ve | Astra |
| 05 | [Audio](05-audio.md) | Cómo suena | Antigravity |
| 06 | [Diseño técnico](06-tecnico.md) | Cómo está construido | Chanty y Nicolain |
| 07 | [Catálogo](07-catalogo.md) | Personajes, criaturas, facciones, objetos y lugares | Mateo |
| 08 | [**Registro de decisiones y trazabilidad**](08-decisiones.md) | Qué se decidió, quién, cuándo y dónde se aplica | Claude mantiene; Mateo decide |
| 09 | [Hoja de ruta](09-hoja-de-ruta.md) | Qué sigue | Equipo |
| 10 | [Responsabilidades y contratos](10-equipo.md) | Quién hace qué y cómo se entrega | Equipo |
| 11 | [Procedencia, licencias y derechos](11-derechos.md) | Qué podemos publicar | Equipo |
| 12 | [Informe de inconsistencias](12-inconsistencias.md) | Qué se contradice o quedó viejo | Claude |
| 13 | [**Aprobaciones pendientes**](13-pendientes.md) | Qué espera respuesta | Mateo y equipo |

Para decidir: empieza por [13](13-pendientes.md). Para producir: tu documento de área y [10](10-equipo.md).

## Una sola fuente de verdad

1. **El estado de una decisión** (aprobada, propuesta…) se lee en [08](08-decisiones.md). Si otro documento dice algo distinto, manda 08.
2. **El contenido** vive en su documento de origen, enlazado desde cada página. Se corrige allí, no se copia aquí.
3. **Una aprobación nueva de Mateo** se anota en 08 con su enlace de evidencia; después se actualiza el documento de origen.
4. **Nada se vuelve canon por estar en esta carpeta.** Consolidar no es aprobar.

## Estados

| Código | Estado | Significa |
|---|---|---|
| `APR` | Aprobado | Mateo lo decidió y hay evidencia. No se reabre sin su autorización |
| `PRV` | Provisional | Se está usando; falta la confirmación final |
| `PRP` | Propuesto | Escrito o dibujado; todavía no se usa |
| `DES` | Descartado | No se produce. Se conserva como historial |
| `RSV` | Reservado | Misterio o material guardado a propósito para después |
| `VT` | Pendiente de validación técnica | Falta probarlo o verificarlo |

## Dónde está el trabajo

Casi nada está fusionado: `develop` solo tiene los documentos iniciales. Los enlaces de esta carpeta apuntan a un commit exacto, así que no se rompen aunque la rama avance.

| Frente | PR | Rama | Commit citado | Estado |
|---|---|---|---|---|
| Candidata académica (juego) | [#15](https://github.com/popperbin/seriusgamemanisha/pull/15) | `integracion/astra-mvp-01` | `8522b19` (juego: `9341d79`) | Borrador. **No se toca** |
| Despliegue web | [#18](https://github.com/popperbin/seriusgamemanisha/pull/18) | `infra/vercel-deploy` | `ff4adf2` | Abierto |
| NAR-01 narrativa | [#16](https://github.com/popperbin/seriusgamemanisha/pull/16) | `narrativa/nar-01` | `f11de3b` | En desarrollo |
| NAR-02 mundo y bestiario | [#20](https://github.com/popperbin/seriusgamemanisha/pull/20) | `narrativa/nar-02` (incluye NAR-01) | `2c661b4` | En desarrollo |
| ART-COR-03 estándar visual | [#10](https://github.com/popperbin/seriusgamemanisha/pull/10) (incluye #5, #7, #8, #9) | `arte/art-cor-03` | `192b9cb` | Aprobado, sin fusionar |
| ART-PROD-01 y ART-CHAR-01 | [#12](https://github.com/popperbin/seriusgamemanisha/pull/12) | `arte/art-prod-01` | `7a702bb` | Borrador |
| Manual artístico | [#14](https://github.com/popperbin/seriusgamemanisha/pull/14) | `docs/rescate-direccion-artistica` | `893d1b0` | Borrador |
| ART-NAR-01 biblioteca visual | [#19](https://github.com/popperbin/seriusgamemanisha/pull/19) | `arte/art-nar-01` | `9eabe16` | Borrador, con [acta de aprobación](https://github.com/popperbin/seriusgamemanisha/pull/19#issuecomment-7599923678) |
| ART-ENM-01 bestiario visual | [#22](https://github.com/popperbin/seriusgamemanisha/pull/22) | `arte/art-enm-01` | `0d93324` | Borrador, en desarrollo |
| ART-UI-01 interfaz y retratos | [#29](https://github.com/popperbin/seriusgamemanisha/pull/29) | `arte/art-ui-01` | `da8e2d9` | Aprobado, sin integrar |
| NAR-03 capítulo 2 jugable | [#33](https://github.com/popperbin/seriusgamemanisha/pull/33) | `narrativa/nar-03` (incluye NAR-02) | `5c90ff4` | Para revisión de Mateo |
| ART-ENM-02 el Confinado | [#28](https://github.com/popperbin/seriusgamemanisha/pull/28) | `arte/art-enm-02` | `0ec694d` | Aprobado, sin integrar |
| Especificación artística v1.0 | [#30](https://github.com/popperbin/seriusgamemanisha/pull/30) | `arte/dir-01-v1` | `3b543d5` | Aprobada, sin fusionar |
| AUD-01 identidad sonora | [#27](https://github.com/popperbin/seriusgamemanisha/pull/27) | `audio/aud-01` | `2b5650c` | Aprobada en parte; tema principal sin elegir |
| Mapa nuevo de Chanty | — | `PRINCIPAL` (sin historial común) | `87b99af` | Se porta en [INT-02](https://github.com/popperbin/seriusgamemanisha/issues/31); ver [INC-19](12-inconsistencias.md) |
| Mapa de Chanty | incluido en #15 | `chanty` | `e8441c8` | Aprobado como exterior |
| Minijuegos de Nicolain | incluido en #15 | `nicolain` | `44a2330` | Integrados |
| Dirección isométrica antigua | [#3](https://github.com/popperbin/seriusgamemanisha/pull/3), [#4](https://github.com/popperbin/seriusgamemanisha/pull/4) | — | — | Reemplazada por #14 |

Issues abiertos relacionados: [#6](https://github.com/popperbin/seriusgamemanisha/issues/6), [#11](https://github.com/popperbin/seriusgamemanisha/issues/11), [#13](https://github.com/popperbin/seriusgamemanisha/issues/13), [#17](https://github.com/popperbin/seriusgamemanisha/issues/17), [#21](https://github.com/popperbin/seriusgamemanisha/issues/21).

## Versiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 borrador | 2026-12-10 | Primera consolidación |
| 1.1 borrador | 2026-12-10 | Aprobaciones creativas y audiovisuales; NAR-03; entregas #27–#30 |
