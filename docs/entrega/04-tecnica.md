# Documentación técnica · INT-04 (integración definitiva)

Describe la rama de integración INT-04 (SHA en la PR consolidada). La descripción de v0.2 (`cf9ffb7`) se conserva más abajo como histórico. Informe completo: [docs/int-04](../int-04/README.md).

## Base

| | |
|---|---|
| Motor | Godot 4.7.2, renderizador GL Compatibility |
| Lenguaje | GDScript |
| Resolución | 1280×720, `canvas_items`/`expand`; NEAREST y escala entera en los actores |
| Escena inicial | `res://scenes/core/juego.tscn` (menú → `scenes/jugabilidad.tscn`) |
| Autoloads | `Expedicion` → `scripts/estado.gd` (progreso, transmisiones, reinicio) · `MusicaFondo` → `scripts/musica_fondo.gd` (orquestador AUD-02) |
| Audio | 5 buses: Master (limitador −0,5 dB), Música, Ambiente, Radio, Efectos |
| Exportaciones | `export_presets.cfg`: **Web** (sin hilos) y **Windows** x86_64 con datos incrustados. Excluye docs, pruebas, herramientas y el vídeo y la imagen del menú anterior, que ya no se usan |
| CI | `.github/workflows/cloud-ci.yml` → `tools/cloud/build.sh`, `browser.py`, arranque en Windows |
| Vercel | `vercel.json` → `bash tools/web/build.sh` (instala Godot con huellas, prueba y exporta a `build/web`) |

## Arquitectura

```mermaid
flowchart TD
    J[juego.tscn<br/>menú] --> P[jugabilidad.gd<br/>exterior, accesos, HUD]
    P --> X[(Expedicion<br/>progreso y transmisiones)]
    P --> S[supervivencia.gd<br/>salud, hambre, sed, infección]
    P --> K[mochila.gd + mochila_hud]
    P --> Mi[minimapa]
    P --> MJ[minijuegos.gd]
    MJ --> A[Almacén · parejas]
    MJ --> L[Laboratorio · rompecabezas]
    MJ --> C[Contención · capa_dados]
    P --> R[radio_hud.gd<br/>registro y Sintonía]
    R --> N[(mensajes.json<br/>catalogo.gd)]
    P --> F[final_partida]
    P -- pisadas, contexto --> M[MusicaFondo]
    C -- marcas de combate --> M
    R -- cama y aviso --> M
```

# Histórico · v0.2 (`cf9ffb7`)

# Documentación técnica · v0.2 (`cf9ffb7`)

Rutas relativas a la raíz del proyecto en ese commit.

## Base

| | |
|---|---|
| Motor | Godot 4.7.2, renderizador GL Compatibility |
| Lenguaje | GDScript |
| Resolución | 1280×720, escalado `viewport`, filtro Nearest |
| Escena inicial | `res://scenes/core/flujo.tscn` |
| Estado global (autoload) | `Estado` → `scripts/estado.gd` |
| Exportaciones | `export_presets.cfg`: **Web** (sin hilos) y **Windows** x86_64 con datos incrustados |

## Arquitectura

```mermaid
flowchart TD
    F[flujo.gd<br/>controlador de pantallas] --> E[(Estado<br/>recursos y progreso)]
    F --> M[mapa_completo.tscn<br/>exterior]
    F --> A[Almacén<br/>parejas]
    F --> L[Laboratorio<br/>rompecabezas]
    F --> C[Contención<br/>dados + actores]
    F --> S[audio_partida.gd<br/>música, ambientes, efectos]
    F --> B[mochila.gd<br/>inventario]
    F --> N[(mensajes.json<br/>radio)]
    M -- acceso id --> F
    A -- terminado --> F
    L -- terminado --> F
    C -- terminado --> F
    A -- suministro_recuperado --> B
    C -- marcas de animación --> S
```

## Organización del proyecto

| Carpeta | Contiene |
|---|---|
| `scenes/core/` | Flujo principal y mapa exterior |
| `scenes/levels/` | `almacen/`, `rompecabezas/`, `contencion/` |
| `scenes/arte/contencion/` | Escena de actores del combate |
| `scenes/ui/` | Dial de la radio |
| `scripts/` | Lógica: flujo, estado, mapa, minimapa, mochila, audio, y una carpeta por minijuego |
| `assets/` | Arte, audio (`aud_01/`, `aud_02/`), tipografías y créditos |
| `data/narrativa/` | `mensajes.json`: textos de la radio |
| `tests/` | Cinco pruebas automatizadas |
| `tools/` | Generadores de arte y audio |
| `docs/` | Documentación (no se exporta) |

## Señales y eventos

| Emisor | Señal o método | Quién lo usa y para qué |
|---|---|---|
| Mapa | `acceso(id)` · `pisada(evento, cuadro)` | Flujo abre la instalación · audio reproduce pasos |
| Cada desafío | `terminado(resultado)`: `victoria`, `derrota` o `abandono` | Flujo pide a `Estado` aplicar consecuencias |
| Parejas | `suministro_recuperado(id, nombre, icono)` | La mochila guarda el objeto |
| Rompecabezas | `obtener_recompensa()` | Entrega la tarjeta de acceso |
| Dados | `turno_resuelto(dado_jugador, dado_enemigo, impulso, dano_jugador, dano_enemigo)` | Los actores animan sin volver a calcular |
| Dados | `energia_inicial` · `obtener_energia_gastada()` | El gasto se descuenta una sola vez |
| Audio | `marca(evento, cuadro)` | Sincroniza sonidos con la animación |

