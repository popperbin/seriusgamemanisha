# Responsabilidades y contratos de colaboración

Según DIR-01: **cada responsable manda en lo operativo de su frente; la aprobación creativa final es de Mateo.**

## Quién

| Persona o agente | Frente | Decide | Escribe en |
|---|---|---|---|
| **Mateo** | Dirección creativa, historia, identidad | Canon y aprobación final | `docs/` |
| **Claude** | Consolidación y narrativa; apoyo de implementación | Nada creativo: propone y registra | `docs/matnichan/`, ramas `narrativa/*` |
| **Astra** | Arte | Estándares de producción | `assets/`, ramas `arte/*` |
| **Antigravity** | Audio y música | Identidad y producción sonora | `assets/audio/` |
| **Chanty** | Colaboración: mapa y estructura | Decisiones espaciales y técnicas del mapa | rama `chanty` |
| **Nicolain** | Colaboración: minijuegos | Reglas, balance y lógica de los juegos | rama `nicolain` |
| **Sol** | Investigación y auditoría de recursos | — | Inventario pendiente |

## Contratos

1. **Muestra antes que lote.** Nada se produce en cantidad sin la aprobación de Mateo.
2. **Rama propia y PR en borrador.** Las fusiones las hace el equipo humano.
3. **No tocar lo ajeno sin acuerdo:** lógica de minijuegos (Nicolain), mapa y sus cuatro PNG originales (Chanty).
4. **Código:** los [contratos de señales](06-tecnico.md#contratos).
5. **Textos:** se editan en `data/narrativa/` y pasan `tools/validar_narrativa.py`.
6. **Arte y audio:** cada archivo llega con autor, origen y licencia.
7. **Decisiones:** lo que Mateo apruebe se anota en [08](08-decisiones.md) con enlace.

## Solicitudes abiertas

### Astra

Pedida en [#24](https://github.com/popperbin/seriusgamemanisha/issues/24). Entregar la **especificación artística consolidada v1.0** para reemplazar las tablas de [04](04-arte.md):

- [ ] Un solo documento que una el manual v0.2 (#14), el anexo de pixel art (#10) y el acta de #19.
- [ ] Estándares: resoluciones, tamaños por tipo de recurso, pivotes, paletas, tipografías, nombres de archivo, formato de entrega y prueba en Godot.
- [ ] Corregir INC-03 e INC-04; proponer cómo resolver INC-05 (dos bestiarios) e INC-11 (fondos isométricos).
- [ ] ART-ENM-01: añadir la bandeja y las rayas, y aplicar al confinado el ajuste que no cierra su pasado (INC-02).
- [ ] Estado y alcance de ART-UI-01.
- [ ] Marcar qué está `APR`, `PRP` o `RSV`.

Entrega en rama propia con PR en borrador, sin modificar la candidata.

### Antigravity

El contexto y la primera entrega pedida están en [05](05-audio.md#primera-entrega-pedida).

### Chanty y Nicolain

Lo recuperado de sus ramas está en [03](03-gdd.md#decisiones-de-chanty-y-nicolain-recuperadas) y [06](06-tecnico.md). Falta que confirmen:

| Quién | Pregunta |
|---|---|
| Chanty | ¿Son correctos los accesos: almacén (−1008, −468), laboratorio (1080, 84), contención (−976, 484)? |
| Chanty | ¿Qué edificios o zonas deben bloquear el paso? |
| Chanty | ¿Con qué herramienta y versión se generaron los cuatro fondos? |
| Nicolain | ¿Quedan como definitivas las reglas y el balance de [03](03-gdd.md#instalaciones)? |
| Nicolain | ¿Hay resumen educativo al final de la partida o queda para después? |
| Ambos | ¿Aceptan el reparto de esta tabla? El README aún lo da como «sugerido» |
