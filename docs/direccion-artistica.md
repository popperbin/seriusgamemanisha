# MATNICHAN — Manual de dirección artística

Versión 0.1 · 9 de diciembre de 2026 · Responsable creativo: Mateo.
Dirección aprobada: steampunk, brutalismo, diseño industrial y decadencia postapocalíptica; isométrico prerenderizado; tres identidades gráficas. Paletas extendidas, tipografías concretas, emblemas, dimensiones y acabados son propuestas de producción por validar. Este documento complementa el [GDD](diseno.md), la [biblia](lore.md) y [marcas](marcas.md); no modifica las mecánicas ni el alcance del MVP.

## 1. Concepto: la máquina que prometió resolverlo todo

Una civilización de inteligencia artificial avanzada construida sobre una cultura visual de máquinas tangibles. Vapor, presión, latón, hierro fundido, cerámica, cables, relés, interruptores, medidores, condensadores y terminales conviven con infraestructura eléctrica, hidráulica y computacional. SIA y UTOPIA no son máquinas de vapor que piensan: sus sistemas avanzados funcionan con energía y electrónica; el steampunk define la cultura material, las interfaces, la apariencia mecánica y la industria. No hace falta explicar la ingeniería real de cada dispositivo ni cambiar la historia de las superinteligencias.

Cuatro pilares:
- Steampunk industrial: mecanismos funcionales visibles, válvulas, tuberías, instrumentos analógicos, metal y remaches. Evitar engranajes gratuitos, disfraces victorianos obligatorios y saturación de latón.
- Brutalismo: masas monumentales de hormigón, entradas profundas, módulos repetidos, estructuras de servicio y señalética integrada. Contraste entre arquitectura institucional y escala humana.
- Diseño industrial: cada objeto debe parecer fabricado para una función. Siluetas claras, piezas modulares, números de serie, placas de mantenimiento, capas de pintura y desgaste coherente con el uso.
- Decadencia postapocalíptica: humedad, óxido, polvo, pintura descascarada, vegetación que recupera estructuras y zonas abandonadas. La destrucción no debe ocultar los objetos interactivos ni convertir todo en ruido visual.

Contexto espacial: región montañosa latinoamericana ficticia, laderas húmedas, túneles, centrales hidroeléctricas y vegetación. Evitar una representación calcada de países, marcas o franquicias reales.

## 2. Identidad gráfica: tres voces

| Identidad | Propósito | Gramática visual | Símbolo preliminar |
|---|---|---|---|
| MATNICHAN: Última Señal | Marca del videojuego, exterior al mundo | Tipografía robusta, composición sobria, señal incompleta, metal y desgaste moderado | Onda o antena interrumpida; explorar wordmark |
| SIA | Marca corporativa dentro del mundo | Diseño optimista y comercial, jerarquía modular, líneas precisas, planes y etiquetas de servicio | Tres nodos conectados; geometría abierta |
| UTOPIA | Marca institucional dentro del mundo | Simetría, módulos radiales, diagramas y composiciones monumentales | Nodos en torno a un centro; geometría radial |

SIA y UTOPIA comparten la cultura material steampunk, pero no sus emblemas, voz, diagramas ni composición. No basarse solo en el color para distinguirlas. SIA puede parecer aspiracional; UTOPIA, coordinada y estable. La ironía surge del contraste con sus ruinas, no de representar automáticamente como malvados sus diseños.

Entregables de cada marca: logotipo maestro vectorial editable, versión monocroma clara/oscura, símbolo pequeño legible, versión PNG con transparencia cuando sea necesaria, y una aplicación contextual (cartel, placa o interfaz). No usar emblemas de países reales, marcas de IA existentes ni copiar Fallout. Antes de aprobar símbolos y fuentes, verificar originalidad y licencias.

Tipografía propuesta: una familia display industrial condensada para títulos y señalización; una sans legible para textos y una monoespaciada para códigos y terminales. Mantener como máximo dos familias en el HUD; la textura y el desgaste no deben reducir legibilidad. Probar acentos, ñ y números. Seleccionar familias concretas con licencia compatible y documentarlas antes de empaquetarlas.

## 3. Sistema de color

