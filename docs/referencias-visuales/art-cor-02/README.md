# ART-COR-02: elevación del estándar artístico (pendiente de aprobación de Mateo)

![Comparación](comparacion.png)

1. Muestra anterior del PR #8.
2. Nueva propuesta sin iluminación, compuesta en Python.
3. Nueva propuesta en Godot, sin efectos.
4. Nueva propuesta en Godot, con penumbra, luces, haz, partículas y viñeta.

Las capturas de Chrono Trigger no se incluyen porque es material protegido. Se estudiaron directamente en el navegador; los enlaces están abajo.

## 1. Estudio visual de referencias

Hojas inspeccionadas ampliando cada píxel en el navegador (Spriters Resource bloquea la descarga automática):
[Factories & Ruins](https://www.spriters-resource.com/snes/chronotrigger/asset/58028/) ·
[Arris Dome](https://www.spriters-resource.com/snes/chronotrigger/asset/3105/) ·
[Lucca](https://www.spriters-resource.com/snes/chronotrigger/asset/3614/).
Por tiempo, no se revisaron Factory, Geno Dome, Future Map, Sealed Door ni las hojas de montañas, enemigos, efectos e interfaz:
[Factory](https://www.spriters-resource.com/snes/chronotrigger/asset/54232/) ·
[Geno Dome](https://www.spriters-resource.com/snes/chronotrigger/asset/57085/) ·
[Future Map](https://www.spriters-resource.com/snes/chronotrigger/asset/57036/) ·
[Sealed Door](https://www.spriters-resource.com/snes/chronotrigger/asset/87298/).

| Qué se observó en Chrono Trigger | Principio que se aplica a MATNICHAN |
|---|---|
| Los muros miden 3 mosaicos de alto, con una franja oscura de techo y un canto iluminado; la cara se oscurece hacia el suelo. | Muro de fondo de 3 + 1 mosaicos con degradado vertical tramado y sombra bajo el dintel. |
| Las esquinas de las salas son muros en diagonal: la cara baja 1 px por cada px y se ve de frente. | El muro izquierdo es diagonal y se genera cizallando la misma textura, de modo que el encofrado, la tubería y el zócalo continúan sin cortes. |
| Las salas (Arris Dome) son plataformas a distintas alturas sobre un foso con tuberías, con contornos irregulares y asimétricos. | Foso a la derecha, con su cara de caída, una pasarela de rejilla, bajantes de cobre y un canal de agua. La planta no es rectangular. |
| Los suelos son moteados de baja frecuencia que ocultan la cuadrícula; las juntas se marcan con 1 px oscuro y 1 px claro. | El suelo es una losa de 32 px con moteado aleatorio periódico (sin damero) y juntas biseladas. |
| Rampas de 4 o 5 tonos con desplazamiento de tono: sombras frías y violáceas, luces cálidas; contorno casi negro, nunca negro puro. | 20 rampas de 6 tonos que parten de la paleta del manual, con contorno selectivo: oscuro del propio material y un tono más claro en el borde superior. |
| La densidad viene de muchas piezas pequeñas superpuestas: luces de 2 px, remaches, rótulos y cables. | Remaches, manómetro, placas SIA, chorreones, pasantes del encofrado y mercancía variada en cada balda. |
| Lucca mide unos 16×32 y 2,5 cabezas; un accesorio (antena, casco) define su silueta y cada material tiene 3 o 4 tonos con contorno cálido. | El ingeniero mide 24×32, con casco con linterna, gafas, pañuelo rojo, mochila y antena de radio que sobresale. |
| Los enemigos tienen volúmenes claros, contraste fuerte y detalles brillantes (ojos, órganos). | El mutante combina volúmenes anatómicos con pliegues, placas de hueso, ojos en racimo y pústulas bioluminiscentes. |

**Iluminación (referencia de Octopath Traveler):** el pixel art es nítido y la luz es suave y continua por encima, con penumbra ambiental fría, focos cálidos, haces volumétricos, motas en suspensión y viñeta. En Godot se hace con `CanvasModulate`, `PointLight2D`, un `Polygon2D` aditivo y `CPUParticles2D`, todo en el renderer Compatibility.

## 2. Reutilización y licencias

- **Chrono Trigger:** solo como referencia visual. No se copió ningún píxel ni hay material de Square Enix en el repositorio, Vercel o el APK.
- **OpenGameArt:** la búsqueda «industrial tileset» devuelve sobre todo plataformas en vista lateral, que no sirven para 3/4. Se evaluó [Futuristic Industrial Technical Tileset](https://opengameart.org/content/futuristic-industrial-technical-tileset) (bitbotzgames, CC0, 16 px, vista cenital). Es ciencia ficción limpia y clara, así que chocaría con el hormigón húmedo y el óxido; se descartó. LPC usa 32 px y un estilo más blando, por lo que mezclarlo rompería la coherencia.
- **Resultado:** todos los mosaicos, objetos y personajes de `assets/cor02/` son originales, generados por `tools/arte/cor02.py`. Ver [CREDITOS](../../../assets/CREDITOS.md).

## 3. Qué hay y cómo se reutiliza

- `assets/cor02/tiles_almacen.png`: 167 mosaicos únicos de 16 px, de un total de 240 celdas, ordenados por etiqueta (suelo, muro, muro_diagonal, techo, foso, pasarela, borde_foso). Ver [atlas](atlas.png).
- `assets/cor02/tileset_almacen.tres`: el TileSet guardado por Godot, listo para pintar otras salas.
- 21 sprites con transparencia: compuerta, depósito, terminal, cartel SIA, estanterías (3), palé, bidones, carretilla, ventilador, lámpara, baranda, escombros (2), helecho, enredadera, matorral, ingeniero (16×24 y 24×32) y mutante.
- `assets/cor02/almacen.json`: celdas, objetos con su punto de apoyo, luces, partículas y haz. Python y Godot leen la misma fuente.
- Escena: `escaparate/calibracion_cor02.tscn`. La tecla **E** alterna los efectos.

Reproducir:

```
python tools/arte/cor02.py
Godot --path . res://escaparate/calibracion_cor02.tscn -- --capturas=<carpeta>
python tools/arte/cor02.py --comparar
```

## 4. Personaje y criatura

![Escala](personajes_escala.png)

Se compararon el ingeniero de 16×24 y el de 24×32 junto al mutante. **Recomiendo 24×32:** a 16×24 se pierden el pañuelo, las gafas y la herramienta, la silueta se vuelve genérica y el mutante lo dobla en tamaño. 24×32 equivale a la escala de Chrono Trigger con cabeza grande. El mutante (52×48) es asimétrico: brazo izquierdo hipertrofiado y calcificado, brazo derecho atrofiado con grillete SIA, tumor dorsal con púas y una sonda clavada.

## 5. Autoevaluación (1 a 5)

| Criterio | PR #8 | ART-COR-02 sin luz | ART-COR-02 en Godot con luz |
|---|---|---|---|
| Calidad de pixel art | 2 | 3,5 | 3,5 |
| Profundidad | 2 | 4 | 4,5 |
| Variedad de materiales | 2 | 4 | 4 |
| Composición | 2 | 4 | 4 |
| Legibilidad | 3 | 4 | 3,5 |
| Personalidad | 1,5 | 3,5 | 4 |
| Coherencia personajes/escenario | 2 | 4 | 4 |
| Identidad SIA | 2,5 | 4 | 4 |
| Reutilización | 3 | 4 | 4 |

La versión sin efectos ya se sostiene sola: la mejora no depende de la luz. En la versión con luz, la penumbra resta algo de legibilidad a las estanterías del fondo; el personaje la conserva gracias a su luz de lectura.

**Lo que todavía no alcanza el nivel de Chrono Trigger (siguiente iteración si lo apruebas):**

- El moteado del suelo sigue algo ruidoso.
- Las estanterías repiten un patrón procedimental.
- El emblema SIA es demasiado pequeño para leerse como tres nodos.
- Solo hay pose frontal: faltan las direcciones y la animación de caminar.
- El borde inferior del muro diagonal es una recta perfecta.

**Pendiente de tu decisión:** dirección general, 24×32 frente a 16×24, cantidad de verde SIA e intensidad de la penumbra. No he producido otras salas. Los recursos del PR #7 y del PR #8 siguen intactos como respaldo.
