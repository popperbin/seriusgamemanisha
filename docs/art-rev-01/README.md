# ART-REV-01 · Revisión jugable para Mateo

Abrir el proyecto con Godot 4.7.2 Compatibility y pulsar F5. La partida usa el Cartógrafo revisado en el exterior, en Sintonía y frente al jefe de INT-02. El inventario recoge los seis suministros de Almacén. Para probar un gesto por separado, ejecutar con F6 el [reproductor de los 14 clips](../../escaparate/art_rev_01/cartografo.tscn).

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

**Estado de El Confinado.** El jefe visible en las capturas usa la hoja de 56×66 de INT-02. Se propone probar 112×132 con pivote (56,132). Para dibujar y verificar las nueve animaciones se necesitan las dos imágenes concretas designadas por dirección. Los 31 cuadros del jefe nuevo y su comparativa de fidelidad siguen pendientes.

## Validación de la revisión

Godot 4.7.2 importó los recursos y ejecutó el reproductor. P0 comprobó la mochila, la tarjeta, el gasto de energía, los tres resultados reales de los dados y el reinicio. El recorrido atravesó las tres puertas y terminó el capítulo con 158 apoyos y las marcas de contacto y caída. Se repitió con el motor de escritorio leyendo el ejecutable Windows y el PCK Web. [Registro](pruebas.txt)

El ejecutable Windows y Chrome WebGL2 dibujaron el menú de la revisión. La prueba Web compara el framebuffer del juego con el menú de escritorio a 1280×720. El ensayo completo con los datos Web se ejecutó en Godot de escritorio. [Windows](capturas/menu-windows.png) · [Chrome](capturas/menu-web.png)

```text
godot --headless --import
godot --fixed-fps 60 res://tests/p0_integracion.tscn
godot --headless --fixed-fps 60 --script res://tests/int02_recorrido.gd
godot --headless --export-release Windows <carpeta>/MATNICHAN.exe
godot --headless --export-release Web <carpeta>/index.html
python tools/art_rev_01/prueba_web.py <carpeta-Web> <ejecutable-Chrome>
```

La revisión artística y la respuesta de Nicolain sobre los estados del inventario quedan abiertas en el [PR #37](https://github.com/popperbin/seriusgamemanisha/pull/37).