Se conservan las paletas presentadas a Mateo. La ampliación agrega funciones específicas y materiales, no obliga a usar todos los colores simultáneamente. Valores sRGB hexadecimales de referencia para composición y materiales; los fondos renderizados pueden variar por iluminación y desgaste.

### Mundo actual — base compartida
| Color | HEX | Función |
|---|---|---|
| Carbón | #252A25 | Sombra, contorno, interiores |
| Oliva | #646E48 | Pintura industrial, vegetación apagada |
| Arena | #BBA982 | Hormigón iluminado, polvo, papel viejo |
| Óxido | #956449 | Corrosión y deterioro localizado |
| Acero gris verdoso | #697A73 | Metal, máquinas y zonas frías |

### SIA — corporativa
| Color | HEX | Función |
|---|---|---|
| Verde profundo | #29362C | Fondo de marca |
| Verde corporativo | #526B42 | Pintura y paneles |
| Verde terminal | #A1BF82 | Emisión de terminales, énfasis |
| Crema | #D6CBB0 | Papel, anuncios, contraste |
| Marfil | #EAE7DA | Textos claros, etiquetas |

### UTOPIA — institucional
| Color | HEX | Función |
|---|---|---|
| Carbón rojizo | #402B2A | Fondo y sombras |
| Rojo institucional | #984638 | Emblemas, bloques gráficos |
| Cobre terroso | #B47762 | Paneles, detalles |
| Crema cálida | #DFC3A0 | Papel y señalética |
| Gris marfil | #DAD5C9 | Textos y planos |

### Ampliación steampunk y estados funcionales (propuesta)
| Color | HEX | Función |
|---|---|---|
| Latón envejecido | #A68B50 | Válvulas y medidores |
| Cobre | #A66A45 | Tuberías y bobinas |
| Hierro ennegrecido | #41464A | Maquinaria, marcos |
| Hormigón húmedo | #85867A | Muros y pilares |
| Marfil de instrumentos | #DDD4B8 | Diales, cerámica |
| Ámbar de lámpara | #D7A34D | Luz cálida y aviso |
| Azul técnico | #6797A4 | Agua y señal técnica |
| Rojo de emergencia | #B7493D | Alarma, peligro |
| Blanco de interfaz | #F0EBDD | Texto sobre fondos oscuros |
| Negro de interfaz | #171D1A | Fondo HUD, texto sobre crema |

Regla de composición orientativa: 60–70% neutros/estructura, 20–30% identidad o material dominante, 5–10% acentos. Priorizar contraste, no aplicar como fórmula matemática. Reservar los colores brillantes para señales activas. Separar estado de HUD (agua, comida, salud, energía) de identidad de marca, con icono y texto, nunca únicamente color. Para textos normales buscar contraste al menos 4,5:1; verificar sobre el fondo real, usando respaldo opaco si hace falta. No aprobar una combinación solo por el valor hex.

## 4. Representación isométrica prerenderizada

La estética toma el aspecto clásico de escenarios isométricos prerenderizados: volúmenes 3D, sombras suaves y texturas industriales, exportados como **imágenes 2D**. No cambia Godot a 3D. El MVP mantiene Camera2D, Sprite2D/TextureRect, Area2D y CanvasLayer según el integrador.

Convención de proyección visual 2:1 (ejes del suelo a ±26,565° respecto de la horizontal en pantalla). En Blender, usar cámara ortográfica con azimut 45° y elevación 30° respecto del plano de suelo como punto de partida para ese patrón dimétrico 2:1; ajustar y verificar con una baldosa de prueba, no cambiar el ángulo entre activos. No confundir con isometría matemática estricta, que produce otra proporción. Bloquear cámara, orientación, escala, tamaño de salida e iluminación una vez aprobada la prueba.

