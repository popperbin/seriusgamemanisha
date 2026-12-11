# ART-REV-01 · Rectificación de dirección

**Revisión actual.** Abrir **Muestras de Contención** desde el menú. [Tres poses a escala real, Cartógrafo A y equipo de campo](muestras/README.md).

## Archivo de la revisión 69fb30c

Dirección descartó la propuesta de mayor densidad. Las capturas, dimensiones y pruebas siguientes documentan esa entrega histórica.


Abrir el proyecto con Godot 4.7.2 Compatibility y pulsar F5. La partida usa el Cartógrafo revisado en el exterior, en Sintonía y frente al nuevo Confinado. El inventario recoge los seis suministros de Almacén. Para probar un gesto por separado, ejecutar con F6 el [reproductor de los 14 clips](../../escaparate/art_rev_01/cartografo.tscn).

| Para revisar | Evidencia |
|---|---|
| Escala del nuevo Cartógrafo en los cuadrantes de Chanty | [Exterior antes y después, ambas vistas a 1280×720](comparativa-exterior.png) |
| Lectura de los dos actores y de los dados | [Contención antes y después](comparativa-contencion.png) |
| Seis suministros y radio | [Mochila antes y después](comparativa-mochila.png) y [catálogo para Nicolain](equipo.md) |
| Poses y temporización | [Previsualización animada](cartografo.gif), [62 fotogramas individuales](fotogramas/cartografo), [pivotes y tiempos](cartografo.csv) |
| Producción | [Maestro editable OpenRaster de 62 capas](maestros/cartografo.ora), [hoja transparente y SpriteFrames](../../assets/art_rev_01/cartografo), [planchas originales y prompts](maestros) |
| Auditoría de la base | [Inventario por archivo](auditoria.csv) y [propuesta DIR-01 v1.1](../matnichan/04-arte-v1.1-propuesta.md) |

**Autoría.** Astra utilizó ImageGen integrado y la hoja publicada del Cartógrafo A como referencia. Las planchas de marcha y gestos aportan los dibujos de las poses a la rejilla de 48×80. El exportador recorta las poses, las alinea al suelo y conserva los tiempos del SpriteFrames anterior. La lámina de equipo se generó tomando como referencia el mismo personaje. La validación de semejanza y acabado corresponde a Mateo.

**Alcance de la auditoría.** Se registraron 147 archivos gráficos, fuentes y shaders de `99e52de`, con dimensiones para los mapas de bits y consumidores identificados en la escena principal, sus scripts y recursos. Las 41 imágenes de documentación se conservan como evidencia o referencia. De los 36 recursos con uso identificado, se propone regenerar nueve y reutilizar 27. Los 70 restantes quedan en reserva. La búsqueda sigue las rutas de recursos y contempla las cargas de fondos por nombre. Los cuatro cuadrantes de Chanty conservan los mismos objetos Git de INT-02.

## El Confinado · revisión integral

[Comparativa del sprite anterior, el modelo obligatorio y el nuevo reposo](comparativa-confinado.png) · [Vídeo del encuentro real con audio, 1280×720 a 60 fps](contencion-integral.mp4) · [Nueve movimientos en bucle](confinado.gif)

La [lámina de dirección](maestros/confinado-referencia.png) procede del commit `0d93324`. El [recorte ampliado](maestros/confinado-modelo.png) es la figura grande situada entre el sprite de exploración y el estudio de expresiones. Astra usó ambas imágenes en ImageGen para dibujar tres planchas. La exportación selecciona 31 poses, limpia el alfa y dibuja la aguja de cobre sobre la esfera de cada cuadro. El dibujo conserva el peso del antebrazo sostenido por la lona, la mano libre más larga, el ojo bajo la tela y los pliegues sobre las rodillas. El vídeo permite revisar de perfil la mandíbula abierta en ataque y la lectura del aro al tocar el suelo.

**Resolución elegida.** El reposo ocupa 103×115 píxeles opacos y el contacto 150×113. Una rejilla de 112×132 conserva el detalle en reposo, pero recorta la extensión del brazo en el ataque. La hoja reserva celdas de **192×132**, con 40 píxeles más a cada lado de la rejilla propuesta. El centro del suelo pasa de (56,132) a (96,132) dentro de la celda. En la escena conserva la coordenada (218,128), la línea de apoyo y el mismo factor de dibujo ×2 que el Cartógrafo. No hay ajuste de escala por pose.

[Maestro OpenRaster](maestros/confinado.ora) · [Planchas originales y prompts](maestros) · [PNG individuales](fotogramas/confinado) · [SpriteFrames y hoja](../../assets/art_rev_01/confinado) · [Pivotes, tiempos y marcas](confinado.csv) · [Encuentro reproducible con F6](../../scenes/arte/contencion/encuentro.tscn)

La demostración usa el flujo de partida y AUD-02. La prueba fija las caras de los dados para reproducir empate, impulso, ataque, daño, victoria, derrota y retirada. Nicolain resuelve cada resultado y el audio recibe contacto en el cuadro 1 del ataque y aro_suelo en el cuadro 3 de la caída. Se registraron los nueve movimientos y ambas marcas con el recurso cargado por el encuentro. [Registro de la revisión integral](pruebas-confinado.txt)

## Validación de la revisión

Godot 4.7.2 importó los recursos y ejecutó el reproductor. P0 comprobó la mochila, la tarjeta, el gasto de energía, los tres resultados reales de los dados y el reinicio. El recorrido atravesó las tres puertas y terminó el capítulo con 158 apoyos y las marcas de contacto y caída. Se repitió con el motor de escritorio leyendo el ejecutable Windows y el PCK Web. [Registro](pruebas.txt)

El ejecutable Windows y Chrome WebGL2 dibujaron el menú de la revisión. La prueba Web compara el framebuffer del juego con el menú de escritorio a 1280×720. El ensayo completo con los datos Web se ejecutó en Godot de escritorio. [Windows](capturas/menu-windows.png) · [Chrome](capturas/menu-web.png)

```text
godot --headless --import
godot --fixed-fps 60 res://tests/p0_integracion.tscn
godot --fixed-fps 60 --write-movie <carpeta>/contencion.avi --script res://tests/revision_confinado.gd
godot --headless --fixed-fps 60 --script res://tests/int02_recorrido.gd
godot --headless --export-release Windows <carpeta>/MATNICHAN.exe
godot --headless --export-release Web <carpeta>/index.html
python tools/art_rev_01/prueba_web.py <carpeta-Web> <ejecutable-Chrome>
```

La revisión artística y la respuesta de Nicolain sobre los estados del inventario quedan abiertas en el [PR #37](https://github.com/popperbin/seriusgamemanisha/pull/37).
