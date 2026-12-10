# Manual artístico · Anexo: pixel art JRPG 3/4 (ART-COR-03)

Este anexo sustituye, para escenarios y personajes, la sección de isometría prerenderizada del manual (PR #3), según la decisión de Mateo (vista 3/4 con mosaicos). Aprobado: escala 24×32 y paleta. Pendiente: diseños definitivos de personajes, maquinaria e identidad SIA.

**Jerarquía de referencias:** 1) Akira Toriyama (personajes, criaturas, tecnología), 2) Chrono Trigger (escenarios, pixel art, animación), 3) Metal Gear (tono militar, señalización, interfaz). Detalle en la [biblioteca](referencias-visuales/REFERENCIAS_ART_COR_02.md). Muestra vigente: [ART-COR-03](referencias-visuales/art-cor-03/README.md).

**Construcción (referencia: Chrono Trigger)**
- Mosaicos de 16 px. Base de 320×180 ampliada ×4 a 1280×720 con filtro *nearest*.
- Muros de 3 mosaicos de cara más 1 de techo. Las esquinas se resuelven en diagonal, con la cara desplazada 1 px por cada px.
- Hay desniveles visibles: cara de caída de 1 mosaico, canto iluminado y sombra en el nivel inferior.
- Cada sala se cierra con una cornisa cálida segmentada, con esquinas a 45° y vacío fuera.
- Muro siempre más claro que el suelo. Suelo oscuro y plano, sin grano aleatorio.
- La planta es asimétrica, con zonas por función: acceso, almacenaje, maquinaria y paso.

**Color y sombreado**
- Rampas de 6 tonos por material, del contorno al brillo, con base en el color del manual. Las sombras derivan hacia el azul violáceo y las luces hacia la arena.
- Tramado solo en las transiciones. No se usa negro puro. El contorno es selectivo: tono oscuro del propio material y un tono más claro en el borde superior.
- Los colores emisivos (pantallas, ojos, lámparas) son fijos y saturados; el resto se mantiene apagado (regla 60/30/10 del manual).

**Personajes**
- 24×32 (aprobado), unas 2,5 cabezas, con un accesorio que defina la silueta (antena, casco). Comparten rampas y contorno con el escenario.
- Diseño según los principios de Toriyama: silueta primero, una idea de forma dominante y maquinaria que se entienda.
- Las criaturas son asimétricas y anatómicas: volúmenes con pliegues y detalle brillante en puntos focales.

**Iluminación (referencia: Octopath Traveler, en Godot, nunca horneada)**
- `CanvasModulate` para la penumbra fría y `PointLight2D` con degradado radial que termina en negro.
- Un color dominante por zona. La luz guía al jugador hacia el acceso, el objetivo y la salida.
- Una luz de lectura suave sobre el personaje.
- Haces aditivos, `CPUParticles2D` (polvo, vapor, goteo) y viñeta. Todo funciona en el renderer Compatibility.
- La escena debe leerse también sin efectos (tecla E en la escena de calibración).

**Producción:** primero el mosaico, luego el objeto, la escena de calibración y la aprobación de Mateo; después, el resto de salas. Fuente reproducible: `tools/arte/cor03.py` y `assets/cor03/almacen.json`.
