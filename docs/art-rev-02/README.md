# ART-REV-02 / AV-REV-01 · Producción artística y homologación audiovisual

- **Responsable:** Antigravity
- **Dirección creativa:** Mateo
- **Base funcional:** `cf9ffb7954b79f7d210706a568ee09da5a3c292a`
- **Rama de trabajo:** `arte/art-rev-02`
- **Estado actual:** **Fases 1, 2 y auditoría AV-REV-01 (Fase 4) completadas — EN ESPERA DE APROBACIÓN DE DIRECCIÓN CREATIVA antes de iniciar Fase 3 (animaciones completas).**

> **Regla de compuerta:** No se ha modificado ninguna escena oficial, regla de combate, recurso de ejecución de `cf9ffb7`, pista de audio de `AUD-01`/`AUD-02` ni la candidata académica. La integración definitiva en escenas corresponde a Astra.

---

## Resumen de entregables en esta revisión

| Fase | Documento | Evidencias visuales y archivos | Estado |
|---|---|---|---|
| **Fase 1 · Verificación de capacidades** | [FASE1-verificacion-capacidades.md](FASE1-verificacion-capacidades.md) | [01_fase1_capacidades.png](comparativas/01_fase1_capacidades.png) · [`pruebas-fase1/`](pruebas-fase1) | Verificada con pruebas empíricas |
| **Fase 2 · Maestros artísticos** | [FASE2-maestros-y-procedencia.md](FASE2-maestros-y-procedencia.md) | [02_maestros_personajes.png](comparativas/02_maestros_personajes.png) · [03_maestros_equipo.png](comparativas/03_maestros_equipo.png) · [04_escala_combate_contencion.png](comparativas/04_escala_combate_contencion.png) · [05_contencion_1280x720_x4.png](comparativas/05_contencion_1280x720_x4.png) | **Pendiente de aprobación de Mateo** |
| **Fase 3 · Producción de animaciones** | *(bloqueada hasta aprobación de Fase 2)* | Plan listo para 31 fotogramas de El Confinado, poses del Cartógrafo y suministros homologados | En espera de visto bueno |
| **Fase 4 · AV-REV-01 (Homologación audiovisual)** | [FASE4-AV-REV-01-auditoria-audiovisual.md](FASE4-AV-REV-01-auditoria-audiovisual.md) | Auditoría completa de las 51 pistas de AUD-02, tiempos en `confinado.tres`, `acciones.tres`, `actores.gd`, `flujo.gd`, `audio_partida.gd` y `mapa.gd` | Auditoría y propuestas listas |
| **Procedencia e integridad** | [SHA256SUMS.txt](SHA256SUMS.txt) · [metricas_qa.json](muestras/metricas_qa.json) | [`originales/`](originales) · [`referencias/`](referencias) · [`muestras/nativo/`](muestras/nativo) · [`muestras/ui64/`](muestras/ui64) | Completo |

---

## Decisiones solicitadas a Dirección Creativa (Mateo)

1. **Aprobación de los 5 maestros de Fase 2** ([personajes](comparativas/02_maestros_personajes.png), [equipo](comparativas/03_maestros_equipo.png), [escala en Contención](comparativas/04_escala_combate_contencion.png)):
   - Cartógrafo A en reposo (`24×40`, Sur + Este, pivote `(12, 40)`).
   - El Confinado en reposo (`56×66`, pivote `(28, 66)`, fiel al sprite de combate de `0d93324/docs/referencias-visuales/art-enm-01/confinado.png`).
   - Mochila de expedición (`32×32` nativo / `64×64` UI ×2).
   - Radio · Medidor de campo (`32×32` nativo / `64×64` UI ×2).
   - Botiquín de campo (`32×32` nativo / `64×64` UI ×2).
2. **Confirmación de rejilla de equipo de campo** con Astra: `32×32` nativo reescalado exactamente a ×2 (`64×64`, `TEXTURE_FILTER_NEAREST`, alfa binario), compatible con el catálogo de `64×64` de inventario y cartas.
3. **Luz verde para Fase 3** (31 fotogramas de El Confinado + poses del Cartógrafo + resto de suministros homologados) y **priorización de correcciones AV-REV-01** junto a Astra sin regenerar audio.
