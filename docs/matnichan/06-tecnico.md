# Diseño técnico

> **Aviso:** esta página describe la candidata anterior (`9341d79`). La documentación técnica vigente es [`docs/entrega/04-tecnica.md`](../entrega/04-tecnica.md).

Responsables: Chanty y Nicolain. Describe la candidata `9341d79` ([PR #15](https://github.com/popperbin/seriusgamemanisha/pull/15)). Rutas relativas a la raíz de esa rama.

## Base

| | |
|---|---|
| Motor | Godot 4.7.2, GL Compatibility |
| Ventana | 1280×720, `stretch/mode="viewport"`, filtro Nearest |
| Escena principal | `scenes/core/flujo.tscn` |
| Autoload | `Estado` (`scripts/estado.gd`) |
| Exportaciones | Web (sin hilos) y Windows x64, en `export_presets.cfg` |

## Piezas

| Archivo | Hace |
|---|---|
| `scripts/flujo.gd` | Menú, intro, radio, documentos, resultados, finales; abre cada minijuego |
| `scripts/estado.gd` | Recursos, progreso, credencial, llave. Único que modifica las barras |
| `scenes/core/mapa_completo.tscn` | Exterior |
| `scenes/levels/almacen/`, `scripts/parejas/` | Parejas |
| `scenes/levels/rompecabezas/`, `scripts/rompecabezas/` | Rompecabezas |
| `scenes/levels/contencion/`, `scripts/dados/` | Dados |
| `scripts/mochila.gd` | Inventario |
| `assets/art_char_01/cartografo/` | Protagonista animado |
| `tests/p0_integracion.tscn` | Prueba del recorrido |

## Contratos

| Quién emite | Contrato |
|---|---|
| Mapa | `acceso(id: String)` con `almacen`, `laboratorio` o `contencion`; `activar_exterior(bool)` |
| Cada minijuego | `terminado(resultado: String)` con `victoria`, `derrota` o `abandono`. No toca las barras |
| Parejas | además `suministro_recuperado(id, nombre, icono)` |
| Rompecabezas | `obtener_recompensa() -> StringName` |
| Dados | `energia_inicial`, `obtener_energia_gastada()`, `turno_resuelto(dado_jugador, dado_enemigo, impulso, dano_jugador, dano_enemigo)` |
| Estado | `entrar(id) -> bool`, `resolver(resultado, recompensa, energia_gastada) -> bool` |

## Probar

```sh
godot --headless --editor --import
godot --headless res://tests/p0_integracion.tscn
godot
```

## Publicación

Propuesta en [PR #18](https://github.com/popperbin/seriusgamemanisha/pull/18): Vercel compila, prueba y publica en <https://matnichan.vercel.app> cuando cambia `main`. Procedimiento y reversión: [despliegue.md](https://github.com/popperbin/seriusgamemanisha/blob/ff4adf2/docs/despliegue.md). Ejecutables y huellas SHA-256: [entrega-11dic.md](https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/entrega-11dic.md).

## Ramas

`main` entregable · `develop` integración · una rama por encargo con PR hacia `develop` · nadie edita la misma escena a la vez · las fusiones las hace el equipo.

## Deuda conocida

| Tema | Detalle |
|---|---|
| Textos duplicados | `flujo.gd` tiene los textos; `data/narrativa/mensajes.json` (otra rama) es la biblioteca. TEC-03 |
| Colisiones | Solo el perímetro del mapa |
| Sintonía | Prototipo aparte en `escaparate/art_nar_01/` (#19), sin conectar. [Ficha](https://github.com/popperbin/seriusgamemanisha/blob/9eabe16/docs/referencias-visuales/art-nar-01/sintonia.md) |
| Nombre del proyecto | `config/name` sigue en `seriusgamemanisha` |
| Créditos | El juego no los muestra ([11](11-derechos.md)) |
