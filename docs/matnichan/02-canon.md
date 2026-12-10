# Biblia narrativa y canon

Responsable: Mateo. Esta página dice dónde está cada cosa; no reescribe el canon.

## Orden de autoridad

1. Una decisión de Mateo registrada en [08](08-decisiones.md).
2. [Biblia consolidada][biblia] (NAR-01, *en desarrollo*): canon aprobado, provisional y abierto, reglas de escritura y las cuatro capas de verdad.
3. [lore.md](../lore.md), [narrativa.md](../narrativa.md) y [marcas.md](../marcas.md): textos base del 9-dic. Todavía no recogen las decisiones del 10-dic.

## Dónde está cada tema

| Tema | Fuente | Estado de la fuente |
|---|---|---|
| Historia del mundo, SIA y UTOPIA | [lore.md](../lore.md) | En `develop` |
| Guion mínimo y reglas de la radio | [narrativa.md](../narrativa.md) | En `develop` |
| Propaganda y marcas | [marcas.md](../marcas.md) | En `develop` |
| Ruta de revelaciones (EV-00 a EV-42) | [NAR-01 · ruta][ruta] | PR #16 |
| Sintonía, el sistema de comunicaciones | [NAR-01 · Sintonía][codec] | PR #16 |
| Instituciones y facciones | [NAR-01 · fichas][facc] | PR #16 |
| Arco del Ingeniero | [NAR-01 · arco][arco] | PR #16 |
| Vida después del Silencio | [NAR-02 · mundo][mundo] | PR #20, `PRP` |
| Bestiario | [NAR-02 · bestiario][best] | PR #20, `PRP` |
| El confinado | [NAR-02 · expediente][cont] | PR #20 |
| Personajes secundarios y pistas | [personajes][pers] · [ambiental][amb] | PR #20, `PRP` |
| Segundo capítulo | [escena por escena][cap2] | PR #20 |
| **Todos los textos del juego** | [mensajes.json][msg] (102 mensajes; 101 `PRP`) | PR #20 |

> El juego todavía **no lee** `mensajes.json`: sus textos están escritos en `scripts/flujo.gd` ([INC-08](12-inconsistencias.md)).

## Núcleo aprobado, en seis líneas

1. La sociedad delegó su vida en **SIA** (corporativa). **UTOPIA** (planificación colectiva) era su rival.
2. La competencia acabó en guerra nuclear, desencadenada por las dos IA, y en **El Silencio**. Fue una catástrofe moral.
3. El protagonista es un **ingeniero de sistemas**, certificado por el Instituto SIA de Competencias, que aprendió de verdad después.
4. En Contención hay alguien o algo **confinado** que se adaptó para vivir. Nunca se sabe qué era.
5. La historia siguiente es **«El agua primero»**, con un quinto cable que alimenta el subsuelo.
6. El lore es sutil y se puede omitir entero.

Los misterios que nadie debe resolver: [RSV-01 a RSV-08](08-decisiones.md#misterios-reservados-no-resolver-sin-mateo).

## Validar textos

En la rama de narrativa: `python tools/validar_narrativa.py`.

[biblia]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-01/01-biblia.md
[ruta]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-01/02-ruta.md
[codec]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-01/03-codec.md
[facc]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-01/04-facciones.md
[arco]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-01/12-arco-ingeniero.md
[mundo]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/01-mundo.md
[best]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/02-bestiario.md
[cont]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/03-contencion.md
[pers]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/04-personajes.md
[amb]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/05-ambiental.md
[cap2]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/08-capitulo-2.md
[msg]: https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/data/narrativa/mensajes.json
