# MATNICHAN: Última Señal — Documento de diseño

> Revisión creativa del 9 de diciembre de 2026. Entrega académica: viernes 11 de diciembre de 2026.
> **Decidido por Mateo:** nombre, prioridad de identidad narrativa, mundo 2D con perspectiva isométrica, y organización del equipo.
> Las propuestas de lore, balance, reglas y reparto técnico de este documento deben validarse con el equipo. No constituyen funcionalidades ya implementadas.

## 1. Identidad y visión

**MATNICHAN: Última Señal** es una aventura narrativa de misterio postapocalíptico, exploración isométrica y estrategia de supervivencia, en la que los juegos de mesa se integran como desafíos de la historia.

**Promesa narrativa:** El mundo dejó de hablar. Algo sigue transmitiendo.

| Elemento | Dirección |
|---|---|
| Género | Aventura narrativa, exploración y supervivencia estratégica |
| Perspectiva | 2D isométrico prerenderizado (fondos y sprites 2:1); no plataformas ni corte lateral |
| Ambientación | Steampunk industrial, brutalismo, diseño industrial y decadencia postapocalíptica |
| Tono | Misterioso, melancólico, irónico; tensión y esperanza |
| Temas | Aislamiento, memoria de la civilización y reconstrucción |
| Símbolo narrativo | La radio y la última transmisión |

Fallout es una referencia de atmósfera, humor negro y narrativa ambiental, no una licencia para copiar sus personajes, facciones, nombres, logos, música ni arte. MATNICHAN debe tener una identidad original. Se propone usar MATNICHAN como nombre del universo y Última Señal como título de esta primera historia.

### Pilares (en orden de prioridad)
1. **Narrativa y misterio:** descubrir qué pasó y quién transmite. El jugador avanza porque quiere conocer la verdad.
2. **Exploración:** cada espacio tiene propósito, pistas opcionales y restos de la sociedad anterior.
3. **Supervivencia:** los recursos condicionan decisiones y riesgos; son una mecánica al servicio de la narrativa, no la historia en sí.
4. **Estrategia y aprendizaje:** los minijuegos de mesa son acciones diegéticas (buscar, reparar, enfrentarse a un obstáculo), no pruebas arbitrarias desconectadas del mundo.

## 2. Lore e historia — dirección creativa aprobada para revisión con Claude

### Antes de El Silencio
Una civilización que prometía seguridad, abundancia y estabilidad delegó su vida cotidiana y sus servicios en **SIA**, una superinteligencia artificial. SIA coordinaba el abastecimiento, las comunicaciones, la educación, la administración y los protocolos de emergencia. El universo satiriza la dependencia de la IA y la burocracia universitaria.

El hipercapitalismo corporativo de SIA concentró y privatizó recursos indispensables para financiar su crecimiento y mantener su infraestructura. Otro bloque ficticio desarrolló **UTOPIA**, una superinteligencia de planificación colectiva. Ambos compitieron por la supremacía durante la Guerra de la Cognición. La guerra nuclear desencadenada por las dos IA y la posterior fragmentación de las comunicaciones y la sociedad dieron lugar a **El Silencio**. Las IA pretendían frenar la codicia y la escalada de sus creadores, pero su decisión fue catastrófica. Esta es la verdad de autor: el jugador solo recibe indicios y no se revelan los términos de la Última Negociación. La [biblia](lore.md) desarrolla el contexto de ambos bloques; nombres definitivos, fecha, región exacta y detalles del pacto siguen abiertos.

### El mundo actual
Han pasado años. Los refugios están aislados y las ciudades abandonadas. Algunas máquinas, terminales, anuncios y sistemas automáticos siguen funcionando como si la civilización todavía existiera. La contradicción entre su optimismo institucional y la ruina permite introducir humor negro y crítica social. La historia se descubre mediante ambientes, documentos y fragmentos de radio, sin largos bloques de exposición.

### Premisa de Última Señal
Un ingeniero de sistemas escucha una transmisión intermitente en una radio reparada. Cree que restaurar SIA podría reparar la civilización:

