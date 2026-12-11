# 1 · Secuencia y dependencias

Fuente única de contenido: [`data/narrativa/capitulo2.json`](../../data/narrativa/capitulo2.json) (NAR-03). Aquí se agrupa en **doce escenas de producción** (`C2-01` a `C2-12`) para que cada equipo hable de las mismas unidades. Los números y las dependencias de abajo salen de recorrer ese JSON entero, no de la prosa.

| Dato medido en el JSON | Valor |
|---|---|
| Nodos de guion | 43, todos alcanzables |
| Líneas de texto / opciones | 138 / 68 |
| Texto propio | unas 1.650 palabras |
| Bloqueos (nodo sin salida que no sea el final) | 0 |
| Desenlaces de reparto distintos | 11 (6 de «dos pueblos», 4 de «cortar el cable», 1 de «turnos») |
| Estados distintos recorridos por la prueba exhaustiva | 1.604.530 |

## Recorrido

```mermaid
flowchart LR
  C01[C2-01 La visita<br/>Estación] --> C02[C2-02 La puerta<br/>Central NE]
  C02 --> C03[C2-03 El plano<br/>Laboratorio]
  C03 --> C04[C2-04 La pieza<br/>Almacén]
  C04 --> C05[C2-05 El peaje<br/>Puente norte]
  C05 --> C06[C2-06 El filtro<br/>Planta AGUA-01]
  C06 --> C07[C2-07 Los perros<br/>Subestación, noche]
  C07 --> C08[C2-08 Encendido<br/>Sala de control]
  C08 --> C09[C2-09 La reunión<br/>Sala de control]
  C09 --> C10[C2-10 La decisión<br/>Tablero]
  C10 --> C11[C2-11 Un mes después<br/>Cuatro pueblos]
  C11 --> C12[C2-12 Esa noche<br/>Estación]
```

El orden es **lineal y fijo**. Lo que ramifica es lo que pasa *dentro* de cada escena. No hay escena opcional ni vuelta atrás, salvo en el tablero (C2-10), donde se puede reasignar antes de encender.

## Ficha de cada escena

| Escena | Lugar | Qué se juega | Nodos del JSON | Entra con | Deja |
|---|---|---|---|---|---|
| **C2-01** La visita | Estación | Conversar; una elección menor | `visita`, `nina` | Cierre del capítulo 1 ([doc 3](03-transicion-desde-el-capitulo-1.md)) | `aislados` +1 si pregunta por la niña |
| **C2-02** La puerta | Central, noreste | Encuentro con el Ordenanza (ENM-01), 3 salidas sin combate | `puerta`, `dentro_certificado`, `dentro_espera`, `dentro_borrado`, `faltantes` | Acceso nuevo en el mapa | `sin_titulo`, `energia` −10, `custodios` −1, `borro_ordenanza` |
| **C2-03** El plano | Laboratorio | Polillas (ENM-06) → rompecabezas → decisión sobre la errata | `polillas`, `plano`, `errata`, `firma`, `margen`, `obedece` | Plano en nueve pedazos | `archivo_seco`, `inundacion`, `custodios` |
| **C2-04** La pieza | Almacén | Parejas, o pedir la rueda prestada | `pieza`, `fabricada`, `prestada` | `sin_titulo` cambia un diálogo | `pieza_nueva` o `pieza_prestada`, `recuperadores` |
| **C2-05** El peaje | Puente norte | Encuentro con ENM-07, 3 salidas sin combate y combate | `peaje`, `peaje_pagado`, `peaje_bomba`, `peaje_pantalla`, `peaje_combate`, `peaje_ganado`, `peaje_perdido` | `recuperadores`≥1 abre «arreglar la bomba» | `peaje_amigo`, `peaje_roto` o `peaje_golpeado`; raciones, energía o salud |
| **C2-06** El filtro | Planta AGUA-01 | Encuentro con el musgo (ENM-05) | `filtro`, `filtro_frio`, `filtro_lampara`, `filtro_quemado` | — | `filtro_sano` o `filtro_pobre` |
| **C2-07** Los perros | Subestación, de noche | Encuentro con la jauría (ENM-03), 3 salidas sin combate y combate | `perros`, `perros_timbre`, `perros_silencio`, `perros_amigo`, `perros_combate`, `perros_ganado`, `perros_perdido` | Raciones (≥1 o ≥2) abren dos salidas | `perro`; raciones, energía o salud |
| **C2-08** Encendido | Sala de control | Descubrir el tablero; opción de escuchar el quinto cable con el Medidor de campo | `encendido`, `escucha` | `inundacion` añade una línea | `escucho` |
| **C2-09** La reunión | Sala de control | Escuchar a los cuatro | `reunion` | `archivo_seco`, `pieza_prestada` añaden líneas | — |
| **C2-10** La decisión | Tablero | Repartir la energía | `decision`, `sia`, `turnos`, `reparto` | — | `luz_*`, `corte`, `turnos`, `pregunto_sia` |
| **C2-11** Un mes después | Cuatro pueblos y puente | Ver consecuencias (solo lectura) | `mes` | Todo lo anterior | — |
| **C2-12** Esa noche | Estación | Cierre: el Medidor llega a 24.0 y habla UTOPIA | `noche` | — | Cierre; datos heredados al capítulo 3 |

