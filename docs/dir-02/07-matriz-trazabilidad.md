# 07 · Matriz de aprobación y trazabilidad de recursos

Cada fila une **recurso → referencia original → decisión → estado → responsable → evidencia**. Se mide sobre `cf9ffb7`. **Niveles** ([02 §0.1](02-sistema-visual.md#01-niveles-de-aprobación)): **C** concepto · **F** funcional histórico · **D** artístico definitivo. Códigos: **APR** aprobado · **PRV** provisional · **RCH** rechazado · **PEN** pendiente (ver [auditoría §4](01-auditoria.md#4-clasificación-de-recursos)). Una fila no cambia de estado sin una aprobación de Mateo anotada en [08-decisiones](../matnichan/08-decisiones.md).

**Cómo se actualiza.** Quien entrega un recurso añade o cambia su fila en el mismo PR. Mateo aprueba; Claude registra la evidencia. Un recurso sin fila no entra en una candidata.

## A. Personajes y criaturas

| Recurso | Ruta en `cf9ffb7` | Referencia original (rama) | Decisión | Estado | Resp. | Evidencia |
|---|---|---|---|---|---|---|
| Cartógrafo A · concepto | — | `arte/art-prod-01:docs/referencias-visuales/art-char-01/a_cartografo.png` | ART-D04 | APR | Astra | #13 |
| Cartógrafo A · sprite 24×40, 14 ciclos | `assets/art_char_01/cartografo/` | ídem | ART-D06 | **F** ✔ · **D abierto** (PRV) | Astra | #13, #12 `7a702bb` |
| Cartógrafo 48×80 (ART-REV-01) | — (solo en #37) | — | — | RCH | Astra | #37 no aprobado |
| Cartógrafo 24×32 | — | — | ART-D07 | RCH | — | ART-D06 |
| Confinado B · concepto | — | `arte/art-enm-01:…/confinado.png`, **sprite de combate inferior en `0d93324`** (referencia obligatoria) | ART-D13 | **C** ✔ (APR) | Astra | acta 10-dic, #22 `0d93324` |
| Confinado B · sprite 56×66, nueve animaciones | `assets/art_enm_02/` | sprite de combate de `0d93324` | ART-D13 | **F** ✔ · **D abierto**: no cumple la referencia; construido por `tools/arte/confinado.py` (polígonos) | Astra | acta audiovisual, #28 `0ec694d`; [01 §3.2](01-auditoria.md#32-el-confinado--assetsart_enm_02confinadopng) |
| Confinado en celdas 192×132 (ART-REV-01) | — (solo en #37) | — | — | RCH | Astra | #37 no aprobado |
| «Espécimen» y «guardián» | — | `art-enm-01/estudio-*.png` | NAR-D12 | RCH | — | DEC-19 |
| Doce figuras de ART-ENM-01 | `docs/` (ramas) | `art-enm-01/bestiario.png` | ART-D14 | PEN (reserva) | Astra | acta 10-dic |
| Ocho amenazas narrativas | — | NAR-02 bestiario | DEC-20 | PEN (sin arte) | Astra | acta 10-dic |
| Remedios, Aurelio, Tuerca, Iván · retratos | `assets/art_ui_01/*.png` | `arte/art-ui-01:…/retratos-maestro.png` | ART-D11, DEC-22 | APR (con observación P-03) | Astra | acta audiovisual, #29 `da8e2d9` |
| Cuatro secundarios · sprite | — | — | — | PEN | Astra | — |
| Retrato del Ingeniero 64×64 | `assets/narrativa/personajes/frente-64.png` | `arte/art-nar-01:…/rostros.png` | ART-D11 | PRV | Astra | #19 |
| Rostro por facción (PER-06) | — | `facciones.png` (línea) | DEC-17 | PEN | Astra | acta 10-dic |

## B. Escenarios y mapa

| Recurso | Ruta | Referencia | Decisión | Estado | Resp. | Evidencia |
|---|---|---|---|---|---|---|
| Mapa exterior (4 piezas) | `assets/mapa_exterior/` | Chanty (rama `chanty`) | ART-D08 | APR | Chanty | #13; PRO-05 `VT` |
| Interior Contención 320×180 | `assets/art_prod_01/contencion.png` | `referencia-v1.png` | ART-D10 | PRV | Astra | #13 |
| Interior Laboratorio 320×180 | `assets/art_prod_01/laboratorio.png` | ídem | ART-D10 | PRV | Astra | #13 |
| Interior Almacén 1280×720 | `assets/parejas/almacen_3_4.png` | ART-COR-01 | ART-D10 | PRV | Astra | PR ART-COR-01 |
| Fondo isométrico Laboratorio | `assets/fondos/sala_laboratorio.png` | — | ART-D02, INC-11 | RCH (aún referenciado) | Astra / Nicolain | `rompecabezas.tscn` |
| Fondo isométrico Contención | `assets/fondos/sala_contencion.png` | — | ART-D02, INC-11 | RCH (referencia en `dados.tscn`, parece heredada) | Astra / Nicolain | `dados.tscn` |
| Exterior alternativo ART-PROD-01 | `assets/art_prod_01/exterior.png` (rama) | — | ART-D09 | PEN (reserva) | Astra | #13 |

## C. Interfaz, tipografía e instituciones

| Recurso | Ruta | Referencia | Decisión | Estado | Resp. | Evidencia |
|---|---|---|---|---|---|---|
| Barlow Condensed SemiBold / IBM Plex Mono Medium | `assets/parejas/tipografia/` | — | Alcance del acta 10-dic | APR | Astra | OFL en el repo |
| Tema `campo.tres` y vistas de UI-REV-02 | `assets/art_ui_01/campo.tres`; `revision/ui_rev_02/` (#41) | #29, #41 | Acta audiovisual (tema); UI-REV-02 sin aprobar | tema APR · vistas PEN ([10](10-revision-ui-rev-02.md)) | Astra | #29 `da8e2d9`, #41 `774ba5a` |
| Paleta base DIR-01 | — | `referencia-v1.png` | DIR-01 v1.0 | APR | Astra | #30 `3b543d5` |
| Wordmark, paletas ampliadas, tipografías de marca | — | — | ART-D15 | PEN | Astra | `PRP` |
| Sintonía sin aparato | — | — | ART-D16 | PEN | Astra | `PRP` |
| Aparatos de Sintonía (3) | `assets/narrativa/codec/` | `aparatos.png` | DEC-13 | PRV | Astra | #19 |
| Emblemas SIA Enlace / UTOPIA Cuota (SVG + PNG) | `assets/narrativa/instituciones/` | `instituciones.png` | DEC-07, DEC-08 | APR | Astra | acta #19 |
| Marcas de las cuatro facciones | `assets/narrativa/facciones/` | `facciones.png` | DEC-10 | PRV (bases `APR`, nombres `PRV`) | Astra | acta #19 |
| Paleta por facción | — | — | — | PEN | Astra | propuesta en 02 §2.4 |
| Sello del Instituto SIA de Competencias | — | — | DEC-16 | PEN | Astra | — |

## D. Objetos, documentos e iconos

| Recurso | Ruta | Referencia | Decisión | Estado | Resp. | Evidencia |
|---|---|---|---|---|---|---|
| Siete iconos de parejas (blanco) | `assets/parejas/*.png` | game-icons.net | — | PRV | Astra / Nicolain | INC-14 |
| Objetos narrativos pintados | `assets/narrativa/objetos/` | `objetos.png` | ART-D12 | PRV | Astra | #19 |
| Medidor de campo (COM-03) | — píxel; ilustración en `codec/aparato-1` | `aparatos.png` | DEC-13 | APR (concepto) | Astra | acta #19 |
| Folio, Receptor | — | `aparatos.png` | DEC-13 | APR (conservados) | Astra | acta #19 |
| Radio portátil (OBJ-01) | `assets/parejas/radio.png` | — | — | PEN | Astra | — |
| Credenciales, terminal, certificado | `narrativa/objetos/`, `rompecabezas/credencial.png` | — | — | PRV / PEN | Astra | — |
| Propaganda (p02, p08, p09, p10, p20, salida) | `assets/narrativa/propaganda/` | `cultura-material.jpg` | ART-D12 | PRV | Astra | #19 |
| Documentos expediente / formulario 014 | `assets/narrativa/documentos/` | — | NAR-D08 | PRV | Astra | #19 |
| Equipo en píxel 64×64 (ART-REV-01) | — (solo en #37) | — | — | RCH | Astra | #37 no aprobado |

## E. Animación y audio

| Recurso | Ruta | Referencia | Decisión | Estado | Resp. | Evidencia |
|---|---|---|---|---|---|---|
| Clips del Ingeniero (14) | `acciones.tres` | ART-CHAR-01 | ART-D06 | F ✔ · D abierto | Astra | #12 |
| Clips del Confinado (9) | `confinado.tres` | `art-enm-02/README` | ART-D13 | F ✔ (tiempos y marcas se conservan) · D abierto | Astra | #28 |
| Marcas `marca_audio` | `scenes/arte/contencion/actores.gd` | AUD-02 §3 | — | PRV | Astra / Antigravity | AUD-02 |
| 14 WAV + 14 OGG de AUD-01 | `assets/audio/aud_01/` | acta audiovisual | tema principal pendiente | APR (conservados) | Antigravity | #27 |
| Contraste sonoro SIA / UTOPIA | `assets/audio/aud_01/` | #27 | acta audiovisual | APR | Antigravity | #27 `2b5650c` |
| Banco AUD-02 | `assets/audio/aud_02/` | AUD-02 | — | PRV | Antigravity | AUD-02 |

## F. Procedencia y derechos (por recurso)

Toda fila de A–E con origen generativo hereda la regla de [02 §7](02-sistema-visual.md#7-criterios-de-producción-con-herramientas-generativas): herramienta, versión, prompt, referencias, licencia y commit. Las condiciones de la herramienta usada en el mapa de Chanty siguen desconocidas (PRO-05 `VT`).