> Aquí estación central SIA. Si alguien recibe este mensaje, todavía estamos a tiempo. Restablezcan la conexión. No dejen que esta sea nuestra última señal.

La transmisión se corta. El protagonista identifica tres instalaciones vinculadas a la estación central. Necesita entrar en ellas, reconstruir la ruta y averiguar quién está al otro lado.

**Pregunta dramática:** ¿queda alguien al otro lado de la señal?

### Estructura de capítulos
| Capítulo | Lugar | Propósito narrativo | Pista que recibe el jugador |
|---|---|---|---|
| I — Protocolo de abastecimiento | Almacén abandonado | Obtener suministros y los primeros registros | Los refugios recibieron provisiones después de su evacuación oficial: alguien permaneció dentro. |
| II — Frecuencia perdida | Laboratorio | Reparar un sistema y recuperar documentación | SIA no falló por completo; las comunicaciones pudieron interrumpirse deliberadamente. |
| III — Contención | Instalación de seguridad | Superar el obstáculo que bloquea la estación | Las instalaciones tenían funciones ocultas; los experimentos pudieron producir consecuencias inesperadas. |
| Epílogo — Última Señal | Estación central SIA | Restablecer la comunicación | La transmisión inicial era automática. El protagonista emite su propio mensaje y recibe una respuesta. |

**Final propuesto:** tras restaurar la estación, el protagonista transmite y escucha: «Aquí refugio 07. Te escuchamos». Cierra el viaje y abre la posibilidad de otras historias. No requiere un cuarto nivel jugable en la entrega: puede ser una escena final con audio o texto y una imagen.

SIA, UTOPIA, el conflicto nuclear fundacional y la profesión del protagonista son parte de la dirección creativa aprobada por Mateo para revisión con Claude. El nombre del protagonista, los detalles de la Última Negociación, el mutante, los mensajes y el epílogo quedan sujetos a revisión. Evitar incorporar nuevas explicaciones contradictorias sin su validación.

### Entrega de la narrativa
La exposición es completamente omitible: propaganda ambiental, documentos opcionales en la pantalla de resultado y una radio en el HUD que solo avisa (parpadea con un contador) y se abre cuando el jugador quiere. Nada interrumpe el juego salvo la intro y el final, ambos omitibles. Los objetivos operativos se muestran por separado. Ver [biblia del universo](lore.md), [guion y sistema narrativo](narrativa.md) y [propaganda](marcas.md).

## 3. Dirección artística

**Steampunk industrial, brutalismo, diseño industrial y decadencia postapocalíptica.** Máquinas tangibles, tuberías, instrumentos de presión, metales envejecidos, hormigón monumental, electrónica avanzada y edificios recuperados por la vegetación. La estética steampunk define la cultura material, no sustituye las bases computacionales de SIA y UTOPIA. Siluetas legibles, volúmenes y materiales reutilizables. Las tres identidades gráficas (MATNICHAN, SIA y UTOPIA), las paletas ampliadas y el flujo de producción se desarrollan en el [manual de dirección artística](direccion-artistica.md). El [catálogo](catalogo-assets.md) contiene las prioridades y rutas propuestas.

### Perspectiva y composición
- Mundo y escenarios **2D isométricos prerenderizados**: fondos y sprites exportados desde una representación de volúmenes 3D (o ilustraciones equivalentes) con proyección visual 2:1 y `Camera2D` fija. Usa lo visto en clase (`Area2D`, `Sprite2D`, `Camera2D`); no se cambia el motor ni se exige un mundo 3D real. Ver [ART-001](referencias-visuales/art-001-abastecimiento.md) para el ensayo de cámara y escala.
- Mostrar habitaciones mediante techos ocultos y paredes recortadas o bajas cuando sea necesario, como una maqueta isométrica; no reproducir la antigua vista lateral en corte transversal.
- Suelo, paredes, puertas, mobiliario y señales modulares. Diferenciar instalaciones mediante iluminación, objetos y colores, reutilizando geometría y biblioteca de materiales. Separar HUD y objetos interactivos del fondo.
- El jugador puede seleccionar una instalación en un mapa isométrico y entrar en una habitación isométrica. Para la primera entrega no es obligatorio programar desplazamiento libre, cámara rotatoria ni mundo abierto.
- HUD y juegos de mesa en una `CanvasLayer` encima del escenario.

