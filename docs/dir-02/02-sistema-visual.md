# 02 · Sistema visual maestro (Fase 2)

Especificación operativa para todos los agentes. Convención de estado de cada valor:

- **`APR`** ya aprobado por Mateo (se cita su ID; no se toca).
- **`OBS`** observado en un recurso aprobado o en uso; sirve de referencia, no de norma nueva.
- **`PRP`** propuesto por DIR-02. **Requiere validación visual (VV)**: muestra a tamaño real en Godot, revisada por Mateo, antes de producir en lote.

## 0. Orden de autoridad

1. Decisión expresa de Mateo en [08](../matnichan/08-decisiones.md).
2. **La referencia visual original** (lámina, maestro o sprite aprobado) sobre su descripción en texto.
3. DIR-01 v1.0 ([04-arte](../matnichan/04-arte.md)).
4. Este documento.

Si un agente detecta que una descripción textual contradice la imagen que describe, **obedece a la imagen** y abre un hallazgo en [09](09-revision-muestras.md).

### 0.1 Niveles de aprobación

Una misma pieza puede estar aprobada en un nivel y abierta en otro. DIR-02 los separa para no dar por resuelto lo que solo funciona:

| Nivel | Significa | Quién lo fija | Qué permite |
|---|---|---|---|
| **C · Concepto** | Mateo aprobó el diseño (lámina, maestro, decisión) | Mateo | Es la referencia visual obligatoria |
| **F · Funcional histórico** | El recurso entró en la candidata `cf9ffb7` y su entrega se aprobó como funcional (acta 10-dic: «La aprobación es creativa, no certifica recursos definitivos ni pruebas técnicas») | Mateo, acta | Mantenerlo en el juego y poder volver a él. **No certifica fidelidad al concepto** |
| **D · Artístico definitivo** | El recurso supera la comparación lado a lado con su referencia obligatoria, los criterios de aceptación de §7 y la aprobación expresa de Mateo después de DIR-02 | Mateo | Cerrar la homologación del recurso |

Estado vigente: **ninguna pieza tiene nivel D.** El Cartógrafo A y El Confinado B tienen C y F; su D está **abierto**. Los códigos `APR`, `PRV`, `PRP`… de [08-decisiones](../matnichan/08-decisiones.md) no cambian; esta tabla los complementa.

## 1. Lenguaje visual

**Idea rectora.** Un JRPG clásico de 16 bits dibujado a mano, ambientado en una infraestructura monumental, industrial y envejecida que alguien sigue usando. Referencias aprobadas (ART-D03, `APR`): Toriyama y Chrono Trigger para personajes, Metal Gear para la lectura funcional de la interfaz, Octopath Traveler **solo** para la luz.

### 1.1 Pixel art

| Regla | Valor | Estado |
|---|---|---|
| Vista | 3/4 de corte lateral, estilo JRPG. Nada de isométrico | `APR` ART-D01 / D02 |
| Resolución lógica | 320×180, escala entera ×4 a 1280×720, filtro Nearest | `APR` ART-D01 |
| Exterior oficial | 640×360 y ×2 (mapa de Chanty) | `APR` ART-D08 |
| Mosaico | 16×16 | `APR` |
| Escala | Siempre entera. Prohibido escalar sprites a valores fraccionarios o rotarlos con interpolación | `PRP` |
| Alfa | Binario en sprites y utilería (sin semitransparencia). El suavizado vive en la luz/shader, no en el dibujo | `OBS` (ambos sprites aprobados tienen 0 px semitransparentes) |
| Paleta de actor | Cuantizada y fija. Ambos sprites aprobados usan **14 colores** | `OBS`; tope por actor: `PRP`, valor sujeto a VV |
| Rampa de material | Hasta 6 tonos; sombra azul violácea, luz arena | `APR` DIR-01 |
| Contorno | Selectivo. Oscuro y casi negro (`#251F28` el del Cartógrafo; `#29292D` el del Confinado) en el borde exterior de la silueta | `OBS` |
| Tramado | Solo en transiciones | `APR` DIR-01 |
| Remuestreo | Una imagen no se *reduce* sin más a la rejilla final: el resultado debe pasar las comprobaciones de §7 (paleta fija, sin suavizado, rejilla nativa). El remuestreo por sí solo no basta | `PRP` |
| Reconstrucción procedimental | **Prohibida** como sustituto de la producción artística: personajes dibujados con polígonos, elipses o primitivas por script (§7) | Directriz de dirección |

