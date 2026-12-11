# MATNICHAN · candidata para la entrega del 11 de diciembre

**Versión jugable** `9341d79e26a1b09cf0cd6caec82b2dc9370f44d2` · Godot 4.7.2 estable · GL Compatibility. Los fondos de Chanty están incluidos. El menú es la escena inicial. [Procedencia del exterior](mapa-chanty.md) · [criterios y contratos](integracion-astra-13.md).

## Ejecutar y cronometrar

**Windows x64.** Extraer el ZIP de Windows y abrir MATNICHAN.exe. **Web.** Extraer el ZIP web en un servidor HTTP estático. Para una prueba local con Python, ejecutar `python -m http.server 8000 --bind 127.0.0.1` en la carpeta extraída y abrir `http://127.0.0.1:8000/index.html`. Ambos paquetes contienen instrucciones. Para trabajar con el código, clonar el PR #15 y abrir project.godot con Godot 4.7.2.

| ZIP | SHA-256 |
|---|---|
| MATNICHAN-Windows-9341d79.zip | `67a88f8016b40bf263a601cdbf21a72ea906adf818b1ea2e40eb79638bdfd0d9` |
| MATNICHAN-Web-9341d79.zip | `e6bc8627cb65852b046bd4ae8b2cd8428013badba826c542fea357895da22924` |

La persona que prueba inicia el cronómetro al pulsar **Jugar** y lo detiene al aparecer **Victoria** o **Fin de la expedición**. Usar las flechas, E o Intro en los accesos y los botones en los desafíos. Tras Contención, elegir **Restablecer estación** en el HUD. Probar después **Reiniciar**. Registrar la primera partida con su duración real, aunque caiga fuera de 5–10 minutos.

| Persona y plataforma | Tiempo hasta el almacén | Intentos y tiempo de parejas / puzzle / dados | Final y tiempo total | Orientación, dificultad o bloqueo observado |
|---|---|---|---|---|
| Pendiente de partida humana | | | | |

## Versiones

**Vigente: `9341d79`** (10 de diciembre). Frente a `b7e44c7` solo cambian textos en `scripts/flujo.gd`: se restauran las frases del guion en la intro, la radio, los tres documentos y el epílogo. El interlocutor del epílogo se identifica provisionalmente como «Ingeniero». Los ZIP incluyen además los créditos de parejas (iconos CC BY 3.0), tipografías, rompecabezas y Contención.

Comprobado sobre esta versión: prueba `tests/p0_integracion.tscn`; las frases restauradas en las pantallas de intro, documentos, radio y epílogo cargadas desde cada paquete (`--main-pack`); arranque autónomo de `MATNICHAN.exe`; paquete Web servido por HTTP en un navegador, desde el menú y la intro hasta el exterior, sin errores en consola. No se hizo una partida humana completa.

**Reversión.** La candidata anterior se conserva en el mismo borrador de Releases:

| ZIP anterior | SHA-256 |
|---|---|
| MATNICHAN-Windows-b7e44c7.zip | `d581d86bc7fea7424b4d12404e23cb407d8cbd98bca856bd8d9729095ea19604` |
| MATNICHAN-Web-b7e44c7.zip | `daf29eb1c3555404f5c482af0fd43855d18b1df3c72e40f6a90b052c61c6f1fb` |

Para volver atrás basta con entregar esos ZIP. En el código: `git revert 9341d79`. Las secciones siguientes describen las pruebas originales sobre `b7e44c7`.

## Resultados reproducibles

Se clonó la candidata con Git en una carpeta vacía sin caché de Godot, se importó y se arrancó su escena principal. Desde esa misma copia se exportaron Web y Windows en modo release. El ejecutable autónomo abrió con OpenGL en Windows x64. En Chrome, la exportación descargó PCK y WASM por HTTP local y recibió entradas de teclado hasta entrar en el mapa. [Arranque Windows](evidencias-integracion/entrega/arranque-windows.txt) · [menú web](evidencias-integracion/entrega/web-menu.png) · [intro web](evidencias-integracion/entrega/web-intro.png) · [exterior web](evidencias-integracion/entrega/web-exterior.png).

La prueba funcional en Godot ejercitó movimiento, retorno, los seis objetos de la mochila, la radio, los movimientos legales del tablero, la tarjeta, los tres resultados de Contención y el reinicio. La marcha hasta cada acceso se probó con entradas direccionales y E. El cuerpo colisionó en los cuatro bordes. Las secuencias de prueba aceleran decisiones y fijan el azar del combate para cubrir sus resultados. La duración y dificultad percibida quedan para el registro humano. [Flujo](evidencias-integracion/entrega/flujo.txt) · [recorrido y bordes](evidencias-integracion/entrega/recorrido.txt) · [fotogramas de reacción comprobados](evidencias-integracion/entrega/gestos.txt).

| Regla observada | Resultado |
|---|---|
| Inicio y entrada | 60 de cada recurso. Cada entrada cuesta 10 de agua, 8 de comida y 10 de energía. El abandono conserva ese coste. |
| Almacén | Seis parejas, máximo de 18 intentos. Cada suministro encontrado pasa a la mochila. La victoria entrega 25 de agua y 20 de comida. |
| Laboratorio | La credencial resuelta habilita Contención y devuelve 25 de salud. |
| Contención | El impulso suma 1 a la tirada y cuesta 5 de energía. El gasto se liquida una vez. La victoria entrega 25 de energía y la llave. |
| Finales | Cada derrota resta 15 de salud. A cero termina la expedición. Con la llave se puede restablecer la estación. El reinicio limpia progreso, inventario y mensajes. |