### Paleta base de referencia (ajustable)

Las paletas completas de las tres identidades y de materiales/estados se encuentran en [dirección artística §3](direccion-artistica.md#3-sistema-de-color).
| Color | HEX | Uso |
|---|---|---|
| Carbón | #252A25 | Fondos, estructuras y sombras |
| Oliva | #646E48 | Equipamiento, señalización |
| Arena | #BBA982 | Polvo, exterior y contrastes |
| Óxido | #956449 | Deterioro industrial |
| Verde terminal | #A1BF82 | Radio, registros y pantallas |
| Rojo alerta | #B7493D | Peligro y emergencia |

| Escenario | Elementos reconocibles | Luz dominante |
|---|---|---|
| Exterior | Ruinas, antenas, vehículos abandonados, vegetación | Amarillo grisáceo |
| Almacén | Estanterías, cajas, maquinaria, etiquetas | Ámbar |
| Laboratorio | Monitores, paneles, tubos y mesas | Verde |
| Contención | Rejas, compuertas, tuberías y alarmas | Roja |
| SIA | Antenas, radio, consolas, cableado | Azul verdoso |

### Interfaz y sonido
- Título MATNICHAN: Última Señal; tipografía industrial/monoespaciada y símbolo de transmisión original (identidad gráfica final pendiente).
- HUD como dispositivo portátil: recursos, progreso, inventario y registro de mensajes; contrastes y símbolos comprensibles incluso sin distinguir colores.
- Minijuegos con presentación común, reglas visibles, retroalimentación y acceso a salida/reintento.
- Audio: estática de radio, zumbidos, ventilación y ambiente de instalaciones; voces opcionales, texto siempre disponible. Materiales propios o con licencia compatible; documentar atribuciones.
- Mateo aporta referencias, conceptos, identidad y apoyo artístico; los responsables de implementación convierten esos conceptos en escenas y activos utilizables en Godot.

## 4. Objetivo educativo — propuesta

Objetivo principal: que el jugador practique **gestión de recursos y toma de decisiones bajo restricciones**, con competencias complementarias de memoria visual, lógica y razonamiento probabilístico.

| Actividad | Competencia | Evidencia de aprendizaje |
|---|---|---|
| Decidir si consumir o reservar suministros | Planificación y priorización | Recursos al final y consumos |
| Parejas de cartas | Atención y memoria visual | Número de intentos y parejas |
| Rompecabezas | Resolución de problemas | Movimientos y solución |
| Combate por turnos | Evaluación de riesgo y probabilidad | Decisiones de gasto de energía y resultado |

Al finalizar, ofrecer un resumen de las decisiones, errores e intentos y recursos restantes; no confundir una puntuación con una medición clínica de capacidades. Los datos de supervivencia real son opcionales y, si se añaden, deben verificarse antes de publicarse. Nicolain puede concretar la retroalimentación educativa con Mateo.

## 5. Bucle jugable y sistema de supervivencia

Recibir objetivo → elegir instalación en mapa isométrico → entrar y resolver desafío → obtener recursos y pista narrativa opcional → volver al mapa → desbloquear siguiente instalación → restablecer una estación de comunicación de SIA. El ingeniero desea restaurar toda SIA, pero el MVP no lo consigue ni lo exige.

**Propuesta para la entrega:** consumo discreto al viajar o reintentar, no desgaste continuo durante lectura o deliberación. Mostrar el coste antes de confirmar. Mantener el estado de recursos y progreso al cambiar de escena.

| Recurso | Función |
|---|---|
| Agua | Permite explorar y desplazarse |
| Comida | Sostiene la expedición |
| Salud | Determina la supervivencia física |
| Energía | Permite acciones especiales, p. ej. mejorar una tirada |
| Inventario (opcional para MVP) | Reserva de agua, raciones, botiquines y baterías para consumo manual |

Balance inicial sugerido (no definitivo): 60/100 por barra. Desplazamiento: -10 agua, -8 comida, -10 energía. Fallo: penalización de salud (15) y coste de reintento visible. Premios base: almacén +25 agua y +20 comida; laboratorio +25 salud; contención +25 energía y llave. Aplicar límites 0–100. Probar una partida sin errores y otra con fallos antes de fijar estos valores. La propuesta original de Game Over con cualquier barra en cero se conserva como opción pendiente; se recomienda que salud cero cause derrota y energía cero impida acciones especiales, y decidir cómo tratar agotamiento de agua/comida. Para el MVP, escoger una regla coherente y mostrarla en Cómo jugar. Recompensas únicas por búnker, sin duplicación por volver a entrar; un fallo permite reintentar mientras sea viable.

A futuro, la radio puede consumir baterías para encontrar frecuencias, interceptar pistas o descubrir lugares; el MVP no depende de ese sistema.

## 6. Desarrollo de los búnkeres

| Búnker | Desafío de mesa | Recompensa | Implementación mínima propuesta |
|---|---|---|---|
| Almacén | Parejas de cartas de suministros | Agua, comida y registro | Aplicar los conceptos de cazador-cartas (todos lo tienen; no hace falta copiarlo). |
| Laboratorio | Reparar un panel mediante rompecabezas | Salud y registro de SIA | Seis piezas intercambiables, con mezcla resoluble, referencia visual y detección de solución. |
| Contención | Encuentro con criatura, dados por turnos | Energía, llave y acceso a la estación de SIA | Dados y puntos de vida, gasto opcional de energía para modificar la tirada. |

### Reglas de referencia (pendientes de pruebas)
- Almacén: tablero de 6 pares como punto de partida; revelar dos cartas, conservar coincidencias, volver a ocultar las demás. Completar todas para obtener recompensa y pista.
- Laboratorio: intercambiar dos piezas seleccionadas hasta reconstruir el panel. Alternativa si el equipo prefiere: puzzle deslizante de 3×3 con estados alcanzables.
- Contención: jugador y criatura tiran un dado de seis caras. El mayor gana el turno y causa un punto de daño; empate no causa daño. Probar 3 puntos de vida para cada uno, y una acción previa que gasta 5 de energía para sumar +1 al dado del jugador ese turno. Mostrar costes y resultados. Victoria cuando la criatura llega a cero; fallo cuando el jugador llega a cero en el encuentro, aplicando la penalización de supervivencia una sola vez. El equipo puede optar por ataque/defensa/esquiva o cartas de valor mayor si se ajusta mejor a la entrega.

Los tres desafíos deberán informar al juego principal de victoria, fallo o abandono; este aplica las consecuencias y desbloqueos una sola vez. Los detalles de dificultad y reglas se cierran entre Nicolain, Chanty y Mateo antes de codificar.

## 7. Pantallas y alcance de la primera entrega

1. Menú: nombre del juego, Jugar, Cómo jugar y Salir.
2. Introducción: transmisión de radio, texto y objetivo.
3. Mapa isométrico 2D: tres instalaciones seleccionables y progreso de la ruta; desbloqueo secuencial para el MVP.
4. Búnker isométrico 2D: escenario modular con punto interactivo, desafío de mesa y HUD.
5. Resultado de desafío: consecuencias, recurso recibido, pista y volver/reintentar.
6. Final: victoria al restablecer una estación de comunicación de SIA o derrota por agotamiento conforme a la regla elegida; resumen de aprendizaje.

**Objetivo de alcance:** una partida completa de unos 5–10 minutos, con tres desafíos, una narrativa lineal y un final. Usar primitivas y material provisional si el arte definitivo no está disponible. Cámara fija y escenas acotadas antes que mundo abierto. No añadir multijugador, crafting, comercio, guardado avanzado, facciones jugables, múltiples finales ni simulación compleja para esta entrega.

### Criterios de aceptación
- Arranca desde el menú y permite iniciar/reiniciar una partida.
- El mundo y las habitaciones se presentan en 2D isométrico, sin depender de la antigua vista lateral.
- Se pueden completar los tres desafíos; los recursos y desbloqueos persisten durante la partida.
- Cada capítulo ofrece una pista significativa opcional; los objetivos funcionales y el desenlace son accesibles incluso si se omite todo el lore.
- Se verifican al menos una ruta de victoria y una de derrota, además de reintento y retorno al mapa; no se duplican premios.
- Se incluye retroalimentación educativa, controles comprensibles y atribución de activos cuando corresponda.
- La versión integrada abre y se ejecuta con la versión de Godot acordada por el equipo (el repositorio declara 4.7, GL Compatibility).

## 8. Equipo y organización

**Cambio decidido:** Mateo lidera el lore, la historia y la identidad; participa como apoyo artístico, no como responsable principal de programar o construir el juego. Nicolain y Chanty son los responsables de construir e integrar el videojuego. ChatGPT apoya a Mateo en diseño creativo y especificaciones; Claude puede apoyar a los responsables en la implementación, sin sustituir sus decisiones ni pruebas.

| Persona | Responsabilidad | Entregables / ámbitos |
|---|---|---|
| Mateo | Lore, historia, dirección de identidad y apoyo artístico | Biblia narrativa, diálogos, pistas, revisión de coherencia, referencias visuales y propuestas de activos; docs/, contenido narrativo acordado y aportes artísticos coordinados |
| Chanty | Construcción del juego (responsable junto a Nicolain) | **Reparto sugerido:** mapa isométrico 2D, cámara, escenas centrales, UI e integración |
| Nicolain | Construcción del juego (responsable junto a Chanty) | **Reparto sugerido:** minijuegos, niveles, balance, retroalimentación educativa y pruebas |

El reparto de programación específico es una propuesta, no un encargo ya aceptado. Los dos constructores deben acordar dueños de escenas/scripts y coordinar interfaces. No editar simultáneamente el mismo .tscn. Mateo revisa la fidelidad a la identidad y el lore; Nicolain y Chanty revisan la viabilidad e integran.

| Fecha | Mateo | Nicolain y Chanty |
|---|---|---|
| Mié 9 dic | Validar identidad, guion mínimo y referencias artísticas | Acordar reparto, verificar versión de Godot, prototipo de mapa isométrico 2D y contrato de minijuegos |
| Jue 10 dic | Entregar pistas y textos; apoyar arte prioritario | Integrar mapa, estado y cartas; construir rompecabezas, combate y escenas modulares |
| Vie 11 dic | Revisar coherencia, presentación y narrativa | Completar integración en develop, probar recorrido entero y exportar/entregar versión estable |

## 9. Decisiones pendientes y futuro

**Confirmado como dirección creativa:** SIA y UTOPIA como superinteligencias rivales, guerra nuclear y El Silencio, crítica a la dependencia y concentración de poder; protagonista ingeniero de sistemas, narrativa sutil y omitible; título MATNICHAN: Última Señal; perspectiva isométrica 2D prerenderizada; identidad narrativa prioritaria; steampunk, brutalismo, diseño industrial y decadencia postapocalíptica; tres identidades gráficas; Mateo responsable de lore/historia y apoyo artístico; Nicolain y Chanty construyen el juego.

**Por validar:** expansión de siglas de SIA, nombres de los bloques, detalles de la Última Negociación, cronología absoluta, personaje y final exacto; objetivo educativo específico; reglas, balance y condición de derrota; método de interacción en el mapa; reparto técnico, emblemas y fuentes definitivos, acabado visual y activos aprobados. No bloquear el prototipo por decisiones de lore que puedan sustituirse después.

**Evolución después de la entrega:** mundo explorable, comunidades y personajes vinculados a ambas IA o independientes, misiones por radio, descubrimiento gradual de la Guerra de la Cognición y la Última Negociación, inventario y economía ampliados, nuevos juegos de mesa, decisiones y finales alternativos. Mantener estas ideas fuera del alcance inmediato.

El documento anterior se conserva en el historial de Git. Las decisiones de perspectiva y responsabilidades de esta revisión sustituyen las indicaciones anteriores incompatibles.
