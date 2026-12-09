# Serious Game — seriusgamemanisha

Serious game (juego con propósito educativo) hecho en **Godot 4.7** (renderer GL Compatibility).

> Supervivencia post-apocalíptica con minijuegos de mesa en cada búnker.
> 👉 **Lean primero el [documento de diseño](docs/diseno.md)** y opinen sobre las decisiones pendientes.

## Equipo y responsabilidades

| Integrante | Rama | Responsable de | Carpetas |
|---|---|---|---|
| **Mateo** | `mateo` | Programación y mecánicas: movimiento del jugador, reglas del juego, puntaje, guardado, menú y cambio de escenas | `scripts/`, `scenes/core/` |
| **Nicolain** | `nicolain` | Arte, interfaz y sonido: sprites, fondos, animaciones, HUD, pantallas de menú, música y efectos | `assets/`, `scenes/ui/` |
| **Chanty** | `chanty` | Contenido educativo y niveles: preguntas/retos, diálogos, diseño de niveles, retroalimentación al jugador y pruebas de juego | `data/`, `scenes/levels/` |

Cada uno trabaja sobre todo en **sus carpetas**: así evitamos conflictos en los `.tscn`, que Godot no mezcla bien.

## Ramas

- `main` — versión estable y entregable. Nadie trabaja directo aquí.
- `develop` — integración: aquí se juntan los avances de todos.
- `mateo`, `nicolain`, `chanty` — rama de trabajo de cada integrante.

## Flujo de trabajo

```bash
git clone <url-del-repo>
git checkout <tu-rama>           # mateo | nicolain | chanty

# antes de empezar a trabajar
git pull origin develop

# al terminar un avance
git add .
git commit -m "Qué hiciste"
git push origin <tu-rama>
```

Luego abran un **Pull Request** de su rama hacia `develop`. Cuando `develop` funcione bien, se pasa a `main` para entregar.

## Reglas rápidas

1. Abrir el proyecto con **Godot 4.7** (la misma versión todos).
2. No subir la carpeta `.godot/` (ya está en `.gitignore`).
3. No editar la misma escena (`.tscn`) que otro al mismo tiempo; si hace falta, avisen por el grupo.
4. Hacer `pull` de `develop` antes de empezar cada día.
