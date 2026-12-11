# 6 · Contratos de implementación

Un contrato dice **qué entrega** cada responsable, **con qué reglas**, **qué no puede tocar** y **cuándo está hecho**. Ninguno se ejecuta hasta que Mateo apruebe la fase correspondiente ([doc 9](09-decisiones.md#orden-de-aprobación)). Este documento no modifica código ni recursos.

## Reglas comunes

| Regla | Detalle |
|---|---|
| Muestra primero | Nada se produce en cantidad sin muestra aprobada por Mateo (regla de NAR-02 y DIR-02). La muestra del capítulo es **C2-07, los perros en la subestación** |
| Una sola fuente de texto | Todo diálogo sale de `data/narrativa/capitulo2.json` y de `mensajes.json`. Ningún texto se copia al código ni a los recursos (INC-08) |
| Sin rostro para lo reservado | Refugio 07, el subsuelo, el confinado y las IA no se dibujan con rostro ni se explican |
| Mapa de Chanty intacto | Los cuatro fondos no se tocan; todo es objeto encima (ART-D08) |
| Sin integraciones | Ningún equipo fusiona ramas ni abre integraciones por este documento. Cada entrega va en su rama, con PR en borrador |
| Sin CLOUD-01 | No se modifica el flujo de compilación ni Vercel |
| Dirección artística | DIR-01 v1.0 manda; DIR-02 es complemento hasta la aprobación visual definitiva. Nada entra al juego como «D» (definitivo) sin aprobación de Mateo |

## Astra · arte

Referencias: [DIR-02 · contratos de personajes, objetos, UI y animación](https://github.com/popperbin/seriusgamemanisha/tree/diseno/dir-02-homologacion/docs/dir-02) y el expediente de [NAR-03 · recursos](../nar-03/06-recursos.md).

### Entregas por fase

| Fase | Entrega | IDs | Requisito |
|---|---|---|---|
| **0 · Muestra** | La escena C2-07 completa: fondo, perro con dos animaciones, altavoz, ojos que se encienden, y la pantalla de elección | LUG-05, ENM-03, OBJ-13 | Mateo aprueba la muestra |
| **1 · Escenarios y presencias** | La central en sus dos vistas y cuatro estados; tablero de cinco cables; la estación; el puente con su pantalla; la planta con musgo; el Ordenanza; tres figuras del peaje | LUG-01, 02, 03, 04, 06, ENM-01, 05, 07, OBJ-17 | Fase 0 aprobada |
| **2 · Personajes y detalle** | Figuras de cuerpo de Remedios, Aurelio, Tuerca e Iván; capa de polillas; objetos interactivos; caras nuevas para las parejas; icono del certificado | PER-08 a 11, ENM-06, OBJ-09 a 16, DOC-04 | Fase 1 aprobada |
| **3 · Un mes después** | Las viñetas del [doc 4](04-catalogo.md#un-mes-después-cuántas-viñetas) | SEC-03 | Aprobado [NAR-D32](09-decisiones.md) |

### Reglas de producción

| Regla | Detalle |
|---|---|
| Estilo | Pixel art 3/4, base 320×180 ×4, mosaico de 16 px, filtro Nearest (ART-D01) |
| Personas | Misma escala que el Cartógrafo (cuadrícula de 24×40, pivote al pie) salvo que la muestra proponga y justifique otra |
| Retratos | Los cuatro ya están aprobados (#29). La segunda expresión es opcional ([NAR-D30](09-decisiones.md)) |
| Reconstrucción procedimental | **Prohibida** como sustituto de la producción artística (DIR-02). Se admite generación con herramientas adecuadas si la pieza supera los nueve criterios de aceptación de DIR-02 |
| Efectos | «Ojos en la ladera» y las lenguas de musgo se hacen como animación o partículas ligeras, no como un fondo distinto por estado |
| Estados de LUG-01(b) | Un fondo, cuatro estados por capas: apagada, encendida, inundada (capa de agua), con los cuatro (figuras encima) |
| Lo prohibido de dibujar | Qué hay bajo el quinto cable (el cable baja y desaparece en el suelo); la cara de quien deja o enciende algo; el pasado del confinado |
| Interfaz de encuentro | Muestra el **coste** de cada opción con icono (ración, energía) y su requisito; el tipo de salida no se rotula como en el prototipo («[Sin combate]»), que era una ayuda de revisión |
| Legibilidad | 1280×720, texto de opciones al menos al tamaño que fije DIR-02 (hallazgo UI-07, instrucciones de ≈16 px) |

### Hecho cuando

El conjunto de criterios de [doc 8 · A-ART](08-aceptacion-y-pruebas.md#criterios-de-aceptación) se cumple y Mateo aprueba cada fase.

## Nicolain · implementación

Todo lo siguiente es **diseño de interfaz de código**, no código: se implementa solo tras la aprobación de Mateo y en una rama propia.

### Datos y estado

| Id | Contrato |
|---|---|
| N-01 | El juego lee `capitulo2.json` con la semántica del prototipo (`prototipos/capitulo2/capitulo2.gd`): cada línea es `[quién, texto, regla?]` o `["@ID", regla?]`; cada opción tiene `texto`, `ir`, `cambia`, `si`, `sin`, `tipo`. Una regla `si` exige valor ≥ N; `sin` exige valor = 0 |
| N-02 | Se amplía `Estado` con las banderas del capítulo ([doc 1](01-secuencia-y-dependencias.md#banderas-dónde-se-escriben-y-dónde-se-leen)). **Se guardan todas**, incluidas las que hoy nadie lee, porque las hereda el capítulo 3 |
| N-03 | Recursos del capítulo según [NAR-D23 y D24](09-decisiones.md). Por defecto (recomendación): 2 raciones, 60 de energía, 60 de salud |
| N-04 | Bandera `certificado = true` al empezar ([NAR-D29](09-decisiones.md)) |
| N-05 | «Reiniciar» reinicia todo, banderas incluidas. No hay guardado a disco (el juego actual tampoco lo tiene) |

### Escenas y minijuegos

| Id | Contrato |
|---|---|
| N-06 | **Rompecabezas (C2-03):** se abre con la imagen del plano. `victoria` → rama «armado»; `derrota` o `abandono` → rama «copia de Aurelio». Ambas continúan en `errata`. Nunca bloquea |
| N-07 | **Parejas (C2-04):** se abre al elegir «fabricar». `victoria` → `fabricada`. `derrota` o `abandono` → vuelve a `pieza` con la otra opción disponible; no se vuelve a cobrar el coste de energía |
| N-08 | **Dados (C2-05, C2-07):** la escena de dados recibe nombre, arte, fondo y vida del enemigo **por datos**. Hoy `scenes/arte/contencion/actores.gd` tiene fijos el confinado y el suelo de Contención; la solución es parametrizar, **no duplicar la escena**. `terminado("victoria")` → nodo `*_ganado`; `terminado("derrota")` → `*_perdido` |
| N-09 | **Entrada libre:** en el capítulo 2, Almacén y Laboratorio se abren sin el orden obligatorio ni el coste de barras del capítulo 1 (JUE-03, JUE-07). Solo cuenta el coste del capítulo ([NAR-D28](09-decisiones.md)) |
| N-10 | **Medidor de campo en lectura (C2-08):** modo en el que la aguja sube y baja sin mensaje; más amplitud «de noche». En C2-12 la aguja llega a 24.0 y se muestra la línea de UTOPIA |
| N-11 | **Tablero (C2-10):** cuatro interruptores con nombre y un contador de energía libre. «Encender» aparece solo con el contador en 0. Se **puede deshacer** una asignación antes de encender (hallazgo H-11: el prototipo no lo permite) |
| N-12 | **Un mes después (C2-11):** muestra las líneas en el orden del JSON y la viñeta que corresponde a cada pueblo según `luz_*` y `turnos` |

### Encuentros

| Id | Contrato |
|---|---|
| N-13 | Un encuentro muestra de 2 a 4 opciones, cada una con su coste y su requisito. Una opción sin recursos suficientes **se ve, deshabilitada, con el motivo**; no desaparece |
| N-14 | **Siempre queda una salida sin pelear y sin recursos** (regla de NAR-03, verificada por la prueba exhaustiva). Ninguna actualización puede romperla |
| N-15 | La relación con las facciones **no muestra números** en el juego final: se expresa en quién saluda y qué ofrece (NAR-D16). El prototipo los muestra solo para revisar |

### Audio y presentación

| Id | Contrato |
|---|---|
| N-16 | El audio se dispara por el orquestador de AUD-02 sin cambiar su API. Los contextos nuevos (`central`, `peaje`, `subestacion`, `reunion`, `mes`) los nombra Antigravity ([doc 7](07-solicitudes-antigravity.md)) |
| N-17 | Foco y teclado en todos los botones; `ui_cancel` no puede saltar una decisión |
| N-18 | **Entrada de desarrollo:** el capítulo se prueba por una entrada propia (la escena del prototipo o un argumento de línea de comandos). El botón «Continuar» de la pantalla de victoria no se añade hasta aprobar [NAR-D22](09-decisiones.md) |

### Fuera de alcance

Ningún minijuego nuevo · sistema de guardado · localización · sistema de misiones propio · cambios en las reglas del capítulo 1.

### Hecho cuando

Los criterios [A-JUE](08-aceptacion-y-pruebas.md#criterios-de-aceptación) y las pruebas narrativas P-01 a P-15 pasan sobre una compilación, y Mateo la ha jugado de principio a fin.

## Chanty · mapa

### Entrega

**Primero, un documento y una captura anotada; el código después.** Chanty propone dónde van los cuatro accesos nuevos mirando qué hay ya dibujado en los fondos, y Mateo los aprueba.

| Acceso | `acceso(id)` | Propuesta de zona | Observación |
|---|---|---|---|
| La central | `central` | Noreste (cuadrante libre hoy) | Ahí «no hay ningún acceso». Es el lugar natural para crecer (NAR-02) |
| El puente | `puente` | Norte, en la ruta del Almacén (noroeste) hacia la planta | Es obligatorio en la ruta (NAR-D19) |
| La planta AGUA-01 | `agua01` | Al otro lado del puente | |
| La subestación | `subestacion` | **A decidir** | NAR-03 la pone al suroeste, donde ya está **Contención** (centro `(-976, 484)`): un acceso encima del otro es confuso ([NAR-D27](09-decisiones.md), hallazgo H-04) |

### Reglas

| Regla | Detalle |
|---|---|
| Patrón de interacción | El mismo del mapa actual: área circular de radio 52, tecla E o `ui_accept`, rótulo señalando la entrada |
| Fondos | No se tocan. Si en un punto no hay nada dibujado que sirva (un puente, una torre, una planta), se señala con un objeto encima, nunca repintando |
| Orden | Solo está activo el acceso del objetivo actual; los demás muestran el rótulo con «Ahora no» |
| Reaparición | Al salir de un lugar el Cartógrafo vuelve al acceso por el que entró |
| Perímetro | Los límites de ±1344 × ±756 y el cuerpo de 20×20 no cambian |
| Coordenadas | Las fija Chanty. La tabla de arriba da **zonas**, no números |

### Hecho cuando

Mateo aprueba la captura anotada y, después, la prueba [A-MAP](08-aceptacion-y-pruebas.md#criterios-de-aceptación) pasa. JUE-09 sigue siendo una validación aparte que no bloquea esta entrega.
