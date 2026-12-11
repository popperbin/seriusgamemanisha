# INT-02 · Entrega de Chanty

Fuente: PRINCIPAL, 87b99af3cb7588c07e9cc9765794f8c2be1f606e. Base: PR #39, a8501014d39282f24ac5d4b133818c72a2a3d15a. Comparación de árboles y recursos por ruta y contenido.

| Elemento | Comparación y decisión |
|---|---|
| Terreno | Los cuatro PNG tienen los mismos objetos Git en imagenes/ y assets/mapa_exterior/. Coinciden las posiciones de las piezas y la escala 1,5. |
| Movimiento | Ambas versiones aplican el factor vertical 0,75 al desplazamiento. Se recupera el criterio de Chanty para elegir el rumbo a partir de la entrada original y priorizar el eje vertical en empate. Se conserva la velocidad de la candidata, el reposo al detenerse y las cuatro orientaciones del Cartógrafo. |
| Cámara y colisiones | Coinciden los límites −2005, −1126, 2015, 1133 y las geometrías de los tres edificios. La candidata añade perímetro físico y renderiza al Cartógrafo en su propio viewport. |
| Minimapa | Chanty comparte el mundo con otra cámara y proyecta el jugador sobre 4043 × 2300. La candidata dibuja las mismas cuatro piezas y proyecta jugador y puertas en una única escala sobre 4032 × 2268. |
| Puertas | Se conservan posiciones, giros y formas. Las tres zonas de Chanty anuncian proximidad en consola y carecen de escenas de destino asignadas. La candidata conecta las tres al flujo jugable. El seguidor alternativo por paradas referencia tres escenas ausentes. |
| Menú | Chanty presenta «Manishan», vídeo OGV, Bitcount, Jugar y Salir, bloqueo de doble pulsación, fundido de 1,2 s y espera de 0,6 s antes del mapa. El menú oficial MATNICHAN abre la transmisión inicial y ofrece ayuda, personajes, sonido y créditos. Se conserva el menú oficial y su navegación. |
| Derechos y distribución | Bitcount incluye OFL.txt. El vídeo identificado como MoeWalls y los gráficos en Sprites, incluida la hoja Pokémon, carecen de autorización acreditada para esta entrega. Se excluyen esos recursos, las imágenes adicionales, el archivo comprimido, el enlace Git interno y la compilación WEB de la fuente. Los paquetes se generan desde la candidata. |

La prueba de recorrido comprueba marcha diagonal hacia el norte, reposo con ese rumbo y desplazamiento del marcador al cuadrante correspondiente antes de recorrer los tres accesos. Se conserva la atribución de Chanty por el mapa y el criterio direccional.
