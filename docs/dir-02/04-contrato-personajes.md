# 04 · Contrato de personajes y sprites

**Destinatario:** Astra · **Consulta:** Antigravity (marcas de sonido) y Nicolain (reglas del combate) · **Aprueba:** Mateo.
**Regla cero:** los personajes aprobados **no se reinterpretan**. Su concepto y su sprite son la referencia; cualquier cambio exige una pregunta a Mateo, no una propuesta nueva ([ART-REV-01](01-auditoria.md#2-qué-se-rompió-en-art-rev-01-pr-37)).

## 1. Ficha por personaje

| ID | Personaje | Referencia visual (prevalece sobre el texto) | Rejilla y pivote | Estado |
|---|---|---|---|---|
| PER-01 | **Ingeniero** (diseño: Cartógrafo A). Rótulo del jugador «Ingeniero»; el nombre es `RSV` (DEC-03) | `art-char-01/a_cartografo.png` | **24×40**, pivote (12,40) | `APR` |
| ENM-09 = PER-05 | **El Confinado** (concepto B) | `art-enm-01/confinado.png` | **56×66**, pivote (28,66) | `APR` |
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

Rasgos **no negociables** (los que definen su silueta en ART-CHAR-01 y que ya están en el sprite):

1. Casco amarillo con gafas elevadas.
2. Antena de cobre asimétrica sobre la mochila.
3. Chaqueta oliva con puños ocre arremangados; pantalón azul marino; botas marrones.
4. Mochila de lona con rollo transversal.
5. Medidor de campo en la cadera: continuidad con Sintonía (COM-03).

| Requisito | Valor |
|---|---|
| Hoja y SpriteFrames | `assets/art_char_01/cartografo/` (existentes; **no se rehacen**) |
| Tintas | Las 14 de 02 §2.2; añadir tintas solo con VV |
| Ciclos existentes | 14 (reposo ×4 rumbos, caminar ×4, radio, interacción, sorpresa, victoria, daño, derrota) |
| Ciclos que **podrían** hacer falta | Los que pida el capítulo 2 (p. ej. encuentros sin combate, DEC-21). Cualquiera nuevo se pide como **muestra de 1 ciclo** y espera aprobación |
| Cambios de equipo (mochila abierta, radio en mano) | Variantes de la misma hoja, mismas celdas y pivote |

## 3. El Confinado · 56×66

| Requisito | Valor |
|---|---|
| Hoja y SpriteFrames | `assets/art_enm_02/` (existentes) |
| Tintas | Las 14 de 02 §2.2 |
| Nueve animaciones aprobadas | reposo (4 cuadros), preparación (3), ataque (4), daño (3), defensa (3), impulso (3), derrota (4), victoria (3), retirada (4) |
| Rasgos no negociables | Manómetro, cabestrillo ocre, abrazadera abierta en «C», cabeza vendada, bípedo encorvado |
| **Ambigüedad de origen** | No se dibuja nada que confirme qué era (DEC-19, RSV-06): ni rostro humano, ni voz, ni identificación |
| Diferencia ya aprobada | Pantalón fundido con la piel (02 · auditoría §3.2). **No** reintroducir el pantalón beige |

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
