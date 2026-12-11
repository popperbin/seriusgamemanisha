# Catálogo de recursos ART-REV-02 / AV-REV-01 (entrega para Nicolain e integración #44)

- **Rama:** `arte/art-rev-02` (PR #45 sobre `integracion/int02-chanty`)
- **Base funcional:** `cf9ffb7954b79f7d210706a568ee09da5a3c292a`
- **Regla de seguridad:** Todos los archivos viven bajo `docs/art-rev-02/` (con `.gdignore`). **No se ha sustituido ningún recurso oficial ni escena de `cf9ffb7`.**
- **Audio:** No se generaron pistas nuevas. Las **51 pistas de `AUD-01` + `AUD-02`** ya están en `cf9ffb7` (`assets/audio/aud_01/ogg/` y `assets/audio/aud_02/ogg/`) y su auditoría/propuestas de sincronía sin regeneración constan en [`FASE4-AV-REV-01-auditoria-audiovisual.md`](FASE4-AV-REV-01-auditoria-audiovisual.md).

---

## 1. Recursos procesados listos para pruebas técnicas (pendientes de aprobación artística de Mateo)

> Importar en Godot 4.7.2 con **`TEXTURE_FILTER_NEAREST`**, sin mipmaps y sin compresión con pérdida.

| Recurso | Ruta en repositorio | Dimensiones | Pivote | Colores | Estado |
|---|---|---:|---|---:|---|
| Personaje · Cartógrafo A (reposo Sur) | `docs/art-rev-02/muestras/nativo/cartografo_reposo_sur_24x40.png` | `24x40` | `(12, 40)` | 14 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Personaje · Cartógrafo A (reposo Este) | `docs/art-rev-02/muestras/nativo/cartografo_reposo_este_24x40.png` | `24x40` | `(12, 40)` | 17 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Jefe · El Confinado (reposo combate) | `docs/art-rev-02/muestras/nativo/confinado_reposo_56x66.png` | `56x66` | `(28, 66)` | 19 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Jefe · El Confinado (pose ataque · prueba Fase 1) | `docs/art-rev-02/pruebas-fase1/test_1b_confinado_ataque_56x66.png` | `56x66` | `(28, 66)` | 19 | **PRUEBA DE CAPACIDAD / PROVISIONAL (Fase 3 pendiente)** |
| Equipo · Mochila de expedición (nativo) | `docs/art-rev-02/muestras/nativo/mochila_32x32.png` | `32x32` | `(16, 16)` | 13 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Equipo · Mochila de expedición (UI ×2) | `docs/art-rev-02/muestras/ui64/mochila_64x64.png` | `64x64` | `(32, 32)` | 13 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Equipo · Radio / Medidor de campo (nativo) | `docs/art-rev-02/muestras/nativo/radio_32x32.png` | `32x32` | `(16, 16)` | 15 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Equipo · Radio / Medidor de campo (UI ×2) | `docs/art-rev-02/muestras/ui64/radio_64x64.png` | `64x64` | `(32, 32)` | 15 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Equipo · Botiquín de campo (nativo) | `docs/art-rev-02/muestras/nativo/botiquin_32x32.png` | `32x32` | `(16, 16)` | 10 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |
| Equipo · Botiquín de campo (UI ×2) | `docs/art-rev-02/muestras/ui64/botiquin_64x64.png` | `64x64` | `(32, 32)` | 10 | **LISTO PARA PRUEBAS (pendiente aprobación artística de Mateo)** |

---

## 2. Recursos pendientes de producción (Fase 3 · bloqueados hasta aprobación de Mateo)

| Recurso pendiente | Rejilla prevista | Pivote | Estado |
|---|---|---|---|
| Cartógrafo A · poses y animaciones completas (reposo 4 rumbos, caminar 4×6, radio, interacción, sorpresa, victoria, daño, derrota) | `24x40` | `(12, 40)` | PENDIENTE DE PRODUCCIÓN (bloqueado hasta aprobación de Fase 2) |
| El Confinado · 31 fotogramas de 9 movimientos (reposo 4, preparacion 3, ataque 4, dano 3, defensa 3, impulso 3, derrota 4, victoria 3, retirada 4) | `56x66` | `(28, 66)` | PENDIENTE DE PRODUCCIÓN (bloqueado hasta aprobación de Fase 2) |
| Suministros restantes de inventario/cartas (agua, barras, racion, inyeccion, caja) + estados UI de mochila/radio | `32x32 nativo / 64x64 UI` | `(16, 16) / (32, 32)` | PENDIENTE DE PRODUCCIÓN (bloqueado hasta aprobación de Fase 2) |
| VFX pixel art cuantizados (chispas contacto, pulso impulso SIA, bloqueo defensa, vapor manómetro, polvo pisadas) | `rejilla entera 320x180` | `centrado por efecto` | PENDIENTE DE PRODUCCIÓN / INTEGRACIÓN ASTRA (AV-REV-01) |

---

## 3. Originales generados, referencias y láminas comparativas (procedencia)

| Tipo | Ruta en repositorio | Dimensiones | SHA-256 (prefijo) |
|---|---|---:|---|
| Original generativo sin editar (procedencia) | `docs/art-rev-02/originales/botiquin_raw.jpg` | `1024x1024` | `d29d87d55a58` |
| Original generativo sin editar (procedencia) | `docs/art-rev-02/originales/cartografo_reposo_este_raw.jpg` | `864x1152` | `b4bfc298625e` |
| Original generativo sin editar (procedencia) | `docs/art-rev-02/originales/cartografo_reposo_sur_raw.jpg` | `864x1152` | `e870d5ab456b` |
| Original generativo sin editar (procedencia) | `docs/art-rev-02/originales/confinado_reposo_raw.jpg` | `1024x1024` | `17f4b86d690f` |
| Original generativo sin editar (procedencia) | `docs/art-rev-02/originales/mochila_raw.jpg` | `1024x1024` | `893b4cb2dfba` |
| Original generativo sin editar (procedencia) | `docs/art-rev-02/originales/radio_medidor_raw.jpg` | `1024x1024` | `bf4eec32715f` |
| Prueba generativa Fase 1 (procedencia) | `docs/art-rev-02/pruebas-fase1/test_1b_confinado_edicion_ataque_raw.jpg` | `1024x1024` | `a3cbb6329e07` |
| Prueba generativa Fase 1 (procedencia) | `docs/art-rev-02/pruebas-fase1/test_1c_confinado_tira3_raw.jpg` | `1344x756` | `dd510036d847` |
| Lámina comparativa para revisión | `docs/art-rev-02/comparativas/01_fase1_capacidades.png` | `1320x560` | `e550f7092506` |
| Lámina comparativa para revisión | `docs/art-rev-02/comparativas/02_maestros_personajes.png` | `1340x825` | `d3f3d4810370` |
| Lámina comparativa para revisión | `docs/art-rev-02/comparativas/03_maestros_equipo.png` | `1340x620` | `130e1af1c51e` |
| Lámina comparativa para revisión | `docs/art-rev-02/comparativas/04_escala_combate_contencion.png` | `1340x470` | `a78231e6db87` |
| Lámina comparativa para revisión | `docs/art-rev-02/comparativas/05_contencion_1280x720_x4.png` | `1280x720` | `eeb4f4b6fbd8` |
| Recorte de referencia aprobada | `docs/art-rev-02/referencias/ref_botiquin_objetos.png` | `500x450` | `160535b779b1` |
| Recorte de referencia aprobada | `docs/art-rev-02/referencias/ref_cartografo_a_frente.png` | `390x1020` | `f690a3c260ab` |
| Recorte de referencia aprobada | `docs/art-rev-02/referencias/ref_cartografo_a_perfil.png` | `330x1020` | `6cc907d67e1c` |
| Recorte de referencia aprobada | `docs/art-rev-02/referencias/ref_confinado_0d93324_combate.png` | `250x240` | `ca2bc4199ab0` |
| Recorte de referencia aprobada | `docs/art-rev-02/referencias/ref_mochila_cartografo_a.png` | `240x320` | `51e29c7e1216` |
| Recorte de referencia aprobada | `docs/art-rev-02/referencias/ref_radio_medidor_campo.png` | `480x710` | `3a921eae67f4` |

---

## 4. Documentación técnica y trazabilidad

- [`docs/art-rev-02/README.md`](README.md) — Índice general y compuerta de aprobación
- [`docs/art-rev-02/FASE1-verificacion-capacidades.md`](FASE1-verificacion-capacidades.md) — Pruebas empíricas de ImageGen, Google Flow y pipeline pixel art
- [`docs/art-rev-02/FASE2-maestros-y-procedencia.md`](FASE2-maestros-y-procedencia.md) — Referencias originales, prompts literales y especificaciones técnicas
- [`docs/art-rev-02/FASE4-AV-REV-01-auditoria-audiovisual.md`](FASE4-AV-REV-01-auditoria-audiovisual.md) — Auditoría de las 51 pistas de AUD-02, sincronía y VFX
- [`docs/art-rev-02/muestras/metricas_qa.json`](muestras/metricas_qa.json) — Paletas hexadecimales exactas, alfa binario y verificación de 0 fugas chroma
- [`docs/art-rev-02/catalogo_recursos.json`](catalogo_recursos.json) — Catálogo estructurado JSON para automatización
- [`docs/art-rev-02/SHA256SUMS.txt`](SHA256SUMS.txt) — Huellas SHA-256 de todos los archivos
