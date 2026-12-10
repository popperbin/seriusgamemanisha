# P1 · Escala del Cartógrafo de señales

Mateo eligió el concepto A. Estas tres poses frontales de reposo sirven para elegir el tamaño de producción. Se dibujaron por grupos de píxeles a partir del frente de la [ilustración original](../a_cartografo.png), conservando el casco ocre, las gafas elevadas, los puños remangados, la antena a la derecha del observador y el medidor a la izquierda. Las tres comparten postura, paleta y pivote al centro del borde inferior.

![Fila superior a 1× e inferior a 6× con vecino más cercano](comparativa_nearest.png)

| Lienzo | Sprite | Almacén | Lectura visual |
|---|---|---|---|
| 24×32 | [PNG](../../../../assets/art_char_01/p1/a_24x32.png) | [Godot](almacen_24x32.png) | Altura próxima al respaldo de 33 px. El medidor se distingue por su pantalla, pero el rostro dispone de poco espacio. |
| 24×40 | [PNG](../../../../assets/art_char_01/p1/a_24x40.png) | [Godot](almacen_24x40.png) | El antebrazo y el tramo entre cinturón y bota ganan longitud manteniendo el ancho de paso. Es la opción que propongo para el almacén. |
| 32×48 | [PNG](../../../../assets/art_char_01/p1/a_32x48.png) | [Godot](almacen_32x48.png) | Las gafas y los guantes destacan mejor. Tiene mayor presencia junto al terminal y ocupa más suelo en pantalla. |

La revisión del reposo frontal en la hoja local de Lucca muestra cómo el brillo de las gafas, el quiebre bajo el casco y la separación de las botas organizan una figura pequeña. En A, el visor queda por encima de los ojos y la antena desplaza el peso visual hacia un lado. El medidor claro ayuda a encontrar la mano contraria sobre el suelo oscuro.

Capturas de Godot 4.7.2, OpenGL Compatibility, 1280×720. Se sustituyó la figura en memoria en la escena de calibración ART-COR-03, a escala 4×, con igual punto de apoyo en las tres tomas. La segunda prueba privada se ejecutó en la escena de integración de Chanty, con el mismo punto de apoyo central. El exterior usa un viewport de 640 × 360 presentado a 2×, cámara a 0,5 y el sprite a 2 unidades de mundo por píxel. En la captura de 1280 × 720 se leen el visor y el medidor en 24 × 40. La variante de 32 × 48 también los separa, pero ocupa 96 px de alto en pantalla frente a 80 px de la intermedia. La de 24 × 32 reserva menos píxeles a la cara y los antebrazos.

Para animación, 24 × 40 conserva la anchura de paso de 24 × 32 y aporta ocho filas para separar hombros, giro del torso y flexión de rodillas. Es una estimación a partir de las poses estáticas. La decisión de producir fotogramas corresponde a Mateo. El [comparador local](../comparacion.html) permite inspeccionar el frente de Lucca y las tres pruebas a la misma ampliación. Las capturas del exterior se conservan en la copia local de revisión.

Procedencia de los sprites: interpretación en píxeles de la propuesta A de ImageGen para MATNICHAN. Las imágenes públicas del entorno proceden del almacén ART-COR-03. La hoja local de Lucca se usó para observación.

Mateo aprobó la versión de 24×40. [Animaciones de producción y prueba en Godot](../animaciones/README.md).
