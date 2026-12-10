# ART-001 — Registro de decisiones artísticas

Mateo aprueba o rechaza cada decisión. Mientras no lo haga, todas están **propuestas**. Si Mateo cambia una, se ajusta la biblioteca o la escena y se vuelve a renderizar. La cámara no se toca.

| # | Decisión | Versión | Motivo | Estado |
|---|---|---|---|---|
| D01 | Cámara ortográfica 30°/45°, 1920×1080, baldosa 128×64 px, origen en (960, 668), sol fijo desde arriba-izquierda | v01 | Contrato del manual §4. v02 lo conserva sin cambios | Técnica; la verifica el script |
| D02 | Misma sala de 10×8 m, misma puerta (x 0,5–2,5) y misma zona libre en el centro | v02 | Composición estable, para que las coordenadas de integración casi no cambien | Propuesta |
| D03 | Variante del brief: **B + C**. Distribución mecánica (depósito, colector, tubo de envío) y almacén corporativo (cajas normalizadas, rótulos, terminal) sobre la base brutalista de A | v02 | Es la variante que mejor muestra los tres pilares en una sola sala | Propuesta; Mateo puede pedir A, B o C puras |
| D04 | Muros de 4 m y 0,6 m de grueso, cornisa saliente, pilastras con ménsulas escalonadas y hormigón visto con marcas de tablas de 0,3 m | v02 | Brutalismo: masa, ritmo modular, escala institucional frente a la escala humana | Propuesta |
| D05 | Acceso con portal profundo (jambas y dintel salientes 0,45 m), puerta corredera blindada entreabierta, franjas ámbar/carbón y pasillo iluminado detrás | v02 | La entrada se lee al primer vistazo (criterio de aprobación del brief) | Propuesta |
| D06 | Pintura corporativa SIA (verde `#526B42`) en el primer metro de los muros, con filete crema | v02 | Identidad SIA sin logotipos gigantes; la pintura descascarada cuenta el abandono | Propuesta |
| D07 | Símbolo SIA provisional: tres nodos unidos alrededor de un vacío central (marcas.md §1) | v02 | Necesario para probar la identidad en placas, terminal y cartel | **Provisional**, no es emblema final (ART-006) |
| D08 | Textos horneados cortos: «ALMACÉN 03», «SECTOR A · RACIONES», «SECTOR B · AGUA», «ASISTENCIA UNIVERSAL», «ENVÍO», códigos A-01…A-05, R24-xxx, AGUA-01, SUB-03, M-0341, y el lema P08 | v02 | Rótulos breves y ambientales, permitidos por el manual §4. Están en la colección `TEXTOS` del .blend: se ocultan y se vuelve a renderizar si hay que cambiarlos | Propuesta |
| D09 | Fuentes: Inter y DejaVu Sans Mono, las dos incluidas en Blender (OFL / licencia libre de Bitstream Vera) | v02 | No requieren descarga ni gasto. Son marcadores hasta elegir la tipografía display del manual §2 | Provisional |
| D10 | Steampunk funcional: depósito de presión, colector con válvula y manómetros, dos líneas (cobre y hierro) con bridas y abrazaderas, tubo de envío por cápsulas conectado a la terminal | v02 | Cada pieza tiene una función legible (presión, distribución, envío). Sin engranajes decorativos | Propuesta |
| D11 | Desgaste procedural en todos los materiales: humedad en el primer metro, chorreones, pintura saltada que deja ver hierro u óxido, cardenillo en el cobre y polvo en las caras horizontales | v02 | Decadencia coherente con el uso, sin texturas externas ni licencias de terceros | Propuesta |
| D12 | Luz dominante ámbar con apliques de jaula en las pilastras y la jamba, verde tenue en la terminal y ámbar tenue en el pasillo | v02 | «Un color dominante por sala» (manual §4). El verde queda reservado a la terminal interactiva | Propuesta |
| D13 | Vegetación localizada: musgo en cornisas y rincones, enredaderas en dos puntos y helechos en las grietas | v02 | Recupera la estructura sin tapar objetos interactivos | Propuesta |
| D14 | Cosas que se evitaron a propósito: puertas circulares con engranaje, mascotas o logotipos de franquicias, monitores de escritorio estilo retro-futurista conocido y engranajes sin función | v02 | Restricción «no copiar Fallout» y manual §1 | Regla |

## Para la siguiente revisión (decide Mateo)

1. Si aprueba la variante B + C (D03) o prefiere otra.
2. Si mantiene la pintura verde en el primer metro de los muros (D06).
3. El texto final de los rótulos (D08) y si alguno debe salir del fondo para ir como `Label` en Godot.
4. Si la intensidad de la luz y del desgaste está bien o hay que bajarla para mejorar la legibilidad.

Cuando Mateo apruebe, D04–D13 pasan a ser el sistema visual de ART-002, ART-003 y ART-004. En esas salas cambian el propósito, los objetos y la luz dominante.
