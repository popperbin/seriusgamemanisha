# 04 · Contrato de personajes y sprites

**Destinatario:** Astra · **Consulta:** Antigravity (marcas de sonido) y Nicolain (reglas del combate) · **Aprueba:** Mateo.
**Regla cero:** los conceptos aprobados **no se reinterpretan**. La referencia visual original manda sobre su descripción en texto y sobre el sprite actual; cualquier cambio de diseño exige una pregunta a Mateo ([ART-REV-01](01-auditoria.md#2-qué-se-rompió-en-art-rev-01-pr-37)).

**Estado de homologación (revisión de dirección).** El **Cartógrafo A** y **El Confinado B** tienen concepto (C) y aprobación funcional histórica (F), pero **su aprobación artística definitiva (D) está abierta** ([02 §0.1](02-sistema-visual.md#01-niveles-de-aprobación)). **No se consideran resueltos.** Un sprite que está en el juego no es, por eso, el sprite correcto.

**Método de producción:** permitida la generación directa con ImageGen u otra herramienta adecuada si el sprite supera los criterios de [02 §7](02-sistema-visual.md#7-criterios-de-producción-con-herramientas-generativas). **Prohibida** la reconstrucción procedimental con polígonos.

## 1. Ficha por personaje

| ID | Personaje | Referencia visual (prevalece sobre el texto) | Rejilla y pivote | Estado |
|---|---|---|---|---|
| PER-01 | **Ingeniero** (diseño: Cartógrafo A). Rótulo del jugador «Ingeniero»; el nombre es `RSV` (DEC-03) | `art-char-01/a_cartografo.png`; figura de 24×40 en la lámina del Confinado (`0d93324`) | **24×40**, pivote (12,40) | C ✔ · F ✔ · **D abierto** |
| ENM-09 = PER-05 | **El Confinado** (concepto B) | **Obligatoria:** sprite de combate (mitad inferior) de `art-enm-01/confinado.png` en `0d93324`. Apoyo: vistas de frente, perfil y tres cuartos de la misma lámina | **56×66**, pivote (28,66) | C ✔ · F ✔ · **D abierto** (no cumple la referencia) |
| PER-08 | Remedios Quispe | `retratos-maestro.png` (arriba izq.) | Retrato 64×64 / 96×96 | `APR` retrato; sprite `PRP` |
| PER-09 | Aurelio Paz | ídem (arriba der.) | ídem | ídem |
| PER-10 | Nélida «Tuerca» Rojas | ídem (abajo izq.) | ídem | ídem |
| PER-11 | Iván Soto | ídem (abajo der.) | ídem | ídem |
| PER-02 | Voz de Refugio 07 | — | **sin rostro** (DEC-04) | `APR` |
| PER-03 / PER-07 | Presencia de SIA / UTOPIA | — | instrumental, no retrato (02 §5) | `PRP` |
| PER-04 | Señal desconocida | `art-nar-01/desconocida.png` | señal, no figura | `PRP` |
| PER-06 | Un rostro por facción (DEC-17 `APR`) | `facciones.png` (línea, sin color) | retrato 64×64 | `PRP` |

> **P-02.** El catálogo trata Ingeniero y Cartógrafo como el mismo personaje. Se usa «Ingeniero (Cartógrafo A)» hasta que Mateo confirme el rótulo en documentos.

## 2. Ingeniero (Cartógrafo A) · 24×40

**Homologación abierta.** El sprite funcional se conserva en el juego mientras tanto. Rasgos por validar a ×4 contra la lámina: rostro y expresión, medidor de cadera, guantes, antena. La comparación está en [01 §3.1](01-auditoria.md#31-cartógrafo-a--assetsart_char_01cartografoaccionespng).

Rasgos **no negociables** (los que definen su silueta en ART-CHAR-01 y que ya están en el sprite):

1. Casco amarillo con gafas elevadas.
2. Antena de cobre asimétrica sobre la mochila.
3. Chaqueta oliva con puños ocre arremangados; pantalón azul marino; botas marrones.
4. Mochila de lona con rollo transversal.
5. Medidor de campo en la cadera: continuidad con Sintonía (COM-03).

| Requisito | Valor |
|---|---|
| Hoja y SpriteFrames | `assets/art_char_01/cartografo/` (existentes; se conservan en el juego mientras la homologación esté abierta). Una sustitución se produce **primero como muestra** de un cuadro |
| Tintas | Las 14 de 02 §2.2; añadir tintas solo con VV |
| Ciclos existentes | 14 (reposo ×4 rumbos, caminar ×4, radio, interacción, sorpresa, victoria, daño, derrota) |
| Ciclos que **podrían** hacer falta | Los que pida el capítulo 2 (p. ej. encuentros sin combate, DEC-21). Cualquiera nuevo se pide como **muestra de 1 ciclo** y espera aprobación |
| Cambios de equipo (mochila abierta, radio en mano) | Variantes de la misma hoja, mismas celdas y pivote |

## 3. El Confinado · 56×66

**Homologación abierta.** El sprite de la candidata no sigue la referencia obligatoria. La diferencia está medida en [01 §3.2](01-auditoria.md#32-el-confinado--assetsart_enm_02confinadopng) y se resume aquí como **rasgos no negociables** que un sprite nuevo debe mostrar, tomados del **sprite de combate de la lámina `0d93324`**:

| Rasgo no negociable | Qué debe verse |
|---|---|
| Postura | Encorvada y ancha: torso adelantado, cabeza baja, piernas separadas; la caja es casi tan ancha como alta |
| Cabeza | Cara oscura bajo **mechones claros** de tela; ojo amarillo redondo |
| Lona | Gran triángulo ocre angular que cruza el pecho |
| Brazo | Largo y pesado, en diagonal hacia el suelo, con abrazadera y **«C» de cobre** abierta |
| Manómetro | Esfera grande de marfil con aro de cobre sobre la espalda |
| Pantalón | Beige con parches y rodillas marcadas (visible en la referencia de combate) |
| Origen ambiguo | Nada que confirme qué era (DEC-19, RSV-06): ni rostro humano ni voz |

| Requisito | Valor |
|---|---|
| Rejilla y pivote | **56×66**, (28,66): no cambian (ART-D13). Si la caja ancha de la referencia no cabe, es una **pregunta para Mateo**, no un cambio de rejilla |
| Tintas | Tope de 14 salvo VV; paleta de [02 §2.2](02-sistema-visual.md#22-paleta-por-personaje-observada-en-los-sprites-aprobados) como punto de partida, ajustable a la referencia (piel `#77735B`, lona `#BE8B43`, cobre `#C4844E`, esfera `#DDC79A`) |
| Animaciones | Las nueve existentes (reposo 4, preparación 3, ataque 4, daño 3, defensa 3, impulso 3, derrota 4, victoria 3, retirada 4). **Los tiempos y marcas se conservan** ([06](06-contrato-animacion-audiovisual.md)) para no romper el audio |
| Método | Generación directa permitida si pasa [02 §7](02-sistema-visual.md#7-criterios-de-producción-con-herramientas-generativas); **la comprobación 7 (semejanza lado a lado con el sprite de combate de `0d93324`) es bloqueante** |
| Muestra primero | **Un cuadro de reposo** a 56×66 sobre el fondo de Contención, a ×4, junto al sprite actual y a la referencia. Sin aprobación de Mateo no se anima |
| Diferencia ya aprobada | **Ninguna.** La v0.1 daba por aprobado el pantalón fundido con la piel; no lo está |

## 4. Personajes secundarios (DEC-22, DEC-17)

Cuatro retratos **aprobados**; **ningún sprite existe**. Si Mateo pide sprites (P-08), cada uno se produce así:

1. **Una muestra** de reposo frontal, a la rejilla propuesta de **24×40** (la del protagonista, para que convivan en escena). Dimensión definitiva: VV.
2. Misma regla de 14 colores como máximo y contorno oscuro de 02 §1.1.
3. Rasgo identificador por **accesorio y silueta**, no por cara: poncho tejido y trenza (Remedios), chaleco y gafas redondas (Aurelio), mono con llave inglesa (Tuerca), chaqueta oliva con cables al cuello (Iván).
4. Su paleta no reutiliza el amarillo del casco ni el ocre-cobre del jefe. Ojo: la chaqueta de Iván es oliva como la del Ingeniero; debe diferenciarse por el cuello de cables y la silueta, no por tinta.

## 5. Retratos de Sintonía

| Requisito | Valor |
|---|---|
| Tamaños | 64×64 estándar, 96×96 ampliación (`APR`) |
| Alineación | Ojos a la misma altura entre expresiones de una persona; recorte cuadrado |
| Identidad | Los maestros de `retratos-maestro.png` mandan |
| **Tratamiento de píxel** | **Abierto** (P-03). Hasta que Mateo decida, los retratos entregados siguen vigentes. Cualquier retrato nuevo usa el mismo tratamiento que los cuatro existentes para no mezclar |
| Refugio 07, SIA, UTOPIA | Sin retrato: señal / instrumental |

## 6. Matriz de poses mínima (para cualquier personaje nuevo)

Frente · perfil · espalda · reposo · movimiento · reacción (daño/sorpresa) · cierre (derrota/victoria). Silueta distinta por pose **sin leer la cara** (criterio de ART-CHAR-01).

## 7. Entregable y criterio de aceptación

| Entregable | Criterio |
|---|---|
| PNG RGBA de hoja con alfa binario | Dimensiones = rejilla; pivote constante; ≤ 14 tintas |
| `SpriteFrames` (`.tres`) | FPS o ms por cuadro explícitos; nombres en minúsculas (`art_xxx_nn/personaje.tres`) |
| Fotogramas separados + maestro editable | Maestro con capas; conservado en rama, no en el paquete del juego |
| Escena de reproducción | F6 muestra todos los ciclos en bucle sobre fondo real |
| Comparación lado a lado con la referencia | Silueta reconocible sin rótulo; rasgos no negociables presentes |
| Ficha de procedencia | Autor/herramienta, referencias, prompt, licencia, commit |
