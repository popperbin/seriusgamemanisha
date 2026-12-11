# Matriz de cumplimiento académico

> **No se encontró rúbrica, enunciado, criterios de evaluación ni lista de entregables del docente.** Esta matriz usa solo lo que sí está respaldado y separa su origen. Si el docente publicó instrucciones en otra parte (aula virtual, chat del curso, correo institucional), hay que cruzarlas con esta tabla antes de entregar.

## Dónde se buscó

| Lugar | Resultado |
|---|---|
| Todas las ramas del repositorio | Solo documentos del equipo |
| Carpeta del curso en el equipo de Mateo (3-dic) | Diapositivas «Diseño y Desarrollo de Videojuegos» (Universidad de Caldas, 42 págs.), documento «Actividad #1 · Análisis de Serious Game», recursos gráficos de ejemplo |
| Descargas, Documentos, Gmail, Slack | Nada más del curso |
| Google Drive, aula virtual, WhatsApp | **No se pudieron revisar** |

Las diapositivas traen temario y conceptos de Godot, sin criterios de calificación. La Actividad #1 es una lista de 16 *serious games* con sus capturas y enlaces web; no trae instrucciones escritas.

Estados: ✅ cumplido · ⚠️ parcial · ❌ pendiente · ➖ no es exigible

## A. Contenidos del curso (respaldados por las diapositivas)

Son temas enseñados. Es razonable que se evalúen, pero **ningún documento los declara obligatorios**.

| # | Tema | Estado | Evidencia |
|---|---|---|---|
| A1 | Elementos fundamentales de un videojuego | ✅ | [GDD](02-gdd.md): objetivo, reglas, retroalimentación, victoria y derrota |
| A2 | Mecánicas, dinámicas e interacción | ✅ | [GDD §Mecánicas](02-gdd.md#7-mecánicas); juego ejecutable |
| A3 | Ciclo de desarrollo de productos interactivos | ✅ | [Informe §7](01-informe.md#7-proceso-de-desarrollo); commits y PR |
| A4 | Prototipo y Producto Mínimo Viable | ✅ | Versión [v0.2](00-version.md) jugable de principio a fin |
| A5 | Documento de diseño de juego (GDD) | ✅ | [GDD consolidado](02-gdd.md) |
| A6 | Público objetivo | ⚠️ | [GDD §4](02-gdd.md#4-público-objetivo): redactado en este cierre, **falta que Mateo lo confirme** |
| A7 | Godot: nodos, escenas, anidación y reutilización, árbol de escena | ✅ | [Documentación técnica](04-tecnica.md); la escena de carta se instancia 12 veces |
| A8 | Godot: TileSet y TileMap | ❌ | La v0.2 **no usa TileMap**: el exterior son cuatro imágenes de Chanty. Tener lista la [respuesta](09-preguntas.md) |

## B. Compromisos del propio equipo ([diseno.md §7](../diseno.md), 9-dic)

No los puso el docente; sirven para demostrar que se cumplió lo planeado.

| # | Criterio | Estado | Evidencia |
|---|---|---|---|
| B1 | Arranca desde el menú; permite iniciar y reiniciar | ✅ | Capturas [menú](evidencias/01-menu.png) y recorrido [automatizado](07-pruebas.md) |
| B2 | Mundo y habitaciones en 2D isométrico | ➖ | Sustituido por la vista 3/4 aprobada por Mateo el 10-dic |
| B3 | Los tres desafíos se completan; recursos y desbloqueos persisten | ✅ | [Recorrido](evidencias/recorrido-capturas.txt) |
| B4 | Pista opcional por capítulo; todo se puede terminar sin leer | ✅ | Botón «Leer registro»; radio opcional |
| B5 | Ruta de victoria y de derrota, reintento, sin premios duplicados | ✅ | Capturas [victoria](evidencias/19-victoria.png) y [derrota](evidencias/20-derrota.png) |
| B6 | Retroalimentación educativa, controles claros, atribución | ⚠️ | Hay datos educativos en Almacén y créditos; **no hay resumen de aprendizaje al final** |
| B7 | Abre con Godot 4.7, GL Compatibility | ✅ | [Pruebas](07-pruebas.md) con 4.7.2 |
| B8 | Partida de 5 a 10 minutos | ❌ | **Nadie ha cronometrado una partida humana** |

## C. Paquete de entrega (pedido por la dirección del proyecto)

Sin instrucciones del docente no se puede afirmar cuál es obligatorio. «Imprescindible» es la recomendación para poder presentar.

| Entregable | Recomendación | Estado | Archivo |
|---|---|---|---|
| Videojuego ejecutable | Imprescindible | ✅ | [Windows y Web](00-version.md) |
| Documento principal | Imprescindible | ✅ | [01-informe.md](01-informe.md) y Word/PDF en `documentos/` |
| GDD | Imprescindible (está en el temario) | ✅ | [02-gdd.md](02-gdd.md) y Word/PDF |
| Presentación | Imprescindible | ✅ | [MATNICHAN-presentacion.pptx](MATNICHAN-presentacion.pptx) |
| Enlace al repositorio | Imprescindible | ✅ | [00-version.md](00-version.md) |
| Enlace a la versión web | Muy probable: los 16 ejemplos de la Actividad #1 tienen uno | ✅ | <https://matnichan.vercel.app> |
| Guion de exposición y demostración | Complementario | ✅ | [08-exposicion.md](08-exposicion.md) |
| Manual de usuario | Complementario | ✅ | [05-manual.md](05-manual.md) |
| Documentación técnica | Complementario | ✅ | [04-tecnica.md](04-tecnica.md) |
| Créditos y licencias | Complementario (obligatorio por licencia para los iconos) | ✅ | [06-creditos.md](06-creditos.md) |
| Evidencias de pruebas | Complementario | ✅ | [07-pruebas.md](07-pruebas.md) |
| Referencias bibliográficas | Complementario | ✅ | [11-referencias.md](11-referencias.md) |
| Matriz de cumplimiento | Complementario | ✅ | Este archivo |

## Riesgos para la presentación

| Riesgo | Efecto | Qué hacer |
|---|---|---|
| Falta la rúbrica | Puede pedirse algo que no está | Confirmarla con el docente o un compañero antes de entregar |
| La página publicada se reemplaza por accidente | El enlace entregado deja de mostrar el juego | No subir cambios a `main`; abrir el enlace antes de exponer ([cómo recuperarlo](04-tecnica.md#publicar-en-vercel)) |
| En el epílogo aparece el texto `<null>` junto a «Ingeniero» | Se ve un error en el momento final | Reportado a Astra; mientras tanto, no detenerse en esa pantalla |
| Sin partida humana completa | Un problema de dificultad o de manejo puede aparecer en vivo | Jugar una vez entera antes de exponer y anotar el tiempo |
| El rompecabezas no tiene límite de tiempo ni pista automática | Puede alargar la demostración | Quien demuestre debe practicarlo |
| La rama pública `PRINCIPAL` contiene sprites de Pokémon y un video de terceros | Pregunta incómoda sobre derechos | El juego no los usa; conviene que Chanty los retire |

## Lo pedido frente a lo ampliado

| Respaldado por el curso | Ampliaciones del equipo |
|---|---|
| Un videojuego serio con MVP, GDD y público definido, en Godot | Biblia narrativa y universo ampliable; capítulo 2 en texto (no es parte de esta entrega); 51 pistas de audio original; especificación artística; bestiario; despliegue automático en Vercel (sin activar) |