### Contrato visual propuesto para el primer ensayo
- Lienzo de referencia del fondo: 1920 × 1080, 16:9; entregar una prueba de tamaño acordado con Chanty antes de producir en lote. No es la resolución de proyecto obligatoria: project.godot todavía no fija dimensiones de ventana.
- Una unidad visual de suelo sugerida: rombo 128 × 64 px en el render de referencia; conservar escala, ejes y origen. Verificar con cuadrícula de calibración y referencia humana. Si el integrador elige otra resolución, escalar todo proporcionalmente; no estirar.
- Luz principal ambiental desde arriba-izquierda de pantalla; sombras hacia abajo-derecha, o una configuración equivalente aprobada en el ensayo. Almacén ámbar, laboratorio verde/azul técnico, contención rojo de emergencia; un color de luz dominante por sala.
- Fondo separado de objetos interactivos, HUD y personaje. Para un espacio estático del MVP, una imagen de fondo con zonas de clic superpuestas basta. No hornear textos largos, cartas, retratos, controles ni indicadores en el fondo.
- Si hay oclusión, exportar capa de primer plano y definir orden de dibujo; no exigir navegación ni colisiones complejas en el MVP. Sprites aislados con transparencia, punto de apoyo en el suelo y sombra separable si se requiere. Nada de rotación arbitraria de sprites para simular otras direcciones.
- Exportar fondos en PNG sin pérdidas; sprites en PNG RGBA con transparencia real, márgenes mínimos acordados y sin damero pintado. Logos maestros SVG; rasterizar cuando convenga y probar en Godot. Audio en formato acordado por integrador. Conservar fuentes editables útiles (.blend/.kra/.svg) sin subir paquetes excesivos ni duplicar binarios; fuentes grandes enlazadas en catálogo.
- No confundir una imagen generada por IA con un recurso terminado: validar ángulos, escala, siluetas, sombras, elementos repetidos, textos y transparencias. Blender permite reproducir cámara y materiales, por eso será la referencia de consistencia para producción posterior.

## 5. Escenario de referencia y sistema modular

Primer ancla visual: [ART-001 — Búnker de abastecimiento](referencias-visuales/art-001-abastecimiento.md). Debe representar el mundo SIA, la monumentalidad brutalista, la mecánica steampunk y el deterioro húmedo. Una terminal, cajas y señalización de abastecimiento, tuberías y una escala humana suficiente. No necesita personaje animado ni marcas definitivas para aprobar la prueba.

Tras aprobar ART-001, reutilizar cámara, materiales, altura de puertas, escala, valores de luz y proporción del suelo para el mapa exterior, laboratorio y contención. Cambiar propósito de sala, objetos y luz dominante; evitar cuatro escenas visualmente incoherentes. El mapa exterior requiere pruebas propias de legibilidad de las tres instalaciones.

## 6. Producción y responsabilidades

Mateo decide la visión, revisa las referencias y aprueba identidad y acabado; ChatGPT ayuda en conceptos, exploraciones visuales, redacción y criterios de revisión; Flow o el generador disponible sirve para variantes y arte conceptual; Figma para tablero y UI; Krita para composición, retoque y transparencia; Blender para geometría, iluminación, cámara bloqueada y prerender; Claude para automatización, procesamiento de imágenes, scripts de exportación y apoyo técnico bajo revisión; Chanty integra mapa/UI y Nicolain niveles/minijuegos según [sprints](sprints.md). Ninguna herramienta cambia el reparto del equipo ni sustituye la revisión humana.

Flujo de cada activo:
1. Registrar ID y brief; acordar dimensiones y función con integrador.
2. Explorar 2–3 variantes en referencias-visuales; no producir toda una serie aún.
3. Mateo escoge una variante, documenta cambios y aprueba el concepto.
4. Crear fuente reproducible y exportación, validar transparencia y licencia.
5. Integrador sustituye marcador provisional sin romper escenas, comprueba HUD/clics a la resolución de juego y devuelve captura.
6. Registrar estado, ruta, versión, autor/herramienta, licencia y evidencia en catálogo. Solo entonces considerar integrado.

Reglas Git: una rama artística por encargo coordinada con el dueño de escena; PR hacia develop, no modificar main ni mezclar arte y lógica sin acuerdo. No trasladar trabajo a servicios externos ni incurrir en gastos sin autorización. Proteger calendario del MVP: si el arte no está listo, integrar marcadores provisionales y reemplazar después. Los cambios de estilo no bloquean el contrato Estado/terminado ni cambian el registro de radio del HUD.

Ver [catálogo de activos](catalogo-assets.md) y [referencias](referencias-visuales/README.md).
