# ART-COR-03 · Almacén sobre el patrón de Chrono Trigger (pendiente de aprobación de Mateo)

![Antes y después](antes_despues.png)

## Entrega

| Pedido | Dónde |
|---|---|
| Calibración refinada del almacén | ![Almacén](godot_con_efectos.png) |
| Protagonista rediseñado | ![Protagonista](protagonista.png) |
| Mutante rediseñado | ![Mutante](mutante.png) |
| Terminal SIA y maquinaria SIA (recicladora de agua M-3), más la compuerta 03 | ![Tecnología](tecnologia.png) |

Animación en ejecución: [recorrido.gif](recorrido.gif).

**Capturas originales:** [Godot con efectos](godot_con_efectos.png) · [sin efectos](godot_sin_efectos.png) · [composición sin luz](almacen_sin_luz.png) · [solo mosaicos](solo_mosaicos.png)  
**Recursos:** [atlas](atlas.png) · [objetos](objetos.png) · [animaciones](animaciones.gif) · cuadros sueltos en [`assets/cor03/`](../../../assets/cor03)  
**Ejecución:** [registro de Godot](godot_ejecucion.txt) · [propuesta de integración](../../propuesta-integracion.md)

## Qué se tomó de cada referencia

**Chrono Trigger** (hojas estudiadas localmente: Factory, Factories & Ruins, Geno Dome, Sealed Door, enemigos y menú; no están en el repositorio)

| Observado | Aplicado |
|---|---|
| Salas de contorno irregular cerradas por una cornisa cálida segmentada, esquinas a 45° y vacío negro fuera | Cornisa en todo el perímetro, chaflanes, saliente inferior y vacío |
| Muro con unas 10 tintas, de casi negro a brillo, con tramado solo en degradados | Sombra bajo la cornisa, pilastras, riel de tubería con brillo de 1 px y zócalo |
| Suelo muy oscuro de losas «acolchadas», por debajo del muro en valor | Mismo patrón en gris oliva |
| El suelo cambia según su función | Rejillas en la plataforma y el paso, franjas en el umbral y el foso |
| Sprites con contorno oscuro, planos de sombra duros y brillo especular | En personajes y objetos |
| Ciclos de caminar cortos y poses por dirección | Cuatro cuadros por dirección: frente, espalda y perfil (el otro perfil es espejo) |

**Akira Toriyama** (principios, de conocimiento general de su obra; sin copiar diseños)

- Protagonista: cabeza y botas grandes, silueta que se lee por casco, gafas, pañuelo y antena.
- Mutante: una sola idea de forma, un bulto enorme con cara pequeña y un puño desproporcionado; ojos desiguales y sonrisa.
- Terminal y recicladora: cápsulas abombadas con patas, antenas, ojo de buey y volante. Se entiende qué hace cada pieza.

**Metal Gear** (tono, de conocimiento general; no había material local)

- Compuerta blindada numerada con cierre dentado, pistones y piloto de estado; lector de acceso y cámara.
- Señalización: número de sector pintado, franjas, flechas y cartel.
- Interfaz sobria en verde: sector y estado de la radio.

## Probar

```
python tools/arte/cor03.py
Godot --path . res://escaparate/calibracion_cor03.tscn
```

Flechas para caminar, **E** alterna los efectos. El mutante amenaza cuando te acercas. La escena no toca la lógica del juego ni tiene colisiones.

## Lo que falta

- Reposo animado y acción del protagonista; ataque completo y caída del mutante.
- La compuerta tiene dibujado el cuadro abierto, pero no la animación de apertura.
- El pelo visto de espaldas y los estantes son lo menos trabajado.

No se han producido laboratorio, contención ni exterior. ART-COR-02 y los PR #7 y #8 siguen intactos como respaldo.
