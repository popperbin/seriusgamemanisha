# 4 · Catálogo de producción

Los ID son los de [`catalogo.json`](../../data/narrativa/catalogo.json). Cuando algo no tiene ID, se propone uno marcado **nuevo** y **no se registra en el catálogo hasta que Mateo lo apruebe** (este documento no modifica datos ni código).

**Estados:** `APR` aprobado por Mateo · `PRP` propuesto · `PEN` pendiente en el catálogo · `NUEVO` no existe todavía, lo propone NAR-04 · `EXISTE` ya está en el repositorio.

## Escenarios

| ID | Escenario | Escenas | Estado | Vistas que hacen falta | Notas |
|---|---|---|---|---|---|
| — | Exterior de Chanty | Todas las de camino | `APR` (ART-D08) · `EXISTE` | Las cuatro piezas actuales | Los fondos **no se tocan**; solo se añaden accesos y objetos encima ([doc 6](06-contratos-de-implementacion.md#chanty--mapa)) |
| — | Almacén | C2-04 | `EXISTE` | La del minijuego de parejas | Reutilizado tal cual |
| — | Laboratorio | C2-03 | `EXISTE` (fondo isométrico provisional, INC-11) | La del rompecabezas | Reutilizado tal cual. Aurelio y las polillas son capas encima |
| **LUG-01** | La central | C2-02, C2-08 a C2-10 | `PRP` | **(a)** pasillo de entrada con sala de espera; **(b)** sala de control con la turbina | (b) en cuatro estados: apagada, encendida, inundada y con los cuatro dentro (reunión). Mismo fondo con luces y capas, no cuatro fondos |
| **LUG-02** | Tablero de cinco cables | C2-08 a C2-10 | `PRP` | Un primer plano con cinco cables y cinco rótulos | El quinto es otro: más viejo y tibio |
| **LUG-03** | Puente del peaje | C2-05 | `PRP` | Puente, pizarra de tres planes, pantalla de SIA adornada | La pantalla es interactiva |
| **LUG-04** | Planta AGUA-01 | C2-06 | `PRP` | Tanque, sala con lámparas, musgo (ENM-05) | Agua demasiado clara |
| **LUG-05** | Subestación de noche | C2-07 | `PRP` | Ladera con altavoz y cable | Ojos que se encienden. Es la **escena de muestra** |
| **LUG-06** | La estación (puerta, mañana y noche) | C2-01, C2-12 | `NUEVO` | Un fondo con dos tintes de luz | NAR-03 la daba por reutilizable, pero **el juego no tiene escena de estación**: hoy es el menú y el Medidor ([hallazgo H-09](09-decisiones.md#hallazgos-de-coherencia-que-requieren-decisión)) |
| **SEC-03** | Un mes después | C2-11 | `PRP` | Viñetas fijas por pueblo | Ver [propuesta de cantidad](#un-mes-después-cuántas-viñetas) |

### Un mes después: cuántas viñetas

NAR-03 pidió «ocho viñetas fijas» (cuatro pueblos, dos estados). El guion real tiene **14 variantes de pueblo** más tres del puente. Propuesta mínima:

| Qué | Cantidad | Cubre |
|---|---|---|
| Viñeta «con energía» por pueblo | 4 | Las cuatro líneas de «recibió energía» |
| Viñeta «sin energía» por pueblo | 4 | Las líneas «sin energía y sin turnos» |
| Viñeta «turnos» (los cuatro a medias) | 1 | Las cuatro líneas de `turnos` |
| **Total** | **9** | |

Las diferencias finas (agua clara o con sabor a quemado, nota o no nota en el Taller, tres estados del puente) **se resuelven con texto y un objeto pequeño encima**, no con más viñetas. La cantidad definitiva es [NAR-D32](09-decisiones.md).

## Personajes

| ID | Personaje | Escenas | Estado | Qué existe | Qué falta |
|---|---|---|---|---|---|
| PER-01 | El Ingeniero (Cartógrafo de señales) | Todas | `APR` | Sprite 24×40 con 14 clips, retratos 32/64/96 | Nada nuevo. Sin aprobación artística definitiva ([DIR-02](https://github.com/popperbin/seriusgamemanisha/blob/diseno/dir-02-homologacion/docs/dir-02/README.md)) |
| PER-08 | Remedios Quispe | C2-01, 06, 09, 10, 11 | `APR` | Retrato `assets/art_ui_01/remedios.png` | Sprite de cuerpo para C2-01 y C2-09; segunda expresión opcional |
| PER-09 | Aurelio Paz | C2-03, 09, 10, 11 | `APR` | Retrato `aurelio.png` | Sprite de cuerpo para C2-03 y C2-09 |
| PER-10 | Nélida «Tuerca» Rojas | C2-04, 09, 10, 11 | `APR` | Retrato `tuerca.png` | Sprite de cuerpo para C2-04 y C2-09 |
| PER-11 | Iván Soto | C2-09, 10, 11 | `APR` | Retrato `ivan.png` | Sprite de cuerpo para C2-09 |
| ENM-01 | El Ordenanza | C2-02 | `APR` | — | Mostrador con ruedas, sin cara; luz y sello |
| PER-03 | Módulo local (voz de SIA) | C2-08, C2-10 | `PRP` | Emisor `modulo_local` en la biblioteca | Solo voz y rótulo AUTOMÁTICO: **sin cuerpo ni rostro** |
| PER-07 | UTOPIA | C2-10 (turnos), C2-12 | `PEN` | Emisor `utopia` y firma `utopia-cuota-firma` | Solo voz y firma. **Sin cuerpo ni rostro** |
| PER-02 | Refugio 07 | — | `APR` | — | **No aparece en el capítulo 2** |

Decisión de alcance: los cuatro personajes necesitan **cuerpo** en C2-09 (la reunión) porque ahí están los cuatro en la sala. Hoy solo existen como retrato (aprobado en #29). El contrato de Astra pide una **figura de cuerpo entero a tamaño de juego**, no un sprite animado; ver [doc 6](06-contratos-de-implementacion.md#astra--arte).

## Enemigos y encuentros

| ID | Enemigo | Escena | Estado | Salidas sin combate | Combate |
|---|---|---|---|---|---|
| ENM-01 | Ordenanza | C2-02 | `APR` | Certificado · esperar · borrar recorrido | **No hay** (es mueble) |
| ENM-06 | Polillas de archivo | C2-03 | `APR` | Secador · ignorarlas | **No hay** |
| ENM-07 | Los del peaje | C2-05 | `APR` | Pagar · arreglar la bomba · mostrar la pantalla | Sí: dados, gana o pierde |
| ENM-05 | Musgo filtro | C2-06 | `APR` | Enfriar · lámpara | «A la fuerza»: quemar (no es combate; es mala solución) |
| ENM-03 | Jauría del timbre | C2-07 | `APR` | Otro timbre · silencio · darles de comer | Sí: dados, gana o pierde |

**No aparecen en el capítulo 2:** ENM-02 Barredora, ENM-04 Pájaros de cobre, ENM-08 Cuadrilla del turno y ENM-09 el confinado. Contención no se abre en este capítulo. Quien quiera añadir alguno es una ampliación que **no** está en este alcance.

## Objetos

Dos clases: **interactivos** (el jugador los entrega, los toca o los usa; necesitan icono o sprite) y **de atrezo** (solo se ven en el fondo; los cubre el arte del escenario).

### Interactivos

| ID | Objeto | Escena | Estado | Existe |
|---|---|---|---|---|
| DOC-04 | Certificado del Ingeniero | C2-02 | `PEN` | No. Falta icono y registro en el estado (NAR-D29) |
| OBJ-03 | Ración | C2-05, C2-07 | `PRP` | Sí: `assets/narrativa/objetos/racion-24.png`, `assets/parejas/racion.png` |
| **OBJ-09** | Plano de la central (nueve pedazos) | C2-03 | `NUEVO` | El rompecabezas usa `credencial.png`; **la imagen del plano no existe** |
| **OBJ-10** | Rueda dentada (nueva, con un diente de otro color) | C2-04, C2-08 | `NUEVO` | No |
| **OBJ-11** | Frasco de musgo | C2-06 | `NUEVO` | No |
| **OBJ-12** | Lámpara | C2-06 | `NUEVO` | No |
| **OBJ-13** | Altavoz de la subestación y otro timbre | C2-07 | `NUEVO` | No. El timbre lejano es sonido (`SON-04`) |
| **OBJ-14** | Medidor de campo en modo medición | C2-08 | `APR` (DEC-13) · requiere modo nuevo | Existe como aparato (`assets/narrativa/codec/aparato-*.png`); **falta un modo de lectura sin mensaje** |
| **OBJ-15** | Interruptores con nombre en tiza | C2-10 | `NUEVO` | No |
| **OBJ-16** | Hoja «Restablecimiento: en espera» | C2-11 | `NUEVO` | No |
| **OBJ-17** | Pantalla de SIA adornada con flores de plástico | C2-05 | `NUEVO` | `sia-plan`, `sia-servicio` existen como marca; la pantalla no |

### De atrezo (los cubre LUG-xx)

Secador del Laboratorio · manual con errata (tomo cuatro) · bomba del peaje · pizarra de tres planes · chalecos de SIA · collar «Cliente preferente» (viñeta del mes) · llave inglesa con nota «Vuelvo con la lluvia» · tiza · turbina.

## Textos y mensajes

Ya existen en la biblioteca (`mensajes.json`, 102 mensajes; los nueve marcados «futuro» en la tabla se invocan desde el capítulo 2):

| ID | Título | Escena | Emisor |
|---|---|---|---|
| I06 | Aviso a las visitas | C2-02 | SIA |
| S08 | Abrir o cerrar | C2-03 | Aurelio |
| S09 | Sombra y viento | C2-04 | Tuerca |
| I17 | El peaje | C2-05 | Recuperadores |
| I04 | Planta AGUA-01 | C2-06 | SIA |
| I14 | Cepa filtrante | C2-06 | Archivo recuperado |
| I12 | Cerca de la subestación | C2-07 | Señal desconocida |
| S07 | Un termómetro | C2-09 | Remedios |
| S10 | Que no diga eso | C2-09 | Iván |

El resto del capítulo (138 líneas, unas 1.650 palabras) vive solo en `capitulo2.json`. Emisores propios del capítulo: `ordenanza` y `peaje`.

## Sonido

Ver [doc 7](07-solicitudes-antigravity.md). Los ID existentes (`SON-02` a `SON-07`) se mantienen; se proponen `SON-08` a `SON-11`.