## Revisión artística de Mateo

| Momento | Evidencia en la candidata | Observación y propuesta para decisión |
|---|---|---|
| Apertura y desenlace | [Menú](evidencias-integracion/entrega/menu.png) · [Introducción](evidencias-integracion/entrega/intro.png) · [Victoria](evidencias-integracion/entrega/victoria.png) · [Derrota](evidencias-integracion/entrega/derrota.png) | El fondo plano y el panel pequeño dejan mucho espacio vacío; los niveles tienen mayor densidad visual. Probar una jerarquía común de título y encuadre en una maqueta. |
| Exterior y HUD | [Recorrido](evidencias-integracion/entrega/exterior.png) · [Marcha en cuatro direcciones](evidencias-integracion/entrega/marcha.gif) · [Escala anterior](evidencias-integracion/entrega/escala-antes.png) · [Escala aplicada](evidencias-integracion/entrega/escala-despues.png) | El terreno tiene detalle continuo y el Cartógrafo de 24×40 tiene bordes discretos. El fondo ocre compite con el casco. Ensayar una sombra de contacto y revisar legibilidad sobre cruces de carretera. |
| Interiores y acceso | [Almacén](evidencias-integracion/entrega/almacen.png) · [Laboratorio](evidencias-integracion/entrega/laboratorio.png) · [Contención](evidencias-integracion/entrega/contencion.png) · [Interacción](evidencias-integracion/entrega/acceso.png) | La antesala usa la composición provisional y el desafío de Nicolain usa un fondo y encabezado propios. Comparar marcos, tamaños de título y color de acción antes de unificar estilos. |
| Objetos y comunicaciones | [Mochila con seis objetos](evidencias-integracion/entrega/mochila.png) · [Radio](evidencias-integracion/entrega/radio.png) · [Daño](evidencias-integracion/entrega/dano.png) | El registro del HUD y la mochila usan controles básicos; el inventario del almacén ya tiene lenguaje de cuaderno. Evaluar con Mateo si reutilizar sus rótulos y tratamiento de iconos. |

Las capturas de escala son el par de calibración del issue #13. Las demás evidencias de esta sección se renderizaron con la candidata. El GIF es un recorte del juego a escala de píxel original. El Cartógrafo mantiene el concepto A y la referencia expresiva de Lucca. Las propuestas de estilo esperan decisión de Mateo.

## Secuencia de fusión para el equipo humano

Se probaron las seis parejas entre #10 (`192b9cb`), #12 (`7a702bb`), #14 (`893d1b0`) y #15 (código `b7e44c7`) con `git merge-tree`. Las seis se integran sin conflicto textual. Además se construyó un árbol conjunto temporal con historial de Chanty y se ejecutó la prueba P0 completa. [Resultado del árbol conjunto](evidencias-integracion/entrega/conjunto-flujo.txt).

1. **Incorporar la historia de Chanty al PR #15.** Desde la rama de integración, el equipo incorpora `chanty@e8441c8` con un commit de fusión. Resolver `project.godot`, `scenes/core/mapa_completo.tscn` y `docs/mapa-chanty.md` con las versiones de la candidata. Retienen menú, Estado, cámara integrada y autorización actual. Verificar `git diff --exit-code e8441c8 HEAD -- assets/mapa_exterior`. La rama de Nicolain en `44a2330` ya es antecesora de #15.
2. **Fusionar #12 en su base actual, la rama de #10**, tras revisión artística de Mateo. Mantener abierta la rama de #10 hasta incorporar ese resultado. Así #12 aporta los recursos de producción y sus evidencias en la rama que contiene sus dependencias.
3. **Fusionar #14 en develop.** Incorpora la dirección artística rescatada y la contribución de Claude, incluida la exclusión de docs y tools de la importación de Godot.
4. **Fusionar #15 en develop.** Preservar commits de integración de Astra y los de Nicolain y Chanty mediante commits de fusión. Probar F5, las entradas y el P0.
5. **Fusionar #10 ampliado en develop.** Conserva la cadena de arte anterior y la revisión #12. Repetir importación y prueba completa sobre la punta real. La candidata autónoma del paso 4 permite la partida humana aunque la revisión de arte siga abierta.

En el ensayo final, project.godot coincide con #15. Los tres PNG provisionales de interiores/compuerta y la hoja del Cartógrafo coinciden por ruta y contenido entre #12 y #15. También coinciden diez PNG de recursos compartidos. Las únicas repeticiones binarias entre PNG y sonidos en rutas distintas son tres pares de poses de calibración COR-03 (abajo, arriba y lado, cuadros 0 y 2). Conservar sus nombres mantiene la secuencia histórica. El exterior alternativo queda en la colección artística, fuera del recorrido jugable. La propuesta usa commits de fusión para conservar autorías y referencias. Revalidar si cambia alguna punta.

## Decisiones abiertas

- **Chanty:** confirmar el almacén en (−1008, −468), el laboratorio en (1080, 84) y Contención en (−976, 484), o marcar los centros corregidos. Indicar qué edificios, escombros o tramos del terreno deben impedir el paso, con sus contornos. Hoy el interior del mapa es transitable y solo el perímetro tiene colisión. Añadir el nombre de la herramienta generativa al registro de procedencia. [Plano para anotación](evidencias-integracion/entrega/accesos.jpg).
- **Equipo de prueba:** registrar duración, intentos y dificultades de una partida humana. El objetivo de 5–10 minutos sigue sin medición humana.
- **Mateo y equipo:** decidir las propuestas visuales, las fusiones y la publicación académica.

