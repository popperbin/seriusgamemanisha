# 01 · Auditoría de la dirección artística (Fase 1)

Alcance: recuperar la dirección aprobada, compararla con lo que hoy usa el juego y clasificar cada recurso. **No se corrige nada**; los hallazgos que chocan con una aprobación van a [08 · Preguntas para Mateo](08-preguntas-mateo.md).

Método: lectura de DIR-01 v1.0 y del [registro de decisiones](../matnichan/08-decisiones.md); recuperación de las láminas originales desde sus ramas (`arte/art-char-01` vía `arte/art-prod-01`, `arte/art-enm-01`, `arte/art-nar-01`, `arte/art-ui-01`); medición de cada PNG de `cf9ffb7` (dimensiones, nº de colores, píxeles semitransparentes); revisión de qué escena carga cada recurso.

## 1. Fuentes recuperadas

| Fuente | Dónde | Qué aporta |
|---|---|---|
| Especificación DIR-01 v1.0 | [`docs/matnichan/04-arte.md`](../matnichan/04-arte.md), `referencia-v1.png` | Rejillas, paleta base, estados de aprobación (`APR` por PR #30, acta 10-dic) |
| Registro de decisiones | [`docs/matnichan/08-decisiones.md`](../matnichan/08-decisiones.md) | ART-D01 a D16, DEC-07/08/10/17/19/20/22, actas de 10-dic |
| Manual v0.2 y anexo 3/4 | `893d1b0` · `7a702bb` (ramas #14, #12) | Lenguaje 3/4 y referencias (Toriyama, Chrono Trigger, Metal Gear; luz tipo Octopath) |
| **Cartógrafo A** (lámina) | `origin/arte/art-prod-01:docs/referencias-visuales/art-char-01/a_cartografo.png` | Frente, perfil y espalda; ART-D04 |
| **Confinado B** (lámina) | `origin/arte/art-enm-01:…/art-enm-01/confinado.png` | Tres vistas, siluetas, reducciones y expresiones; ART-D13 |
| **Retratos** (maestro) | `origin/arte/art-ui-01:docs/art-ui-01/retratos-maestro.png` | Remedios Quispe, Aurelio Paz, Nélida «Tuerca» Rojas, Iván Soto (DEC-22) |
| Biblioteca narrativa | `origin/arte/art-nar-01:…/art-nar-01/originales/` | Aparatos de Sintonía, instituciones SIA/UTOPIA, facciones, objetos, gestos, rostros |
| Candidata | `cf9ffb7` (rama base de este trabajo) | Los recursos realmente cargados por el juego |

Las láminas originales **no están en el árbol de `cf9ffb7`**: viven en ramas de arte. Este paquete las cita por commit y no las copia; solo se incluye una composición de comparación en `evidencia/`.

## 2. Qué se rompió en ART-REV-01 (PR #37)

El PR #37 no se modifica ni se descarta. Sirve como diagnóstico de qué **no** repetir:

| Qué hizo | Contra qué choca |
|---|---|
| Rehízo el Cartógrafo en rejilla **48×80** (62 fotogramas) | ART-D06 fija **24×40**; duplicar la rejilla cambia la densidad de píxel respecto al exterior, los interiores 320×180 y el resto del reparto |
| Rehízo el Confinado en celdas de **192×132** con maestro OpenRaster de planchas generadas | ART-D13 fija **56×66**; la celda es 3,4× más ancha y el dibujo (~103×115 px opacos) ya no comparte píxel con el resto |
| Redibujó equipo de campo (mochila, radio, botiquín…) a 64×64 con alfa binario | La utilería aprobada es dirección conceptual (ART-D12); no hay muestra aprobada de utilería en píxel |
| Audit de la base («se propone regenerar nueve y reutilizar 27») | Una auditoría que propone regenerar es una decisión creativa; debe pasar por Mateo |

Su última revisión (`7a778c2`) ya había vuelto a DIR-01 v1.0 y a tres reposos de comparación (48×56, 56×56, 56×66). Aun así el PR no fue aprobado. La conclusión operativa para DIR-02: **toda producción parte del sprite aprobado y de su rejilla; ninguna se «recalcula» a mayor resolución sin validación visual**.

## 3. Concepto aprobado frente a recurso usado

![Concepto vs recurso](evidencia/concepto-vs-recurso.png)

### 3.1 Cartógrafo A → `assets/art_char_01/cartografo/acciones.png`

Hoja 144×560, celdas 24×40, 14 colores, sin semitransparencia, pivote (12,40). Es **pixel art nativo**.

| Rasgo del concepto | En el sprite | Juicio |
|---|---|---|
| Casco amarillo con gafas elevadas y antena de cobre asimétrica | Presente; la antena es el acento de 2–3 px | Conserva la silueta clave (la que define la lectura según ART-CHAR-01) |
| Chaqueta oliva con puños ocre arremangados, camisa crema | Presente por masas | Fiel |
| Pantalón azul marino, botas marrones | Presente | Fiel |
| Mochila de lona con rollo transversal y cables | Presente en perfil/espalda | Fiel |
| Medidor de campo en la cadera, guantes sin dedos, arnés | Reducidos a unos píxeles claros / sin guantes legibles | Pérdida **esperable a 24×40**; el medidor (COM-03) es continuidad narrativa con Sintonía. Verificar en muestra a ×4, no redibujar |
| Anatomía estilizada y alta | Proporción chibi de 24×40 | Aprobada (ART-D06) |

Estado: `APR` (concepto y sprite). Sin diferencias que exijan acción.

### 3.2 Confinado B → `assets/art_enm_02/confinado.png`

Hoja 224×594, celdas 56×66, 14 colores, sin semitransparencia, pivote (28,66), nueve animaciones.

| Rasgo del concepto | En el sprite | Juicio |
|---|---|---|
| Manómetro de cobre sobre la espalda | Presente, con aguja dibujada | Fiel |
| Cabestrillo/lona ocre | Presente | Fiel |
| Abrazadera abierta en forma de «C» | Presente | Fiel |
| Cabeza con tiras de tela, ojo amarillo | Presente (ojo y tela) | Fiel |
| Pantalón beige con parches y cinturón con bolsas | **Fundido con la piel gris verdosa** | Diferencia **aprobada**: Astra propuso fundir paño y piel para no cerrar su pasado (INC-02, DEC-19, ART-D13 «refinamiento anatómico» aprobado el 10-dic) |

Estado: `APR` (concepto B, sprite y nueve animaciones: acta audiovisual 10-dic).

### 3.3 Retratos de Sintonía → `assets/art_ui_01/{remedios,aurelio,tuerca,ivan}.png`

64×64, RGB sin alfa, **≈2 650–2 850 colores**. Son los maestros pintados reducidos con remuestreo, no píxeles dibujados.

| Aspecto | Resultado |
|---|---|
| Identidad (rostro, accesorios, expresión) | Conservada: trenza y poncho, gafas y manos juntas, llave inglesa y risa, cables al cuello |
| Lenguaje de píxel | **No coincide** con sprites y fondos de 320×180 (paleta de 14–91 colores). El borde es borroso, no escalonado |
| Aprobación | Acta 10-dic: «Diseño visual de interfaces y cuatro retratos» `APR`, con el alcance de «la implementación entregada». Ver [P-03](08-preguntas-mateo.md) |

El retrato del Ingeniero que usa el juego (`assets/narrativa/personajes/frente-64.png`) sí está cuantizado (32 colores) pero con fondo opaco; es de otra familia que los cuatro anteriores.

### 3.4 Escenarios

| Recurso | Medida | Lectura |
|---|---|---|
| `art_prod_01/contencion.png`, `laboratorio.png` | 320×180, 54 y 91 colores | Pixel art nativo 3/4 JRPG; es lo que enseña `referencia-v1.png`. `PRV` (ART-D10) |
| `parejas/almacen_3_4.png` | 1280×720, ≈12 900 colores, iluminado | Muestra provisional de ART-COR-01; **no es rejilla nativa** (se ve pixelado pero está resuelto en 1280×720) |
| `fondos/sala_laboratorio.png`, `sala_contencion.png` | 1280×720, isométrico | Estilo **descartado** (ART-D02 `DES`, INC-11). `rompecabezas.tscn` aún carga el de laboratorio; el flujo principal carga el encuentro 3/4 para Contención, por lo que `dados.tscn` parece heredado (a confirmar) |
| `mapa_exterior/pieza_*.png` | 4 × 1344×756, ≈288 000 colores | Generado con IA por Chanty; **aprobado como exterior** (ART-D08). No es pixel art; convive por excepción |

### 3.5 Objetos e iconos

| Recurso | Medida | Lectura |
|---|---|---|
| `parejas/*.png` (siete iconos) | 256×256, blanco monocromo, CC BY 3.0 (game-icons.net) | Funcionan como símbolos pero **no tienen identidad steampunk** y exigen atribución (INC-14). `PRV` |
| `narrativa/objetos/*.png` (agua, botiquín, credencial, ración, terminal) | ~160 px, pintados, semitransparencia | Fieles a ART-D12 (latón, lona, óxido). Son **ilustración**, no píxel; ninguno se carga en `scripts/` en `cf9ffb7` |
| `narrativa/codec/aparato-*.png` | Ilustración | Se usan en Sintonía; ART-D16 (quitar el aparato) está `PRP` |
| Emblemas SIA Enlace / UTOPIA Cuota | SVG + PNG | `APR` (DEC-07/08); colores #536A49 y #92463E |

## 4. Clasificación de recursos

Criterio: **Aprobado** = hay decisión expresa de Mateo sobre ese recurso. **Provisional** = en uso sin aprobación final. **Rechazado** = descartado expresamente o por una decisión vigente. **Pendiente** = existe una decisión o necesidad sin recurso, o sin evidencia de aprobación.

| Estado | Recursos |
|---|---|
| **Aprobado** | Cartógrafo A (concepto, 24×40, 14 ciclos); Confinado B (concepto, 56×66, nueve animaciones); mapa de Chanty como exterior; emblemas SIA Enlace y UTOPIA Cuota; retratos de Sintonía (concepto y entrega); paleta base DIR-01 v1.0 y fuentes Barlow Condensed / IBM Plex Mono tal como se entregaron; estándar 3/4, 320×180 ×4, mosaico 16 px |
| **Provisional** | Interiores ART-PROD-01 (320×180); fondo del almacén 1280×720; iconos de parejas; objetos narrativos pintados; aparatos de Sintonía; propaganda y documentos; marcas de facción; tema `campo.tres`; retrato del Ingeniero a 64×64 (cuantizado) |
| **Rechazado** | Estilo isométrico prerenderizado (#3, #4; `sala_*.png` de `assets/fondos/`); escala 24×32 (ART-D07); Cartógrafo 48×80 y Confinado 192×132 de ART-REV-01 (conservados como biblioteca en #37); lecturas «espécimen» y «guardián» del jefe (NAR-D12) |
| **Pendiente** | Paletas por facción; sello del Instituto SIA de Competencias; rostros de PER-03/04/06/07 y de PER-02 (sin rostro por decisión DEC-04); objetos OBJ-01/05/06 y DOC-04; wordmark y paletas ampliadas (ART-D15); pantalla de Sintonía sin aparato (ART-D16); utilería en píxel nativo; sprites de los cuatro secundarios; doce figuras de ART-ENM-01 (reserva, ART-D14) |

El detalle por recurso está en la [matriz de trazabilidad](07-matriz-trazabilidad.md).

## 5. Diferencias que necesitan decisión (no se resuelven aquí)

1. **Retratos vs. lenguaje de píxel** → P-03.
2. **Fondos isométricos aún referenciados** → P-04.
3. **Iconos blancos de game-icons.net vs. identidad steampunk y atribución** → P-05.
4. **Ingeniero vs. Cartógrafo A** como nombre del mismo personaje → P-02.
5. **Exterior de Chanty fuera del lenguaje de píxel nativo** (aprobado) → P-06: cómo se coordina la escala de los sprites sobre él.
6. **Aparato de Sintonía** (ART-D16) → P-07.
