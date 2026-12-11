# 10 · Revisión de UI-REV-02 (PR #41)

**Objeto:** muestras de Astra en [PR #41](https://github.com/popperbin/seriusgamemanisha/pull/41), rama `arte/ui-rev-02`, commit `774ba5a`, sobre `cf9ffb7`. Se revisaron las **16 capturas a 1280×720** de `docs/ui-rev-02/capturas/` y el README del PR. **No se ejecutó la escena**: el juicio es sobre las capturas. Lo que no se ve en ellas se pide como captura nueva, no se supone.
**Qué se evalúa:** coherencia visual (con DIR-01 y [02](02-sistema-visual.md)), jerarquía y experiencia de usuario. La aprobación de qué vistas pasan a interfaces oficiales es de Mateo (el PR lo pide expresamente).
**Gravedad:** *Bloqueante* contradice algo `APR` · *Mayor* rompe el lenguaje o la lectura · *Menor* pulido.

## 1. Veredicto resumido

| Pantalla | Mejora frente a la base | Pendiente principal |
|---|---|---|
| Exploración y HUD | Sí: foco inicial en Radio, cifra y barra en la misma fila | Minimapa ilegible (UI-01, UI-02) |
| Mochila | Sí: cuadrícula con foco individual y ficha | Iconos blancos de otra familia; sin captura de mochila vacía (UI-05, UI-06) |
| Contención | Sí: marcos separan a los dos combatientes | Instrucciones en el mínimo; sprite del jefe (UI-07 a UI-09) |
| Registro de radio | Sí: foco en la primera transmisión; contadores | Texto de contadores pequeño (UI-10) |
| Sintonía | Placa estable y lectura mayor | Ilustraciones sobre rectángulos crema; sprite a otra densidad (UI-11, UI-12) |
| Resto del recorrido (no rediseñado) | — | Victoria/derrota, ortografía, Laboratorio (UI-13 a UI-17) |

La **biblioteca de componentes** (`instrumentos.gd`, derivada de `campo.tres`) va en la dirección de [03](03-contrato-ui.md): placa, borde, foco, estados de botón, barra, ranura y lectura comparten tema. No se revisó su código.

## 2. Hallazgos

### Coherencia visual

| ID | Hallazgo | Evidencia | Gravedad | Recomendación | Para |
|---|---|---|---|---|---|
| UI-11 | **Ilustraciones sobre rectángulos crema opacos.** El aparato de Sintonía, el emblema SIA y el retrato del Ingeniero se pegan con su fondo crema sobre la placa oscura. Es lo más claro de la pantalla y compite con el texto | `sintonia-*.png`, `epilogo.png`, `menu.png` | Mayor | Alfa limpio o marco de placa que integre la ilustración; o aplicar ART-D16 (sin aparato) si Mateo lo aprueba | Astra |
| UI-12 | **El Ingeniero aparece a una densidad de píxel distinta.** En Sintonía, victoria, derrota y epílogo se ve el sprite de 24×40 a ×1 o ×1,5, junto a texto a 1280×720 y a retratos a otra escala. Rompe [02 §3](02-sistema-visual.md#3-proporciones-rejillas-y-densidad-de-píxel) | `sintonia-despues.png`, `victoria.png`, `derrota.png`, `epilogo.png` | Mayor | Mostrarlo a ×4 o no mostrarlo; un sprite decorativo sin función no compensa mezclar densidades | Astra |
| UI-05 | **Iconos de la mochila siguen siendo la familia A** (blancos, game-icons.net). Conviven con la placa steampunk y con el emblema SIA | `mochila-despues.png` | Mayor | Pendiente de P-05; ver [11](11-comparativa-retratos-iconos-paletas.md#2-iconografía) | Mateo / Astra |
| UI-15 | **Ámbar con dos funciones.** Títulos en ámbar y foco en ámbar vivo: en la mochila ambos coinciden en la misma zona y cuesta distinguir qué se puede activar. Contradice [03 §3](03-contrato-ui.md#3-reglas-de-composición) (ámbar reservado a foco/acción) | `mochila-despues.png`, `radio-despues.png` | Menor | Títulos en crema o en el ámbar de borde de placa `#BD9157`; foco en `#FAC770` | Astra |
| UI-13 | **Laboratorio mantiene el fondo isométrico descartado** (ART-D02 / INC-11) y el texto de ayuda compite con las líneas de la credencial; la tarjeta de referencia es ilegible a su tamaño | `laboratorio.png` | Mayor | Fuera del alcance de UI-REV-02; se registra para P-04. Ayuda sobre placa opaca | Astra / Nicolain |

### Jerarquía

| ID | Hallazgo | Evidencia | Gravedad | Recomendación | Para |
|---|---|---|---|---|---|
| UI-01 | **Minimapa demasiado pequeño**: sus destinos numerados no se leen a 1280×720 (el propio PR lo admite al reducir la ventana) | `exterior-despues.png` | Mayor | Probar un tamaño mayor o destinos con icono de la instalación, no solo cifra | Astra |
| UI-02 | **Barras sin pista visible.** Tras el cambio, la barra de cada recurso queda como trazo corto; en la captura no se distingue la parte vacía, así que 60/100 solo se lee por la cifra | `exterior-despues.png` | Menor | Mostrar la pista vacía (`#1A1F1C`) y fijar umbrales de color (≤25 %, ≤10 %) como pide [03 §2](03-contrato-ui.md#2-componentes) | Astra |
| UI-07 | **Instrucciones del turno en el mínimo.** El texto que explica las reglas («Ambos tiran un dado…») mide ≈16 px (estimado sobre la captura), apenas sobre el suelo de 15 px de [02 §4.1](02-sistema-visual.md#41-tipografía), y va en un gris verdoso de menor contraste que el resto; es información de reglas, no decorativa | `contencion-despues.png` | Mayor | Subirlo (propuesta, VV: ≥18 px) o reservarle una línea fija | Astra |
| UI-08 | **Acción de salida lejos del grupo de acciones.** «Retirarse» está arriba a la derecha y «Tirar dados / Impulsar» abajo a la izquierda; evita errores pero el foco de teclado debe recorrerlas en orden lógico | `contencion-despues.png` | Menor | Confirmar el orden de Tab en la prueba; mantener la separación | Astra / Nicolain |
| UI-14 | **Siguiente y Ver resultado con el mismo peso** en el epílogo; el foco los distingue, el estilo no | `epilogo.png` | Menor | Estilo secundario para «Ver resultado» | Astra |
| UI-16 | **Menú: acciones secundarias al mismo ancho y peso que Jugar**, con el aparato de Sintonía sobre crema como elemento más brillante | `menu.png` | Menor | Jugar mayor; resto en un nivel menor | Astra |

### Experiencia de usuario

| ID | Hallazgo | Evidencia | Gravedad | Recomendación | Para |
|---|---|---|---|---|---|
| UI-03 | **Victoria y derrota casi idénticas**, con el mismo sprite en reposo. Los clips `victoria` (6 cuadros) y `derrota` (5 cuadros) del Ingeniero **ya existen** y no se usan en estas pantallas | `victoria.png`, `derrota.png`; `acciones.tres` | Mayor | Reproducir el clip correspondiente a ×4; el estado se lee por la pose, no solo por el titular | Astra |
| UI-04 | **Ortografía en la lectura mono**: «AUTOMATICO», «CONVERSACION» sin tilde en Sintonía y epílogo | `sintonia-despues.png`, `epilogo.png` | Menor | Corregir los textos (fuente Plex Mono admite tilde) | Astra / Claude (textos) |
| UI-06 | **Falta captura de mochila vacía.** El PR afirma que el contador distingue vacía de llena, pero ninguna captura lo muestra | README del PR | Menor | Añadir captura. El panel de la mochila flota sobre fondo liso; confirmar el fondo real al integrar | Astra |
| UI-09 | **El Ingeniero se solapa con la caja verde «A7» del encuentro**: la silueta pierde separación en la cabeza (la prueba de la silueta de [02 §1.3](02-sistema-visual.md#13-jerarquía-visual) no se cumple) | `contencion-despues.png` | Mayor | Es de escenario (ART-PROD-01, `PRV`): mover la caja o la posición del actor, con aprobación | Astra / Nicolain |
| UI-10 | **Texto mono de contadores de ≈13 px (estimado)** («01 RECIBIDAS · 01 SIN LEER») | `radio-despues.png` | Menor | Subir al mínimo de 15 px | Astra |
| UI-17 | **Etiquetas del Almacén muy pequeñas** (PAREJAS, INTENTOS, índices de carta) | `almacen.png` | Menor | Subir y reforzar contraste. No forma parte de UI-REV-02, se anota para el siguiente paso | Astra / Nicolain |
| UI-18 | **Pruebas de accesibilidad limitadas a teclado, foco y encuadre.** No hay medición de contraste, texto largo ni ventana reducida | README del PR | Mayor | Añadir las [pruebas de 03 §4](03-contrato-ui.md#4-pruebas-obligatorias-por-componente) antes de proponer pasar a interfaces oficiales | Astra |

### Lo que funciona y debe conservarse
- Foco inicial en la primera acción útil (Radio, primera transmisión, tirada normal).
- Placa estable con borde superior; contraste del texto principal alto.
- La **atribución CC BY 3.0 ya aparece en pantalla** dentro de la mochila: cubre INC-14 *solo en esa vista*; falta menú/créditos web verificados.
- La biblioteca única de tema evita estilos sueltos por pantalla.

## 3. Pasar o no a interfaces oficiales

DIR-02 **no aprueba** ninguna vista (decide Mateo). Con lo anterior, una lectura de riesgo para su decisión:

| Vista | Riesgo si pasa tal cual |
|---|---|
| Registro de radio, Exploración (sin minimapa) | Bajo |
| Mochila | Medio: iconos de otra familia (P-05) |
| Contención | Medio: UI-07 y UI-09; el jefe en pantalla es el sprite no resuelto ([04](04-contrato-personajes.md)) |
| Sintonía | Alto: UI-11 y UI-12 |

## 4. Coordinación

- **Astra:** UI-01 a UI-18. Cada ID se responde en el PR #42 con «acepto / disputo / necesito aclaración».
- **Antigravity:** el PR pide revisar *foco audible al cambiar de vista* y sincronía de golpe y caída. Desde las capturas no es posible juzgarlos. Pide a Astra el vídeo o registro de eventos; si victoria/derrota pasan a usar sus clips (UI-03), **se necesitan marcas de sonido para esos clips**, que hoy no existen en AUD-02.
- **Nicolain:** contrato de ranuras y retorno (lo pide el PR); orden de Tab (UI-08); posición de actores en el encuentro (UI-09).