### 1.2 Identidad material

| Eje | Cómo se ve | Fuente |
|---|---|---|
| Steampunk | Latón, cobre, bobinas, manómetros, agujas, válvulas, correas de cuero, lona. Cada máquina muestra **una pieza de servicio reconocible** | DIR-01; Cartógrafo A; Confinado B |
| Industrial | Tuberías, rejillas, franjas de peligro, placas con número, cableado visto | ART-PROD-01 (`contencion.png`) |
| Brutalista | Hormigón monolítico, masas grandes y modulares, poca ornamentación, grandes planos con desgaste localizado | DIR-01 («monumental y modular») |
| Postapocalíptico | Vegetación que recupera la infraestructura, reparaciones visibles (parches, remaches), carteles deteriorados. **Ningún** icono de Fallout ni de otras IP | `APR` ART-D01; derechos |

**Desgaste con intención:** se concentra donde una mano apoya, un cable oscila o se acumula agua.

### 1.3 Jerarquía visual

Orden de lectura de mayor a menor: **1)** actor controlable y amenaza activa · **2)** objeto interactivo y foco de teclado · **3)** datos de estado (HUD) · **4)** escenario · **5)** ambiente (vapor, polvo, luz difusa).

- Reparto de masas 60/30/10 (base/secundario/acento) en cada plano (`APR` DIR-01).
- El acento cálido (ocre/amarillo) está **reservado** a lo que el jugador puede usar o a lo que lo amenaza. No se gasta en decoración.
- Un actor siempre debe separarse del fondo por valor (claro sobre oscuro o al revés), no solo por tono. Comprobar a escala de grises.
- La interfaz no compite con el escenario: va sobre placas estables y deja libre el 70 % central de la escena.

## 2. Paletas

### 2.1 Paleta base DIR-01 v1.0 (`APR`)

| Rol | Hex |
|---|---|
| Carbón (fondo, sombra, perfil) | `#252A25` |
| Acero | `#697A73` |
| Oliva | `#646E48` |
| Arena | `#BBA982` |
| Óxido | `#956449` |

Marca comercial SIA: `#29362C` · `#526B42` · `#A1BF82` · `#D6CBB0`. Sello UTOPIA: `#402B2A` · `#984638` · `#B47762`. Material del Confinado B: `#77735B` · `#BE8B43` · `#C4844E` · `#DDC79A`.

### 2.2 Paleta por personaje (observada en los sprites aprobados)

| Personaje | Colores dominantes medidos | Uso |
|---|---|---|
| Ingeniero (Cartógrafo A) | Las 14 tintas exactas: `#251F28` (contorno/sombra), `#353447`, `#52516A` (pantalón), `#594330`, `#85522E` (cuero y botas), `#504F39`, `#85734B` (chaqueta), `#AB916C`, `#BF805A`, `#F3BC85` (piel), `#C18336`, `#F0BF60` (casco y puños), `#E2E6CF`, `#9DAAAA` (gafas y metal) | `OBS`. Casco amarillo = acento exclusivo del protagonista |
| Confinado B | Las 14 tintas exactas: `#29292D` (contorno), `#454940`, `#505445`, `#515748`, `#676951`, `#92937A` (piel), `#6F5740`, `#72594B`, `#AB834F`, `#DFB06B` (lona), `#B37A49` (cobre), `#C5B999`, `#EED197` (tela y esfera), `#ECBD60` (ojo) | `OBS`. Ocre de la lona + cobre = acento exclusivo del jefe |

Un personaje nuevo **no puede reutilizar el amarillo del casco ni el ocre-cobre de la lona** como color principal.

### 2.3 Paleta por escenario

| Escenario | Luz / identidad | Medido en | Estado |
|---|---|---|---|
| Almacén | Ámbar | `parejas/almacen_3_4.png` | `APR` (DIR-01) |
| Laboratorio | Verde y azul | `art_prod_01/laboratorio.png`: acero `#344444` / `#445454`, luz `#748C7C` | `APR` (DIR-01) |
| Contención | Rojo de emergencia | `art_prod_01/contencion.png`: rosa-óxido `#94746C`, acero `#443C3C` | `APR` (DIR-01) |
| Fondo de pantalla negro azulado común | `#0C141C` | ambos 320×180 | `OBS` |
| Exterior | Arena / ocre del mapa de Chanty | `mapa_exterior/` | `APR` ART-D08 |

