# Evidencias de pruebas · v0.2 (`99e52de`)

Ejecutadas el 10 de diciembre de 2026 en Windows 11, Godot 4.7.2, sobre una copia limpia del commit.

## Pruebas automatizadas

| Prueba | Qué comprueba | Resultado | Registro |
|---|---|---|---|
| Importación sin caché | El proyecto abre desde cero | ✅ salida 0 | — |
| `tests/p0_integracion.tscn` | Mochila, tarjeta, energía, radio, tres resultados del combate, reinicio | ✅ `P0 OK` | [p0.txt](evidencias/p0.txt) |
| `tests/int02_recorrido.gd` | Camina a las tres puertas, completa los desafíos, colisión, epílogo, reinicio | ✅ `INT-02 OK` | [recorrido.txt](evidencias/recorrido.txt) |
| `tests/arte_confinado.gd` | Animaciones del combate | ✅ `ART-ENM-02 OK` | [arte_confinado.txt](evidencias/arte_confinado.txt) |
| `tests/art_ui_revision.gd` | Interfaz | ✅ `ART-UI-01 OK` | [art_ui_revision.txt](evidencias/art_ui_revision.txt) |
| Recorrido sobre el paquete Web (`index.pck`) | Lo exportado llega al final | ✅ | [paquete-web.txt](evidencias/paquete-web.txt) |
| Recorrido sobre el ejecutable de Windows | Lo exportado llega al final | ✅ | [paquete-windows.txt](evidencias/paquete-windows.txt) |

Los recorridos sobre paquetes usan el motor de escritorio leyendo los datos exportados. Al cerrar, Godot avisa de recursos sin liberar; no afecta la partida.

## Recorrido visual con ventana real

Un guion recorre la partida y guarda cada pantalla (`tools/entrega/capturar.gd`). Los desafíos se resuelven por programa. [Registro de recursos en cada paso](evidencias/recorrido-capturas.txt).

| Pantalla | Captura | Pantalla | Captura |
|---|---|---|---|
| Menú | [ver](evidencias/01-menu.png) | Mochila | [ver](evidencias/08-mochila.png) |
| Cómo jugar | [ver](evidencias/02-como-jugar.png) | Radio | [ver](evidencias/11-transmision.png) |
| Introducción | [ver](evidencias/04-intro.png) | Laboratorio | [ver](evidencias/12-laboratorio.png) |
| Exterior | [ver](evidencias/05-exterior.png) | Contención | [ver](evidencias/14-contencion.png) |
| Almacén | [ver](evidencias/06-almacen.png) | Refugio 07 | [ver](evidencias/18-refugio-07.png) |
| Victoria | [ver](evidencias/19-victoria.png) | Derrota | [ver](evidencias/20-derrota.png) |

Comprobado en ese recorrido: la victoria termina con agua 55, comida 56, salud 85 y energía 50; cuatro derrotas seguidas agotan la salud; reiniciar vuelve a 60 en todo.

## Navegador

Paquete Web servido en `127.0.0.1`: menú → introducción → exterior, sin errores en consola. Repetido en Chrome sobre <https://matnichan.vercel.app> con el mismo resultado; los archivos servidos son idénticos a los del ZIP. No se jugó hasta el final dentro del navegador.

## Defectos encontrados

| # | Defecto | Dónde | Gravedad | Estado |
|---|---|---|---|---|
| D1 | Se muestra `<null>` como frecuencia del Ingeniero en el [epílogo](evidencias/17-epilogo-grabacion.png) | `scripts/flujo.gd`, `escuchar()` | Visible, no bloquea | Reportado a Astra |
| D2 | Agua, comida y energía en 0 no tienen consecuencia | `scripts/estado.gd` | Diseño | Conocido |

## Prueba humana

**Pendiente.** Quien juegue debe anotar:

| Persona | Plataforma | Minutos totales | Resultado | Dónde se atascó |
|---|---|---|---|---|
| | | | | |
