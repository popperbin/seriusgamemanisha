# Documentación técnica · v0.2 (`99e52de`)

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
| `tests/` | Cuatro pruebas automatizadas |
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

**Revisión de resolución (en integración, [PR #37](https://github.com/popperbin/seriusgamemanisha/pull/37)):** Cartógrafo a 48×80 y objetos a 64×64. Es un cambio del estándar de producción sobre los mismos diseños aprobados.

## Ejecutar en local

Desde el código (hace falta Godot 4.7.2):

```powershell
git clone --branch integracion/int-02 https://github.com/popperbin/seriusgamemanisha.git
```

```powershell
cd seriusgamemanisha; git checkout 99e52de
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

**Publicada el 10-dic-2026 en <https://matnichan.vercel.app>**, con autorización de Mateo.

| | |
|---|---|
| Qué se publicó | Los archivos de `MATNICHAN-v0.2-Web.zip`, sin recompilar |
| Cómo | Rama aislada [`deploy/web-v0.2`](https://github.com/popperbin/seriusgamemanisha/tree/deploy/web-v0.2) (commit `ffa1616`), desplegada a producción del proyecto `matnichan`. No se fusiona con nada |
| Comprobación | `index.html`, `index.js`, `index.pck` e `index.wasm` servidos son idénticos a los del ZIP; en Chrome carga menú, introducción y exterior sin errores en consola |
| Despliegue | `dpl_DZhApcCWQgFPoK5RrqXWaqLSfD9J` |

**Hasta después de la exposición, no subir cambios a `main`:** el proyecto está conectado a GitHub y un cambio allí podría reemplazar la página por una sin el juego. Si pasa, en Vercel → *Deployments* se vuelve a promover el despliegue de arriba.

Para publicar otra versión: exportar la web, reemplazar los archivos en `deploy/web-v0.2` y desplegar ese commit a producción. La publicación automática desde `main` ([PR #18](https://github.com/popperbin/seriusgamemanisha/pull/18)) sigue pendiente y se basa en la v0.1.

## Deuda técnica conocida

- Los textos de intro, documentos y avisos están escritos en `flujo.gd`; solo la radio se lee de `mensajes.json`.
- El proyecto aún se llama `seriusgamemanisha` en `project.godot`.
- Sin guardado de partida.
- El epílogo muestra `<null>` como frecuencia del Ingeniero.
