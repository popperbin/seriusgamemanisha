# 11 · Revisión comparativa: retratos, iconografía y paletas de facciones

Material para que Mateo compare y decida. **Nada aquí es una propuesta artística terminada.** Las imágenes de `evidencia/` son comparadores técnicos (cuantización automática, láminas existentes lado a lado y muestras de color). Cada decisión queda en [08](08-preguntas-mateo.md).

## 1. Retratos de Sintonía

![Comparativa de retratos](evidencia/comparativa-retratos.png)

Filas: maestro pintado · **entregado 64×64** (`assets/art_ui_01/`, ≈2 650 colores) · mismo 64×64 forzado a 32 colores · a 16 colores. Las dos últimas son **cuantización automática** del recurso entregado, sin dibujo a mano.

| Criterio | Maestro | Entregado 64×64 | 32 colores | 16 colores |
|---|---|---|---|---|
| Identidad (rostro, accesorios, expresión) | Completa | Se conserva | Se conserva con pérdida de matiz | Se pierden gafas de Aurelio y detalle del poncho |
| Lenguaje de píxel (paleta fija, bordes escalonados) | No aplica | **No**: bordes borrosos, muchos tonos intermedios | Parcial: más cerca de los sprites | Sí, pero la línea se vuelve manchas |
| Coherencia con sprites (14 tintas) | — | Baja | Media | Media; ruido |
| Lectura a tamaño de uso (64 px) | Excelente | Buena | Buena | Regular |

