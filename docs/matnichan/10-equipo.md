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

| Encargo | Estado |
|---|---|
| Especificación v1.0 ([#24](https://github.com/popperbin/seriusgamemanisha/issues/24)), el Confinado, interfaz y retratos | Entregado y aprobado ([#28](https://github.com/popperbin/seriusgamemanisha/pull/28), [#29](https://github.com/popperbin/seriusgamemanisha/pull/29), [#30](https://github.com/popperbin/seriusgamemanisha/pull/30)) |
| INT-02: candidata v0.2 integrada ([#31](https://github.com/popperbin/seriusgamemanisha/issues/31)) | **Prioridad actual** |
| Coherencia visual del capítulo 2 y escena de muestra ([#34](https://github.com/popperbin/seriusgamemanisha/issues/34)) | Después de INT-02 |

### Antigravity

AUD-01 entregada ([#27](https://github.com/popperbin/seriusgamemanisha/pull/27)). En curso: [AUD-02](https://github.com/popperbin/seriusgamemanisha/issues/32). Contexto narrativo en [05](05-audio.md#primera-entrega-pedida).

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
