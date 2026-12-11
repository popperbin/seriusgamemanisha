# INT-05 · Ajustes tras la partida de prueba de Mateo (11-dic-2026)

Sobre la candidata publicada `acf81f0`. Solicitudes de Mateo y Chanty.

## 1. Fondo del menú de Chanty

Chanty pidió que el menú muestre el fondo que él hizo. Vuelven el vídeo `assets/menu/post-apocalyptic-town-moewalls-com_1.ogv` y la imagen `assets/menu/fondo_menu.jpg` tal como estaban en `037e0f1` (la imagen se ve mientras el vídeo arranca), y se incluyen de nuevo en las exportaciones. Procedencia registrada por Mateo: generados por Chanty con IA; queda pendiente que Chanty indique la herramienta.

## 2. Escala del personaje y cámara en el exterior

| | Antes | Ahora |
|---|---|---|
| Cartógrafo en el mundo | ×2 (≈ 48×80 px, más alto que las puertas del Almacén) | ×4/3 (≈ 32×53 px, en proporción con puertas, vallas y vehículos) |
| Zoom de la cámara | 1 (se veían 1280×720 px de mapa) | 1,5 (se ven 853×480 px: un 44 % del área anterior) |
| Escala en pantalla del sprite | 2× | 2× exacto: pixel art nítido, sin píxeles desiguales |

Se descartó zoom 2 con el sprite a ×1: proporción algo más estricta, pero el mapa (ilustración ampliada 1,6×) se veía borroso. Si se prefiere, es un cambio de dos valores en `scenes/core/mapa_completo.tscn`.

La velocidad sigue en 180 px de mundo por segundo: cruzar el mapa tarda lo mismo. La regla de escala entera de las pruebas ahora comprueba la escala en pantalla (sprite × zoom).

## 3. Colisiones

Nueva prueba `tests/colisiones_exterior.gd` (`COLISIONES OK`, también en CI y en Vercel): recorre el mapa en una rejilla de 8 px con la forma real del jugador e inunda desde el punto de salida. Comprueba que las cuatro entradas son alcanzables y guarda el mapa de alcance (`capturas/alcance-exterior.png`: verde alcanzable, rojo bloqueado, amarillo libre pero encerrado).

| Hallazgo | Corrección |
|---|---|
| La caja de colisión del jugador era de 20×20 centrada en los pies, más ancha que el personaje | 14×8 apoyada en los pies; deja de engancharse en esquinas |
| Se podía atravesar el tren de carga | Polígono `TrenDeCarga` |
| Se podían atravesar los silos y la chimenea junto a la fábrica | `SilosDeLaFabrica`, `ChimeneaDeLaFabrica` |
| Se podía atravesar la base de vehículos y la excavadora del noroeste | `VehiculosNoroeste` |
| Se podía atravesar el búnker pequeño y el cráter al este de la carretera | `BunquerPequenoEste`, `CraterEste` |
| Bolsa de arena encerrada al suroeste (1006 celdas) | Se abre con la nueva caja del jugador (quedan 108 celdas sueltas, sin contenido) |

Los 43 polígonos de Nicolain no se modificaron; los nuevos están agrupados en `AjustesINT05` dentro de `scenes/core/colisiones_entorno.tscn`.

## 4. Pendiente

Nuevo commit de Nicolain con el sistema de radio tipo códec y otros cambios: se integrará sobre esta rama cuando llegue.
