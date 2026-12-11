# Evidencias de pruebas

## INT-04 · integración definitiva (11-dic-2026)

Godot 4.7.2 en Linux (contenedor) y CLOUD-01 en GitHub Actions (Ubuntu 24.04, Windows 2022, Chromium). Detalle y SHA: [docs/int-04](../int-04/README.md#7-pruebas-godot-472).

| Prueba | Resultado |
|---|---|
| Importación limpia, 37 scripts con autoloads | ✅ `SCRIPTS OK 37` |
| `tests/p0_integracion.tscn` | ✅ `P0 OK` |
| `tests/art_ui_revision.gd` (15 iconos, maestros, UI-REV-02) | ✅ `ARTE-UI OK` |
| `tests/arte_confinado.gd` | ✅ `ART-ENM-02 OK` |
| `tests/int04_recorrido.tscn`: 67 comprobaciones, del menú al epílogo, derrota, botiquín, reinicio | ✅ `INT-04 OK` (nativo y en Chromium) |
| Web con versión visible, Windows `.exe`, SHA-256 | ✅ |

Capturas reales: [docs/int-04/capturas](../int-04/capturas).

# Evidencias de pruebas · v0.2 (`cf9ffb7`)

Ejecutadas el 10 de diciembre de 2026 en Windows 11, Godot 4.7.2, sobre una copia limpia de la candidata final. Astra las ejecutó por separado antes de entregarla ([PR #40](https://github.com/popperbin/seriusgamemanisha/pull/40)).

## Pruebas automatizadas

| Prueba | Qué comprueba | Resultado | Registro |
|---|---|---|---|
| Importación sin caché | El proyecto abre desde cero | ✅ salida 0 | — |
| `tests/p0_integracion.tscn` | Mochila, tarjeta, energía, radio, tres resultados del combate, reinicio | ✅ `P0 OK` | [p0.txt](evidencias/p0.txt) |
| `tests/int02_recorrido.gd` | Camina en diagonal y hasta las tres puertas, completa los desafíos, colisión, epílogo, reinicio | ✅ `INT-02 OK` | [recorrido.txt](evidencias/recorrido.txt) |
| `tests/arte_confinado.gd` | Animaciones del combate | ✅ `ART-ENM-02 OK` | [arte_confinado.txt](evidencias/arte_confinado.txt) |
| `tests/art_ui_revision.gd` | Interfaz | ✅ `ART-UI-01 OK` | [art_ui_revision.txt](evidencias/art_ui_revision.txt) |
| `tests/audio_partida.gd` | Hay señal de sonido en los cinco canales de mezcla | ✅ `Audio de partida OK` | [audio.txt](evidencias/audio.txt) |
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

Paquete Web final servido en `127.0.0.1`: menú → introducción → exterior, sin errores en consola. No se jugó hasta el final dentro del navegador. La [web pública](04-tecnica.md#publicar-en-vercel) todavía sirve la versión anterior.

## Evidencias entregadas por Astra

| Evidencia | Archivo |
|---|---|
| Epílogo antes y después de la corrección | [antes](evidencias/astra/epilogo-antes.png) · [después](evidencias/astra/epilogo-despues.png) |
| Recorrido sobre sus paquetes | [Web](evidencias/astra/recorrido-Web.txt) · [Windows](evidencias/astra/recorrido-Windows.txt) |
| Pruebas del proyecto | [P0](evidencias/astra/p0.txt) · [arte](evidencias/astra/arte.txt) · [interfaz](evidencias/astra/ui.txt) · [audio](evidencias/astra/audio.txt) |
| Web en Chrome | [captura del exterior](evidencias/astra/exterior-web.png) |
| Comparación con la entrega de Chanty | [chanty-final.md](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/docs/int-02/chanty-final.md) |

El aviso `Failed to read the root certificate store` de esos registros es del equipo donde se ejecutaron y no afecta la partida.

## Defectos encontrados

| # | Defecto | Dónde | Gravedad | Estado |
|---|---|---|---|---|
| D1 | Se mostraba `<null>` como frecuencia del Ingeniero en el [epílogo](evidencias/17-epilogo-grabacion.png) | `scripts/flujo.gd`, `escuchar()` | Visible, no bloqueaba | ✅ Corregido en `a850101`, incluido en `cf9ffb7` |
| D2 | Agua, comida y energía en 0 no tienen consecuencia | `scripts/estado.gd` | Diseño | Conocido |

## Prueba humana

**Pendiente.** Quien juegue debe anotar:

| Persona | Plataforma | Minutos totales | Resultado | Dónde se atascó |
|---|---|---|---|---|
| | | | | |