## Dependencias duras (quién necesita a quién)

| Dependencia | Por qué | Si se rompe |
|---|---|---|
| C2-02 antes de C2-03 | `faltantes` es lo que revela que faltan el plano, la rueda y los filtros | El jugador no sabe qué buscar |
| C2-03 antes de C2-04 | El plano da sentido a la rueda; `sin_titulo` cambia el diálogo de Tuerca | Tuerca preguntaría por un papel que el jugador aún no entregó |
| C2-04 antes de C2-05 | La opción «arreglar la bomba» exige `recuperadores`≥1, que solo se gana con Tuerca | La mejor salida del peaje no existiría |
| C2-05 está en la ruta Almacén → AGUA-01 | Aprobado (NAR-D19): el peaje es obligatorio, no un desvío | Se vuelve contenido opcional y baja su peso |
| C2-06 y C2-07 antes de C2-08 | `encendido` dice «la rueda nueva encaja»: ya hay plano, rueda y cable | La turbina arrancaría sin haber reconectado la subestación |
| C2-08 antes de C2-09 | El tablero (cinco cables) debe verse antes de que lo pidan los cuatro | La reunión no tendría objeto |
| C2-10 antes de C2-11 | `mes` lee casi todas las banderas | Las líneas no tendrían de dónde salir |

**Sin dependencia dura:** el orden entre C2-03, C2-04, C2-05 y C2-06 podría ser libre (las tres faltantes son independientes entre sí). NAR-03 lo deja lineal. Se recomienda **mantenerlo lineal en producción** (menos pantallas, menos pruebas) y decidir con Mateo si algún día se abre ([NAR-D26](09-decisiones.md)).

## Banderas: dónde se escriben y dónde se leen

Derivado del JSON. Una bandera que se escribe y nunca se lee no es un error por sí sola, pero tiene que ser una decisión (columna «Para qué»).

| Bandera | Se escribe en | Se lee en | Para qué |
|---|---|---|---|
| `sin_titulo` | `puerta` | `errata`, `pieza` | Cambia diálogos de Aurelio y Tuerca |
| `inundacion` | `errata` | `encendido`, `mes` | Sala de control inundada |
| `archivo_seco` | `polillas` | `reunion` | Aurelio agradece |
| `pieza_prestada` | `pieza` | `reunion`, `mes` | Reproche de Tuerca; Taller sin nota |
| `peaje_amigo` / `peaje_roto` / `peaje_golpeado` | `peaje`, `peaje_combate` | `mes` | Una línea final en el puente |
| `filtro_sano` / `filtro_pobre` | `filtro` | `mes` | Estado de la niña |
| `perro` | `perros` | `mes` | «Cliente preferente» en la turbina |
| `pregunto_sia` | `decision` | `decision` | Evita repetir la opción y añade una línea |
| `libres`, `luz_*` | `decision`, `reparto` | `reparto`, `mes` | Quién recibió energía |
| `corte` | `decision` | `reparto`, `mes` | Hoja «Restablecimiento: en espera» |
| `turnos` | `decision` | `mes` | Variante de todos los pueblos |
| `escucho` | `encendido` | `encendido` | Solo evita repetir la escucha |
| `raciones` | `peaje`, `perros` | `peaje`, `perros` | Abre o cierra opciones |
| `aislados`, `custodios`, `recuperadores`, `restauradores` | varias | solo `recuperadores` (en `peaje`) | **Relación con facciones: hoy solo se muestra** |
| `energia`, `salud` | varias | **nunca** | **Hoy no condicionan nada** ([hallazgo H-02](09-decisiones.md#hallazgos-de-coherencia-que-requieren-decisión)) |
| `pieza_nueva`, `borro_ordenanza` | `pieza`, `puerta` | nunca | Memoria para el capítulo 3 (herencia) |

## Qué se hereda al capítulo 3

Los seis datos de [NAR-03 · continuidad](../nar-03/05-continuidad.md) (quién recibió energía, si se cortó el cable, la relación con cada pueblo, el perro, el puente, el certificado) más los dos del cuadro anterior que no tienen lector todavía. **El contrato de implementación obliga a guardarlos todos** ([doc 6](06-contratos-de-implementacion.md#nicolain--implementación)); qué hace cada uno es asunto del capítulo 3.

## Duración

El prototipo en texto dura unos 10 minutos (NAR-03). Con desplazamiento por el mapa, minijuegos y combates de dados, la estimación de producción es de **20 a 30 minutos** por partida. Es una estimación y no se ha medido (como JUE-10 en el capítulo 1): se mide en la prueba humana del [doc 8](08-aceptacion-y-pruebas.md).
