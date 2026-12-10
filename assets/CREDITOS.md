# Créditos y licencias de los recursos

Registro de todo recurso externo incluido en el repositorio: autor, origen exacto, licencia, cambios y ruta.
Revisado el 10 de diciembre de 2026. Las licencias se comprobaron en la página de cada recurso el mismo día.

- **CC0** (dominio público): permite copiar, modificar y redistribuir, incluso con fines comerciales, sin
  atribución obligatoria. Aun así acreditamos a cada autor.
- No se incluye nada con licencia recíproca (CC BY-SA, GPL) ni de procedencia dudosa.

## Sonido (`assets/audio/`)

Todos los archivos se convirtieron a OGG Vorbis a 44,1 kHz; los efectos cortos pasaron a mono.

| Archivo | Recurso original (archivo) | Autor | Licencia | Cambios |
|---|---|---|---|---|
| `interfaz/clic.ogg`, `interfaz/cambio.ogg`, `interfaz/pasar.ogg` | [51 UI sound effects (buttons, switches and clicks)](https://opengameart.org/content/51-ui-sound-effects-buttons-switches-and-clicks) (`click1`, `switch2`, `rollover2`) | Kenney (kenney.nl) | CC0 | Formato |
| `juego/carta_voltear.ogg`, `juego/cartas_barajar.ogg`, `juego/dado.ogg`, `juego/error.ogg` | [Card Game sounds](https://opengameart.org/content/card-game-sounds) (`draw`, `shuffle`, `rolldie`, `error`) | HaelDB | CC0 | Formato |
| `juego/acierto.ogg` | [16bit Success sound](https://opengameart.org/content/16bit-success-sound) | flush (Flushwhy) | CC0 | Mono |
| `juego/impacto_metal.ogg`, `juego/impacto_golpe.ogg` | [75 CC0 breaking / falling / hit sfx](https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx) (`bfh1_metal_hit_02`, `bfh1_hit_05`) | rubberduck | CC0 | Mono |
| `juego/derrota.ogg` | [Oldschool win and die jump and run sounds](https://opengameart.org/content/oldschool-win-and-die-jump-and-run-sounds) (`death`) | sauer2 | CC0 | Formato |
| `ambiente/estatica_radio.ogg` | [Frequency Static Sound Effects](https://opengameart.org/content/frequency-static-sound-effects) (`static1`) | bretbernhoft | CC0 | Recorte de 2,5 s (desde 10 s), −8 dB, fundidos, mono |
| `ambiente/fabrica_bucle.ogg` | [Factory ambiance](https://opengameart.org/content/factory-ambiance) | yd | CC0 | Recompresión |
| `ambiente/tension.ogg` | [Dark Ambiences](https://opengameart.org/content/dark-ambiences) (`ambience-1`) | Ogrebane | CC0 | Formato |
| `musica/victoria.ogg` | [Forgotten Victory](https://opengameart.org/content/forgotten-victory) | yd | CC0 | Recompresión |

## Gráficos (`assets/sprites/`)

| Archivo | Recurso original | Autor | Licencia | Cambios |
|---|---|---|---|---|
| `sprites/combate/mutante.png` | [Pixelated Malformed Zombie](https://opengameart.org/content/pixelated-malformed-zombie-0) (`1778119806015_0.png`) | arzaaa | CC0 (publicado como CC BY 3.0 o CC0; se usa CC0) | Recorte de la criatura grande, reducción a tamaño de píxel real (÷7,5), alfa binario, 24 colores |
| `sprites/combate/dado_tirada.png`, `sprites/combate/dado_caras.png` | [32x32 pixel d6 dice roll & results](https://opengameart.org/content/32x32-pixel-d6-dice-roll-results) (`diceroll.png`, `diceresult.png`) | adhochero | CC0 | Ninguno |

## Recursos de otras carpetas

- `assets/parejas/`: iconos de game-icons.net (CC BY 3.0) y tipografías Barlow Condensed e IBM Plex Mono (SIL OFL 1.1),
  añadidos por Nicolain. Ver [parejas/CREDITOS.md](parejas/CREDITOS.md).
- `vfx/`: adaptación de Sprite Fusion Pixel Art VFX (MIT, © 2026 Hugo Duprez).
  Ver [vfx/LICENCIA-spritefusion.txt](../vfx/LICENCIA-spritefusion.txt).

## Material original del equipo

- `assets/fondos/`:
  - Salas, mapa y pantallas renderizados con los scripts de Blender del proyecto (`tools/blender/`) y pixelados
    con `tools/arte/pixelar.py`.
  - Las pantallas se componen con `tools/arte/pantallas.py`; la de derrota incluye el mutante de arzaaa (CC0).
  - Las tipografías de los rótulos 3D son DejaVu Sans Mono e Inter, que vienen con Blender.
- `assets/ui/energia.png` y `assets/ui/tema_matnichan.tres`: hechos para este proyecto.
- `assets/rompecabezas/credencial.png`: credencial original de Nicolain.

## Referencias consultadas y no usadas

- [The Spriters Resource](https://www.spriters-resource.com/): son sprites extraídos de juegos comerciales sin
  permiso de redistribución, así que no se descargó ni incorporó nada.
- Pixel Art Wasteland (CodeManu), Sci-Fi Facility Asset Pack (HaywardMorihara), Bunker Office Tiles (FuzzyWuzzie),
  Sci-fi Interior tiles y Colony sim (Buch), Lab Decors (DustDFG), Industrial Mine (Spring), Tech Base Modules
  (Reactorcore), Animated Monsters (stealthix) y Boardgame Pack (Kenney):
  - Todos son CC0, pero no encajan en escala o estilo con el búnker brutalista: mosaicos de 8 a 16 px, ciencia
    ficción limpia, fantasía o vista lateral.
  - El Boardgame Pack de Kenney queda como alternativa si hacen falta más dados o fichas.

## ART-COR-02 (`assets/cor02/`)

Todo es original, generado por `tools/arte/cor02.py` con la paleta del manual. No incluye material de terceros.
Chrono Trigger (Square Enix) se usó solo como referencia visual para estudiar perspectiva, rampas y composición, sin copiar píxeles.
Se evaluó [Futuristic Industrial Technical Tileset](https://opengameart.org/content/futuristic-industrial-technical-tileset) (bitbotzgames, CC0) y se descartó por estilo; no está incluido.

## ART-COR-03 (`assets/cor03/`)

Todo es original, generado por `tools/arte/cor03.py`. No incluye ni deriva píxeles de material de terceros.
Chrono Trigger (Square Enix) se estudió en local como patrón de construcción; Akira Toriyama y Metal Gear, como referencia de diseño y tono. Ninguno de sus recursos está en el repositorio.

## ART-PROD-01 · Escenarios para el MVP

Las fuentes de trabajo proceden de la biblioteca local ART-RES-01 de Codex Sol. Los nombres de archivo de esta tabla se refieren a `assets/art_prod_01/`.

| Fuente | Autor y licencia | Uso y cambios |
| --- | --- | --- |
| [AB-01 · Tiny Factory 1.0](https://kenney.nl/assets/tiny-factory), `Tilemap/tilemap_packed.png` | Kenney, CC0 1.0 | Recorte y ajuste de paleta de rejillas y señalización de servicio en `modulos_industriales.png`, `laboratorio.png` y `contencion.png`. |
| [AB-02 · Tiny RPG Mountain Tileset](https://opengameart.org/content/tiny-rpg-mountain-tileset), `png/tileset.png` y `png/bridge.png` | Luis Zuno (@ansimuz), CC0 1.0 | Paleta MATNICHAN y transparencia de fondo en `atlas_montana.png`. Puente reducido a 78 × 39 con vecino más cercano. Roca y plantas recortadas para la composición de `exterior.png`. |
| [AB-04 · Light Masks 1.0](https://kenney.nl/assets/light-masks), `Default/circle_b.png` | Kenney, CC0 1.0 | `mascara_luz.png`, conservando su imagen. Los focos emplean tinte, tamaño e intensidad por escena. |
| [AB-05 · Animated steam](https://opengameart.org/content/animated-steam), `steam_wall_sheet.png` | hatmix, CC0 1.0 | `vapor.png`, 20 cuadros tomados de una tira de 50 y reducidos de 64 a 25 px. |
| [AB-06 · 16×16 Pipe Tileset](https://opengameart.org/content/16x16-pipe-tileset), `pipe_tileset_v3.png` | ARoachIFoundOnMyPillow, CC0 1.0 | Recorte del tramo horizontal y la unión en `modulos_industriales.png` y `laboratorio.png`, con una rampa de cobre. |
| ART-COR-03 | Arte del proyecto | Muros, recicladora, paneles y objetos de servicio en ambos interiores. `compuerta_03.png` reutiliza el dibujo original y añade tres estados. Las tres fachadas de `instalacion_*.png` son originales. |

Las licencias CC0 permiten reutilización y redistribución. Se conservan copias de los avisos de los paquetes de producción. [Licencias](art_prod_01/licencias/).

## ART-CHAR-01 · Conceptos del ingeniero

Las tres láminas de `docs/referencias-visuales/art-char-01/` se generaron para el proyecto con ImageGen integrado. Son material de preproducción. La hoja de Lucca se consultó localmente junto con ilustraciones acreditadas a Akira Toriyama y documentación de Konami. Los archivos fuente de estas referencias permanecen fuera del repositorio. [Estudio, conceptos y procedencia](../docs/referencias-visuales/art-char-01/README.md).

Los seis PNG fuente utilizados de AB-01, AB-02, AB-04, AB-05 y AB-06 se conservan con sus bytes originales en [fuentes](art_prod_01/fuentes/). La composición comparativa reúne las tres láminas de ImageGen con recortes de detalle.

Las [tres pruebas estáticas](../docs/referencias-visuales/art-char-01/p1/README.md) traducen la lámina original del Cartógrafo a grupos de píxeles. Las capturas públicas usan el almacén ART-COR-03.