**Decisión de diseño principal:** ningún minijuego modifica los recursos. Solo avisa el resultado; así cada uno se puede construir y probar por separado.

## Estado de la partida

`scripts/estado.gd` guarda `barras` (agua, comida, salud, energía), `completados`, `bunker_actual`, `tarjeta` y `llave`.

- `entrar(id)` rechaza una instalación fuera de orden, una partida perdida o Contención sin tarjeta; si acepta, cobra el coste.
- `resolver(resultado, recompensa, energia_gastada)` aplica premio o castigo una sola vez y limita cada barra a 0–100.
- `reiniciar()` vuelve a 60/60/60/60. No hay guardado en disco.

## Recursos gráficos y sonoros

| Tipo | Detalle |
|---|---|
| Exterior | Cuatro PNG de 1344×756 (Chanty), escala 1,5 |
| Personajes | `SpriteFrames` de 24×40 (Cartógrafo) y 56×66 (Confinado) |
| Efectos | 6 shaders y partículas en los desafíos |
| Audio | 51 pistas OGG Vorbis, 44,1 kHz; maestros WAV fuera de la importación |
| Licencias | [06-creditos.md](06-creditos.md) |


## Ejecutar en local

Desde el código (hace falta Godot 4.7.2):

```powershell
git clone --branch integracion/int02-chanty https://github.com/popperbin/seriusgamemanisha.git
```

```powershell
cd seriusgamemanisha; git checkout cf9ffb7
```

Abrir `project.godot` con Godot y pulsar **F5**.

Pruebas automatizadas:

```powershell
godot --headless --import
```

```powershell
godot --headless --fixed-fps 60 res://tests/p0_integracion.tscn
```

```powershell
godot --headless --fixed-fps 60 --script res://tests/int02_recorrido.gd
```

La prueba de audio necesita una salida de sonido real:

```powershell
godot --audio-driver WASAPI --script res://tests/audio_partida.gd
```

## Exportar

Con las plantillas de exportación de Godot 4.7.2 instaladas:

```powershell
godot --headless --export-release Windows build/MATNICHAN.exe
```

```powershell
godot --headless --export-release Web build/web/index.html
```

La versión web **no se abre con doble clic**: necesita un servidor. En la carpeta de los archivos:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

y abrir <http://127.0.0.1:8000>.

## Publicar en Vercel

### Lo que está publicado hoy

<https://matnichan.vercel.app> sirve la versión **anterior** (`99e52de`), publicada el 10-dic con autorización de Mateo: rama [`deploy/web-v0.2`](https://github.com/popperbin/seriusgamemanisha/tree/deploy/web-v0.2) (commit `ffa1616`), despliegue `dpl_DZhApcCWQgFPoK5RrqXWaqLSfD9J`.

### Actualización preparada, sin publicar

La rama [`deploy/web-cf9ffb7`](https://github.com/popperbin/seriusgamemanisha/tree/deploy/web-cf9ffb7) (commit `d126b0f`) contiene los nueve archivos de `MATNICHAN-Web-cf9ffb7.zip`, byte a byte, más un `vercel.json` sin compilación y con el despliegue automático desactivado. No se fusiona con nada.

| Archivo | SHA-256 |
|---|---|
| `index.html` | `790f0e281d8bc2c35f43c8119262a0717840063579e28da67e742cf1e2a79666` |
| `index.js` | `33c94cb3175f3333b82e2a3be5e8e86f77986f0aa2042b1631f6367a4e5bb6ba` |
| `index.pck` | `a448ab14b19cc5e5487103ab6fc90810c6bb17feda7c8e7f6cdc5a9eccc9388f` |
| `index.wasm` | `fc74679e3b97f76878947fcd4fbe1268cbfa6188182a2e33bbc3f5dc9bfa57d0` |

**Para publicar hacen falta las dos cosas:** el resultado de la auditoría de Sol y la autorización de dirección. Después:

1. Desplegar el commit `d126b0f` a producción del proyecto `matnichan`.
2. Comprobar que las cuatro huellas de arriba coinciden con los archivos servidos.
3. Abrir la página, entrar a jugar y revisar la consola.

**Respaldo:** el despliegue anterior queda guardado. Para volver a él, en Vercel → *Deployments* se promueve `dpl_DZhApcCWQgFPoK5RrqXWaqLSfD9J`.

**Hasta después de la exposición, no subir cambios a `main`:** el proyecto está conectado a GitHub y un cambio allí podría reemplazar la página por una sin el juego. La publicación automática desde `main` ([PR #18](https://github.com/popperbin/seriusgamemanisha/pull/18)) sigue pendiente y se basa en la v0.1.

## Deuda técnica conocida

- Los textos de intro, documentos y avisos están escritos en `flujo.gd`; solo la radio se lee de `mensajes.json`.
- El proyecto aún se llama `seriusgamemanisha` en `project.godot`.
- Sin guardado de partida.
