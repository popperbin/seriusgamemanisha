# Matriz de cumplimiento académico

Estados: ✅ cumplido · ⚠️ parcial · ❌ pendiente · ➖ no es exigible

## Rúbrica del docente

Tomada de una foto del tablero de clase que entregó Mateo el 10-dic. Sobre la lista aparece un «40 %» cuyo alcance no está escrito.

| Criterio | Peso | Estado | Con qué se responde / qué falta |
|---|---|---|---|
| Funcionalidad | 30 % | ⚠️ | INT-04: juego de Nicolain con capítulo 1, radio, epílogo y supervivencia; 67 comprobaciones del recorrido completo pasan en Godot y en Chromium ([pruebas](07-pruebas.md)). Falta una partida humana completa |
| Arte y Sonido | 15 % | ✅ | Pixel art, interfaz de radio y audio original ([créditos](06-creditos.md)) |
| Propósito pedagógico | 10 % | ⚠️ | Decisiones con recursos y consejos de emergencia; no hay resumen de aprendizaje al final |
| Exposición | 20 % | ⚠️ | [Guion](08-exposicion.md) y [presentación](MATNICHAN-presentacion.pptx) listos; falta ensayar |
| Innovación | 10 % | ✅ | Tres mecánicas en una sola historia; la llamada resulta ser una grabación |
| Documentación | 15 % | ✅ | Documento de Google con la estructura del tablero (el enlace lo comparte el equipo) |

### Qué hay que enviar por correo

| Pedido en el tablero | Estado | Nota |
|---|---|---|
| Enlace de GitHub | ✅ | [00-version.md](00-version.md) |
| Enlace de Vercel | ✅ | <https://matnichan.vercel.app> |
| APK («pendiente» en el tablero) | ❌ | No existe y no se entrega en INT-04. El juego se maneja con teclado: haría falta añadir controles táctiles, plantilla Android, SDK y firma. Se entregan Web y Windows |
| Portada, objetivo, temática, bibliografía | ✅ | En el documento de Google |
| Bocetos | ✅ | Material real del proceso, hecho con IA y código; no hay dibujos en Paint |
| Capturas: menú, historia, juego, ganaste, perdiste, reintento, menú de inicio | ✅ | Ganaste y Perdiste solo tienen «Reiniciar»; «Menú principal» está en el mapa |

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

Lo obligatorio es lo de la rúbrica de arriba. «Imprescindible» es la recomendación del equipo para poder presentar.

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
| No hay APK | Puede contar como entregable faltante | Preguntar al docente si es obligatorio |
| La página publicada se reemplaza por accidente | El enlace entregado deja de mostrar el juego | No subir cambios a `main`; abrir el enlace antes de exponer ([cómo recuperarlo](04-tecnica.md#publicar-en-vercel)) |
| La web pública todavía muestra la versión anterior | El enlace enviado no coincide con la candidata final (en el epílogo se ve `<null>`) | Publicar la [actualización preparada](04-tecnica.md#publicar-en-vercel) tras la auditoría de Sol y la autorización |
| Sin partida humana completa | Un problema de dificultad o de manejo puede aparecer en vivo | Jugar una vez entera antes de exponer y anotar el tiempo |
| El rompecabezas no tiene límite de tiempo ni pista automática | Puede alargar la demostración | Quien demuestre debe practicarlo |
| La rama pública `PRINCIPAL` contiene sprites de Pokémon y un video de terceros | Pregunta incómoda sobre derechos | El juego no los usa; conviene que Chanty los retire |

## Lo pedido frente a lo ampliado

| Respaldado por el curso | Ampliaciones del equipo |
|---|---|
| Un videojuego serio con MVP, GDD y público definido, en Godot | Biblia narrativa y universo ampliable; capítulo 2 en texto (no es parte de esta entrega); 51 pistas de audio original; especificación artística; bestiario; despliegue automático en Vercel (sin activar) |
