# ART-COR-01 · Fase 1: muestra de calibración del almacén (pendiente de aprobación de Mateo)

![Muestra](muestra_almacen_3_4.png)

Comparación: a la izquierda el PR #7 (render isométrico pixelado), a la derecha esta muestra.

![Comparación](comparacion_pr7_vs_cor01.png)

**Qué cambia respecto al PR #7**
- **Construcción:** vista JRPG 3/4 con mosaicos de 16×16, sin filtro sobre renders. Base de 320×180 ampliada ×4 a 1280×720 (pantalla de Nicolain).
- **Origen:** pixel art original, dibujado por código con la paleta del manual (§3). No hay material de terceros.
- **Paleta:** colores del manual, con tonos intermedios para el sombreado.
- **Luz:** penumbra fría, luces ámbar localizadas, la luz verde de la terminal SIA y la del pasillo tras la compuerta, más viñeta y polvo. Es una aproximación 2D de la atmósfera de Octopath, sin 3D.
- **Mosaicos reutilizables** (`assets/muestra_3_4/tiles_almacen.png`, 8×3): suelos (limpio, grieta, humedad, charco, musgo, franja de peligro, rejilla, línea SIA) y muro brutalista (cornisa, tres alturas de cara con zócalo SIA, chorreón de óxido, musgo, laterales).
- **Objetos sueltos** (PNG con transparencia): compuerta blindada, pilastra, estanterías, cajas, terminal SIA, válvula y manómetro, depósito de presión, lámpara, cartel P08, rótulo, enredaderas, helecho y escombros.
- **Escala de personaje y criatura:** el protagonista mide 16×24 y el mutante 32×32. Ambos usan la misma paleta y el mismo contorno que los escenarios, en lugar del mutante CC0 del PR #7.

**Reproducir:** `python tools/arte/pixel_almacen.py && python tools/arte/componer_almacen.py`

**Pendiente de tu decisión (no he producido nada más):**
1. ¿Apruebas esta dirección, o qué cambias (contraste, tamaño del personaje, cantidad de verde SIA, densidad de objetos)?
2. Si la apruebas, la fase 2 reutiliza estos mosaicos con objetos y distribución propios para laboratorio, contención y exterior montañoso.
3. La interfaz de los minijuegos sigue el lenguaje de Nicolain y no se toca.

Los recursos del PR #7 se conservan como respaldo provisional.
