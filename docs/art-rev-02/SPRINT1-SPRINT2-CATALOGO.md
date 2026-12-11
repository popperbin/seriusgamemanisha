# ART-REV-02 · Sprint 1 (Personajes Maestros) y Sprint 2 (Catálogo de Inventario)

- **Rama:** `arte/art-rev-02` · **PR:** #45 · **Integración técnica:** PR #44 (Nicolain / Astra) · **Estándar:** DIR-02 (#42)
- **Estado:** **SPRINT 1 Y SPRINT 2 APROBADOS POR MATEO (11-dic-2026).** Autorizado el inicio de **Sprint 3** (animaciones de Cartógrafo A y El Confinado) conservando la rama de Nicolain, reglas de combate, escenas oficiales y despliegue académico intactos.

---

## Sprint 1 · Lámina final de personajes maestros

![Lámina final de maestros Sprint 1](sprint1/comparativas/01_sprint1_maestros_definitivos.png)

| ID funcional | Recurso | Ruta nativa | Rejilla | Pivote | Colores | Alfa | Referencia original | Estado |
|---|---|---|---:|---|---:|---|---|---|
| `cartografo_reposo_sur` | Cartógrafo A · Frontal (Lucca / JRPG clásico) | `docs/art-rev-02/sprint1/nativo/cartografo_lucca_sur_24x40.png` | `24×40` | `(12, 40)` | 14 (paleta común) | `{0, 255}` | `a_cartografo.png` (#12) | **APROBADO (Mateo 11-dic-2026)** |
| `cartografo_reposo_este` | Cartógrafo A · Lateral Este (Lucca / JRPG clásico) | `docs/art-rev-02/sprint1/nativo/cartografo_lucca_este_24x40.png` | `24×40` | `(12, 40)` | 14 (paleta común) | `{0, 255}` | `a_cartografo.png` (#12) | **APROBADO (Mateo 11-dic-2026)** |
| `cartografo_reposo_norte` | Cartógrafo A · Posterior Norte (Lucca / JRPG clásico) | `docs/art-rev-02/sprint1/nativo/cartografo_lucca_norte_24x40.png` | `24×40` | `(12, 40)` | 13 (paleta común) | `{0, 255}` | `a_cartografo.png` (#12) | **APROBADO (Mateo 11-dic-2026)** |
| `confinado_reposo` | El Confinado · Maestro refinado DIR-02 | `docs/art-rev-02/sprint1/nativo/confinado_maestro_56x66.png` | `56×66` | `(28, 66)` | 12 (≤14 DIR-02) | `{0, 255}` | `0d93324/docs/referencias-visuales/art-enm-01/confinado.png` | **APROBADO (Mateo 11-dic-2026)** |

- **Originales generados (colaboración Mateo en Google Flow / Gemini Pro + ImageGen):**
  - `docs/art-rev-02/sprint1/originales/cartografo_3vistas_lucca_a_raw.jpg` (seleccionado) y `cartografo_3vistas_lucca_b_raw.jpg` (alternativa archivada)
  - `docs/art-rev-02/originales/confinado_reposo_raw.jpg`
- **Métricas completas y paletas hex:** [`sprint1/metricas_sprint1.json`](sprint1/metricas_sprint1.json)

---

## Sprint 2 · Catálogo completo de inventario y objetos (15 iconos)

![Catálogo completo de inventario (15 iconos)](sprint2/comparativas/01_sprint2_catalogo_inventario_15.png)

### Validación de legibilidad en ranuras reales de inventario (`64×64` y `32×32`)

![Validación en ranuras reales de inventario](sprint2/comparativas/02_sprint2_prueba_ranuras_inventario.png)

### Comparativa con concepto original y prueba de silueta monocroma (DIR-02)

![Comparativa con concepto original y silueta monocroma](sprint2/comparativas/03_sprint2_comparativa_concepto_y_silueta.png)

| ID funcional (Nicolain / canon) | Nombre visible | Nativo `32×32` (`docs/art-rev-02/sprint2/nativo/...`) | UI `64×64` ×2 (`docs/art-rev-02/sprint2/ui64/...`) | Colores | Referencia | Estado |
|---|---|---|---|---:|---|---|
| `botiquin` | Botiquín | `botiquin_32x32.png` | `botiquin_64x64.png` | 10 | `objetos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `agua` | Botella de agua (`AGUA-01`) | `agua_32x32.png` | `agua_64x64.png` | 12 | `objetos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `barras` | Barras de energía | `barras_32x32.png` | `barras_64x64.png` | 11 | `tablero.gd` | **APROBADO (Mateo 11-dic-2026)** |
| `racion` | Kit de alimento (`Ración 24`) | `racion_32x32.png` | `racion_64x64.png` | 12 | `objetos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `inyeccion` | Inyección | `inyeccion_32x32.png` | `inyeccion_64x64.png` | 12 | `tablero.gd` | **APROBADO (Mateo 11-dic-2026)** |
| `radio` / `COM-03` | Radio · Medidor de campo / señales | `radio_32x32.png` | `radio_64x64.png` | 15 | `aparatos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `mochila` | Mochila de expedición | `mochila_32x32.png` | `mochila_64x64.png` | 13 | `a_cartografo.png` (#12) | **APROBADO (Mateo 11-dic-2026)** |
| `mochila_abierta` | Mochila abierta (estado UI) | `mochila_abierta_32x32.png` | `mochila_abierta_64x64.png` | 11 | `ART-REV-01` | **APROBADO (Mateo 11-dic-2026)** |
| `caja` | Caja de suministros (reverso) | `caja_32x32.png` | `caja_64x64.png` | 11 | `cartas.tscn` | **APROBADO (Mateo 11-dic-2026)** |
| `tarjeta_bunker_final` | Tarjeta de acceso / credencial (`OBJ-02`) | `tarjeta_bunker_final_32x32.png` | `tarjeta_bunker_final_64x64.png` | 12 | `objetos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `placa_lab` | Placa de laboratorio | `placa_lab_32x32.png` | `placa_lab_64x64.png` | 12 | `placa-lab.png` | **APROBADO (Mateo 11-dic-2026)** |
| `terminal` | Terminal de campo (`OBJ-05`) | `terminal_32x32.png` | `terminal_64x64.png` | 12 | `objetos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `folio_guardia` | Folio de guardia (`OBJ-07`) | `folio_guardia_32x32.png` | `folio_guardia_64x64.png` | 12 | `aparatos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `receptor_manivela` | Receptor de manivela (`OBJ-08`) | `receptor_manivela_32x32.png` | `receptor_manivela_64x64.png` | 12 | `aparatos.png` (#19) | **APROBADO (Mateo 11-dic-2026)** |
| `llave_estacion` | Llave de la estación (`estado.gd`) | `llave_estacion_32x32.png` | `llave_estacion_64x64.png` | 11 | `estado.gd` | **APROBADO (Mateo 11-dic-2026)** |

- **Pivotes y escala:** `(16, 16)` a `1×` en `32×32` nativo · `(32, 32)` a `2×` en `64×64` UI (`TEXTURE_FILTER_NEAREST`, alfa binario `{0, 255}`, `0` fugas chroma).
- **Originales generados (todos archivados):** `docs/art-rev-02/sprint2/originales/lote{A,B,C}_*_v{1,2}_raw.jpg` + `docs/art-rev-02/originales/{mochila,radio_medidor,botiquin}_raw.jpg`.
- **Trazabilidad completa (original, referencia, prompt, paleta hex, escala, pivote, ID funcional, comparativa y SHA-256):** [`sprint1/metricas_sprint1.json`](sprint1/metricas_sprint1.json) · [`sprint2/metricas_sprint2.json`](sprint2/metricas_sprint2.json)
- **Huellas SHA-256 completas:** [`SHA256SUMS.txt`](SHA256SUMS.txt)