### 2.4 Paleta por institución y facción

| Entidad | Identidad cromática | Estado |
|---|---|---|
| SIA | Oliva y crema con latón: `#536A49` (emblema), `#D6CBB0` (papel). Luz cálida de ventanilla | `APR` (emblema) · luz `OBS` de la lámina de instituciones |
| UTOPIA | Terracota y cobre: `#92463E` (emblema), `#B47762`. Luz de pasillo rojizo | `APR` (emblema) · luz `OBS` de la lámina |
| Aislados | Poncho tejido y hoz: ciruela `#6B4F73` · `#9C8AA5` | `PRP` · VV (v2) |
| Custodios | Delantal de archivo, llaves: azul tinta `#3F5F6B` · `#8FB0B5` | `PRP` · VV (v2) |
| Recuperadores | Mono remendado, taller: azul de mono `#4C6A9A` · `#C9CED6` | `PRP` · VV (v2) |
| Restauradores | Uniforme y antena: verdín `#3E8079` · `#C7B24A` (ajustar frente al acero base) | `PRP` · VV (v2) |

> **Corrección.** La v0.1 proponía tonos «naturales» de los materiales. **Fallaban la separación de color** (p. ej. el cobre de Restauradores a ΔE 1,1 del cobre del Confinado). Se sustituyen por v2, que separa por tono. Los números y la v1 descartada están en [11 §3](11-comparativa-retratos-iconos-paletas.md#3-paletas-de-facciones).

Las cuatro láminas de facciones (`art-nar-01/originales/facciones.png`) son **dibujos a línea sin color** y las marcas SVG son monocromas `#262C29`. Los hex de facción son, por tanto, **propuesta derivada de los materiales dibujados**, no una decisión. Mantener separados SIA (verde) y UTOPIA (rojo) de las facciones de supervivientes.

### 2.5 Paleta de estados de interfaz (observada en `campo.tres`, `OBS`)

| Estado | Fondo | Borde / acento |
|---|---|---|
| Placa | `#1B2524` al 97 % | superior `#BD9157` |
| Control normal | `#2E3D3B` | izquierdo `#7A8C75` |
| Control activo / hover | `#4A5745` | izquierdo `#FAC770` |
| Foco de teclado | sin relleno | contorno `#FAC770` de 2 px |
| Barra llena / vacía | `#ABC28F` / `#1A1F1C` | — |
| Texto | `#EBE6D1` | — |

Estados que **aún no existen** y se piden en el [contrato de UI](03-contrato-ui.md): deshabilitado, alerta, error, éxito, no leído, bloqueado. `PRP` · VV.

## 3. Proporciones, rejillas y densidad de píxel

| Recurso | Rejilla | Pivote | Estado |
|---|---|---|---|
| Ingeniero (Cartógrafo A) | 24×40 | (12,40), centro entre botas | `APR` ART-D06 |
| Confinado B | 56×66 | (28,66) | `APR` ART-D13 |
| Retrato Sintonía | 64×64; 96×96 en ampliación | ojos alineados entre expresiones | `APR` ART-D11 |
| Interior de exploración | 320×180, mosaico 16, muro de 3 mosaicos + 1 de cubierta | esquina superior izquierda | `APR` DIR-01 |
| Exterior | cuatro piezas de 1344×756 (mapa de Chanty) | origen de cada pieza | `APR` ART-D08 |
| Lienzo de UI | 1280×720 (= 320×180 ×4) | — | `APR` DIR-01 |
| Secundarios (cuatro) | **sin sprite**; pendiente | — | `PRP` |

**Proporciones.** Altura del Ingeniero = 40 px = **2,5 mosaicos**; el Confinado de 66 px ≈ **1,65 × el Ingeniero**. Ese cociente (visible en `referencia-v1.png`) es el patrón: la amenaza se ve más grande sin salir de la escena.

**Densidad de píxel.** Todo lo que comparta pantalla comparte **el mismo tamaño de píxel en pantalla** (×4 en interiores). Un recurso dibujado a otro múltiplo (por ejemplo a ×2 dentro de una escena a ×4) mezcla densidades y es el defecto que ART-REV-01 produjo al duplicar rejillas. La excepción vigente es el exterior de Chanty (×2 sobre 640×360), que no se mezcla con interiores en la misma imagen.

> **No se fija ninguna resolución nueva** en este documento. Las rejillas de secundarios, objetos, VFX o escenarios nuevos se **proponen en cada contrato** y quedan en `PRP` hasta VV.

## 4. Tipografía, iconografía y señalética

### 4.1 Tipografía

| Rol | Familia | Estado |
|---|---|---|
| Títulos y acciones | Barlow Condensed SemiBold | `APR` (alcance del acta 10-dic) |
| Datos, frecuencia, lectura | IBM Plex Mono Medium | `APR` (ídem) |
| Tamaños base | 23 px (cuerpo), 15 px (lectura mono), sobre lienzo 1280×720 | `OBS` `campo.tres` |
| Wordmark MATNICHAN y tipografías de marca | — | `PRP` (ART-D15): **no** se aprueba aquí |

Reglas: sin sombra ni contorno de color en texto de datos; texto largo debe probarse con 40–60 % más de caracteres (idiomas y rótulos); nunca por debajo de 15 px en 1280×720.

### 4.2 Iconografía

- Iconos de utilería y estado: dibujados en rejilla nativa, en **una sola familia** (misma resolución, mismo grosor de contorno y misma regla de luz). La familia concreta está en el [contrato 05](05-contrato-objetos.md).
- Cada icono explica su uso por su **forma** (DIR-01); si requiere texto para entenderse, el diseño no está terminado.
- Silueta legible en monocromo a su tamaño de uso.
- No mezclar iconos de bibliotecas externas con el set propio dentro de una misma pantalla (hoy sí se mezcla: ver auditoría §3.5).

### 4.3 Señalética

La señalética distingue **instituciones por forma y texto** (DIR-01):

| Código | Forma | Ejemplo |
|---|---|---|
| SIA | Tres nodos alrededor de un **centro vacío** (Enlace); rótulos redondeados, texto amable | cartel P08 «abastecimiento», pantallas de ventanilla |
| UTOPIA | Simetría radial con **centro compartido** (Cuota); rótulos de ticket y número de turno | tickets numerados 041, 042, 043 |
| Instalación | Placa con número de instalación y franja de peligro ámbar/negra | `compuerta_03.png`, `placa-lab.png` |
| Emergencia | Rojo de Contención, triángulo de aviso, botiquín | `aplicacion-contencion.jpg` |

**INC-17:** UTOPIA es **centro compartido**, no «centro lleno».

## 5. Identidad instrumental de SIA y UTOPIA

Un «instrumental» es cómo se ve y se oye lo que cada IA usa para dirigirse al jugador. Se recupera de las láminas de aparatos e instituciones (`art-nar-01/originales/aparatos.png`, `instituciones.png`) y del contraste sonoro aprobado (PR #27).

| | **SIA** | **UTOPIA** |
|---|---|---|
| Idea | Asistencia **individual**, amable, comercial | Asignación **colectiva**, turnos, cuota |
| Forma | Pantallas CRT redondeadas, carcasas crema con verde oliva, tres luces / tres puntos | Ruedas y diales radiales, relojes de turno, ventanillas en fila |
| Material | Latón pulido, crema, tuberías de cobre rojizo, plantas | Ladrillo/terracota, cobre, latón, vitrales |
| Color | Oliva `#536A49` + crema `#D6CBB0` | Terracota `#92463E` + cobre `#B47762` |
| Interfaz en pantalla | Fondo oscuro con texto verde cálido; tres puntos de «estoy escuchando» | Dial radial con aguja; número de turno |
| Voz visual | Cartel invitador, papel y sellos de servicio | Ticket numerado, formulario |
| Sonido | Según PR #27 (contraste SIA/UTOPIA `APR`) | Ídem |

Reglas de aplicación:

- Una pieza de SIA **nunca** usa radialidad ni la terracota de UTOPIA como acento; una pieza de UTOPIA nunca usa tres nodos ni el oliva de SIA como base.
- Las dos IA no tienen rostro. Su presencia (PER-03, PER-07) se resuelve con instrumental, no con retrato (`PRP`).
- **Refugio 07 sin rostro** (DEC-04 `APR`): se representa con frecuencia y señal. No dibujar silueta, mano ni retrato.
- El **Medidor de campo** (COM-03 `APR`) es el instrumento **del jugador**, de familia humana (lona, latón, correa), y es el único aparato que puede pertenecer al Ingeniero.

## 6. Relación entre personajes, escenarios e interfaz

1. **El personaje fija la escala del mundo.** El Ingeniero de 40 px dicta el tamaño de puertas, mobiliario y paso.
2. **El escenario fija la paleta de luz.** Los actores no cambian su paleta: la luz del lugar los modula con `CanvasModulate` y luces locales (en Compatibility). Un actor jamás se re-colorea por escenario.
3. **La interfaz respeta ambos.** Usa la paleta de estados de §2.5 y no introduce un color de acento que ya pertenezca a un actor (amarillo del casco, ocre-cobre del Confinado).
4. **Los efectos** (dados, PV, energía, foco) quedan fuera de vibraciones y destellos (DIR-01).
5. Probar siempre con efectos apagados: la lectura debe sobrevivir.

## 7. Criterios de producción con herramientas generativas

**Directriz de dirección (vigente).** La producción **directa** de sprites con ImageGen u otras herramientas generativas adecuadas **está permitida**, siempre que el resultado supere los criterios de aceptación de esta sección. La **reconstrucción procedimental de personajes mediante polígonos no está permitida** como sustituto de la producción artística.

| Permitido | Condición |
|---|---|
| Generar directamente un sprite o una hoja de sprites | Cumplir **todas** las comprobaciones de abajo y registrar herramienta, versión, prompt completo y referencias de entrada |
| Usar una lámina o un maestro como referencia de entrada | La referencia visual obligatoria del recurso manda sobre su descripción (§0) |
| Limpieza y redibujado a mano sobre el resultado generativo | Se documenta qué se tocó |
| Reducir un maestro a la rejilla nativa | Solo si el resultado pasa las comprobaciones 2 a 4 (paleta, alfa, sin suavizado). El remuestreo por sí solo no basta |

| Prohibido | Por qué |
|---|---|
| **Reconstruir personajes con polígonos, elipses o primitivas por script** y presentarlos como producción artística | Dirección. Es el origen de la divergencia del Confinado (`tools/arte/confinado.py`, ver [01 §3.2](01-auditoria.md#32-el-confinado--assetsart_enm_02confinadopng)) |
| Pedir a la herramienta que «reinterprete» o «mejore» un personaje aprobado | ART-REV-01 |
| Cambiar la rejilla «para mayor detalle» sin validación visual | ART-REV-01 |
| Usar la hoja de Lucca, Fallout, Metal Gear u otras IP como entrada | Solo estudio (11-derechos) |

> Las herramientas de script **sí** valen para tareas mecánicas que no dibujan al personaje: recortar, alinear al pivote, empaquetar atlas, generar `SpriteFrames`, medir colores y comprobar criterios.

**Comprobaciones de aceptación de un recurso de píxel (todas obligatorias):**

1. Dimensiones iguales a la rejilla del contrato.
2. Alfa binario (0 px semitransparentes).
3. Nº de colores ≤ tope del contrato; todos dentro de la paleta del actor.
4. Sin suavizado: ningún borde con colores intermedios inexistentes en la paleta.
5. Pivote y celdas constantes entre cuadros.
6. Legibilidad a ×4 sobre el fondo real y en escala de grises.
7. **Semejanza con la referencia obligatoria, lado a lado**: silueta, proporciones, postura, cabeza, material y color reconocibles sin rótulo. Cada rasgo no negociable del contrato se marca presente o ausente.
8. Ficha de procedencia: autor/herramienta, referencias, prompt, licencia, commit.
9. **Origen**: no es resultado de reconstrucción procedimental con polígonos.

Superar 1–9 abre el camino a la aprobación; **no la sustituye**. El nivel D de [§0.1](#01-niveles-de-aprobación) lo concede Mateo.
