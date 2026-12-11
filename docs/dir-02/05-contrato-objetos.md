# 05 · Contrato de objetos e iconografía

**Destinatario:** Astra · **Consulta:** Nicolain (inventario y reglas) y Chanty (utilería en niveles) · **Aprueba:** Mateo.
Base: ART-D12 (`APR`, dirección conceptual de envases, credenciales, documentos, propaganda y herramientas) y la [lámina de cultura material](https://github.com/popperbin/seriusgamemanisha/blob/9eabe16/docs/referencias-visuales/art-nar-01/cultura-material.jpg) de `arte/art-nar-01`.

## 1. Estado actual: tres familias mezcladas

| Familia | Dónde | Problema |
|---|---|---|
| A · Iconos blancos monocromos (game-icons.net, 256×256) | `parejas/*.png`; mochila, cartas, aviso de radio | Sin identidad steampunk; **CC BY 3.0, exige atribución**; dibujados fuera de la rejilla de píxel |
| B · Objetos pintados (~160 px, alfa suave) | `narrativa/objetos/` | Fieles a ART-D12 pero son ilustración, no píxel; **no se cargan** en la candidata |
| C · Equipo en píxel (64×64, alfa binario) | Solo en ART-REV-01 (#37), `arte/art-rev-01` | **No aprobado**; queda como biblioteca |

La comparativa visual está en [11 §2](11-comparativa-retratos-iconos-paletas.md#2-iconografía). La **referencia obligatoria** de la utilería es la familia B (ART-D12). Producción permitida con herramientas generativas si supera [02 §7](02-sistema-visual.md#7-criterios-de-producción-con-herramientas-generativas).

El contrato fija **una sola familia de destino** y cómo llegar. Cuál sea esa familia es decisión de Mateo (P-05).

## 2. Familia de destino (propuesta, VV)

| Atributo | Propuesta | Razón |
|---|---|---|
| Lenguaje | Píxel nativo, alfa binario, contorno oscuro selectivo, ≤ 8 tintas por icono | Misma gramática que los sprites aprobados |
| Rejilla | **Opciones a mostrar a Mateo en muestra**: 16×16 (= 1 mosaico) y 24×24 (= 1,5 mosaicos). Una sola para todo el set | No se fija aquí: DIR-01 no define rejilla de utilería. Las matrices de 24×24 de ART-REV-01 sirven de **comparación**, no de aprobación |
| Escala en pantalla | ×4 en interiores | Misma densidad de píxel que el resto |
| Luz | Desde arriba a la izquierda, sombra azul violácea, brillo arena | DIR-01 |
| Material | Latón, cobre, lona, cuero, óxido, pintura oliva | 02 §1.2 |
| Acento | Un solo punto de color por objeto (un sello, una luz, una cinta) | 60/30/10 |

## 3. Catálogo de objetos (qué existe y qué falta)

| ID | Objeto | Concepto visual | Estado |
|---|---|---|---|
| COM-03 | **Medidor de campo** (Sintonía) | Caja con esfera semicircular de latón, regla de frecuencia, dos perillas, correa de lona (`aparatos.png`, izquierda) | `APR` |
| OBJ-07 | Folio de guardia | Maletín abierto con carpetas, altavoz y rollo de papel (`aparatos.png`, centro) | `APR` conservado; uso `PRP` |
| OBJ-08 | Receptor de manivela | Caja oscura con manivela, bobina de cobre y cajón de fichas (`aparatos.png`, derecha) | `APR` conservado; uso `PRP` |
| OBJ-01 | Radio portátil | Hoy: icono blanco de game-icons.net (`parejas/radio.png`) | **Pendiente** (decidir si es el Medidor u otro objeto) |
| OBJ-02 | Credencial del último búnker | `narrativa/objetos/credencial.png`, `rompecabezas/credencial.png` | `PRV` |
| OBJ-03 | Suministros etiquetados (Ración 24, AGUA-01, botiquín) | `narrativa/objetos/` (lona crema + franja oliva) | dirección `APR` (ART-D12); píxel pendiente |
| OBJ-04 | Huellas de facciones | marcas monocromas `#262C29` | dirección `APR` |
| OBJ-05 / 06 | Terminal académica / credencial profesional | `narrativa/objetos/terminal.png` | **Pendiente** |
| DOC-01 | Documentos D01–D03 | `narrativa/documentos/` | `PRV` |
| DOC-04 | Certificado académico | — | historia `APR`; arte **pendiente** |

**Los seis suministros del almacén** (botiquín, agua, barras, ración, inyección, radio) son hoy la familia A. Su equivalente en la familia de destino se pide como una **muestra de un icono por familia candidata** antes de producir los seis.

## 4. Iconografía de estado

| Icono | Función | Forma que explica el uso | Estado |
|---|---|---|---|
| Agua · Comida · Salud · Energía | Las cuatro barras | Gota · lata/ración · cruz de botiquín · rayo o pila | `PRP` (hoy se rotulan con texto) |
| Radio sin leer / leída | Aviso de Sintonía | Medidor con aguja en reposo / en movimiento | `PRP` |
| Mochila abierta / cerrada | Inventario | Mochila con solapa | `PRP` |
| Foco de casilla | Teclado | Contorno ámbar `#FAC770` de 2 px | `OBS` |

Reglas: cada icono se entiende en **silueta monocroma** y **sin texto**; si un objeto necesita rótulo para reconocerse, se rediseña.

## 5. Señalética en el escenario (ART-D12)

| Señal | Regla |
|---|---|
| Carteles de SIA | Formas redondeadas, tres nodos, crema y oliva; lemas amables (P08 «abastecimiento») |
| Carteles de UTOPIA | Radial, terracota; números de turno |
| Marcas de facción | Marca monocroma sobre el objeto, remachada o pintada a cal (Aislados), según su material |
| Placas de instalación | Número en bloque, franja de peligro ámbar/negro, 16 px de módulo |
| Marcas de ración y agua | **Ración 24**, **AGUA-01**, **Vitalis**: textos y marcas del canon (NAR-D08 `PRV`) |

**Marcas reales:** no se usa ninguna marca comercial existente. La comprobación de colisión de nombres sigue abierta (11-derechos, pendiente 3).

## 6. Entregable y criterio de aceptación

| Entregable | Criterio |
|---|---|
| Muestra comparativa de la familia de destino (1 icono × 2 rejillas) | A tamaño real ×4 sobre un fondo de 320×180; Mateo elige una |
| Set de seis suministros + Medidor de campo | Misma rejilla, alfa binario, ≤ 8 tintas, silueta monocroma legible |
| Catálogo en `docs/` con ID → archivo → estado | Cada archivo con la trazabilidad de la [matriz 07](07-matriz-trazabilidad.md) |
| Retirada del set blanco | Solo cuando el nuevo esté aprobado; entonces desaparece también la obligación de atribución CC BY 3.0 |