**Lectura.** La cuantización automática **no basta**: ni a 32 ni a 16 colores aparece un píxel dibujado. Cualquier solución de píxel real exige **producción** (ImageGen u otra herramienta generativa más limpieza y redibujado, [02 §7](02-sistema-visual.md#7-criterios-de-producción-con-herramientas-generativas)) y pasar por los criterios de aceptación. Esto es una conclusión técnica, no una elección de estilo.

**Observaciones adicionales**
- El retrato del Ingeniero que usa el juego (`narrativa/personajes/frente-64.png`, 32 colores, fondo opaco) y los cuatro de Sintonía son **de familias distintas**; en el epílogo se ve el primero junto al aparato y no coincide con los otros.
- Los cuatro conservan el **fondo rosado** del maestro; si se redibujan, el fondo debe decidirse (transparente o color de placa).
- Los ojos están alineados entre expresiones de cada persona: criterio de [04 §5](04-contrato-personajes.md#5-retratos-de-sintonía), no comprobado porque cada persona solo tiene una expresión.

**Para decidir (P-03):** (a) mantener como «retrato ilustrado» documentado; (b) producir los cuatro en píxel real; (c) fusionar: mantener los cuatro y producir uno de muestra. Recomendación: **(c)**, con un retrato de muestra (Tuerca, la expresión más exigente) a 64×64, lado a lado con el actual.

## 2. Iconografía

![Comparativa de iconografía](evidencia/comparativa-iconografia.png)

| Familia | Estado | Fortalezas | Debilidades |
|---|---|---|---|
| **A · game-icons.net** (blanco; en el juego) | `PRV` | Legible, uniforme, ya integrada; vale como símbolo a 32 px | Sin materia ni identidad steampunk; **CC BY 3.0 exige atribución** (hoy visible en la mochila); no es píxel nativo (256×256 con alfa suave) |
| **B · objetos pintados** (ART-NAR-01) | Concepto `APR` (ART-D12); sin uso | Latón, lona, óxido y sellos de SIA: es la **referencia visual de ART-D12** | Ilustración, no píxel; demasiado detalle para 16–24 px |
| **C · 64×64 de ART-REV-01** (#37) | No aprobada | Identidad material trasladada a píxel; todas en la misma familia | Producidas reduciendo una plancha generativa con filtro BOX a 54 px; gamas amplias; **ninguna aprobada** |

**Lectura.**
1. La referencia **obligatoria** para la utilería es la familia B (ART-D12): objetos de lona crema con franja oliva, esfera de latón, sellos y números.
2. La familia C demuestra que un icono con esa identidad cabe en 64×64, pero se llegó con remuestreo. Con la nueva regla ([02 §7](02-sistema-visual.md#7-criterios-de-producción-con-herramientas-generativas)) puede producirse con ImageGen **si supera** los criterios de aceptación; el remuestreo por sí solo no los supera.
3. La familia A no debería convivir con B/C en la misma pantalla.
4. La rejilla (16, 24 o 64 px) sigue **sin decidir** (P-05, P-10). 64×64 tiene un problema de escala: ocuparía 256 px a ×4 en un lienzo de 1280×720.

**Para decidir (P-05):** una muestra de un icono (botiquín) en cada rejilla candidata sobre el fondo real.

## 3. Paletas de facciones

![Comparativa de paletas de facciones](evidencia/comparativa-paletas-facciones.png)

Las cuatro figuras son dibujos a línea **sin color**. No hay paleta decidida.

### Corrección de mi propuesta anterior (v1)

La paleta v1 de [02 §2.4](02-sistema-visual.md#24-paleta-por-institución-y-facción), derivada del material dibujado, **no pasa la prueba de separación** que yo mismo fijé en [02 §2.2](02-sistema-visual.md#22-paleta-por-personaje-observada-en-los-sprites-aprobados). Distancia de color ΔE (CIE76) entre pares:

| Par | ΔE | Problema |
|---|---|---|
| Restauradores cobre `#B47C4C` ↔ cobre del Confinado `#B37A49` | **1,1** | Prácticamente igual: invade el acento del jefe |
| Recuperadores óxido `#956449` ↔ óxido base `#956449` | **0,0** | Es la base; no distingue facción |
| Aislados claro `#B8A484` ↔ arena base `#BBA982` | 4,0 | Se confunde con el suelo |
| Custodios crema `#B8B08C` ↔ arena base | 5,0 | Ídem |
| Restauradores verde `#5A6246` ↔ SIA oliva `#536A49` | 7,2 | Un Restaurador parece SIA |

ΔE < 12 se considera confundible a tamaño de sprite (criterio propuesto, VV).

### Alternativa v2 (propuesta `PRP`)

Separa por **tono**, no por material, y reserva el verde a SIA, el rojo-terracota a UTOPIA, el amarillo/ocre al Ingeniero y al Confinado:

| Facción | Principal | Acento | Material dibujado al que se aplica |
|---|---|---|---|
| Aislados | `#6B4F73` ciruela | `#9C8AA5` | Poncho tejido y manta |
| Custodios | `#3F5F6B` azul tinta | `#8FB0B5` | Delantal y mochila de archivo |
| Recuperadores | `#4C6A9A` azul de mono | `#C9CED6` | Mono y herramienta |
| Restauradores | `#3E8079` verdín | `#C7B24A` | Uniforme y antena |

Comprobación: ninguno de los ocho colores queda a ΔE < 14 de los colores de los actores aprobados, de SIA, de UTOPIA ni de la paleta base, **salvo** el verdín de Restauradores frente al acero base `#697A73` (ΔE 10,7, a ajustar en muestra).

**Contrapartida.** v2 se aleja del tono natural de los materiales dibujados (un poncho tejido no es naturalmente ciruela). Si Mateo prefiere conservar colores naturales, la facción debe diferenciarse **por silueta y objeto** (poncho, delantal, mono, antena), no por tinta, y las paletas se reducen a un solo matiz de acento.

**Para decidir (P-09):** v1 corregida (colores naturales + silueta), v2 (separación por tono) o pedir una lámina a color por facción antes de fijar nada. Recomendación: **lámina a color por facción**, y usar v2 solo como punto de partida.

## 4. Resumen de decisiones que salen de aquí

| Tema | Decisión | Opciones | Recomendación |
|---|---|---|---|
| Retratos | P-03 | Excepción · píxel real · muestra de uno | Muestra de uno |
| Iconografía | P-05 / P-10 | A · B · C · nueva | Muestra de un icono por rejilla |
| Paletas de facción | P-09 | v1 corregida · v2 · lámina a color | Lámina a color |
