# MATNICHAN: Última Señal

**El mundo dejó de hablar. Algo sigue transmitiendo.**

Serious game de aventura narrativa, misterio postapocalíptico y supervivencia estratégica, desarrollado en Godot. El mundo se presenta en **2D con perspectiva isométrica prerenderizada**; los juegos de mesa en los búnkeres forman parte de la historia.

La identidad, el lore y la historia son prioritarios. La supervivencia es una mecánica que condiciona las decisiones del jugador, no el argumento del juego. Dirección artística steampunk industrial, brutalismo, diseño industrial y decadencia postapocalíptica, con universo y arte originales. Fallout es una referencia narrativa y de atmósfera, no una identidad visual que copiar.

- [Documento de diseño (GDD)](docs/diseno.md): identidad, propuesta de lore, dirección artística, búnkeres, mecánicas, alcance y decisiones pendientes.
- [Biblia del universo](docs/lore.md): SIA, UTOPIA, Guerra de la Cognición, El Silencio, civilizaciones y protagonista.
- [Guion y sistema narrativo](docs/narrativa.md): radio opcional, fragmentos y diálogos.
- [Marcas y propaganda](docs/marcas.md): identidad ambiental y mensajes publicitarios.
- [Dirección artística](docs/direccion-artistica.md): estilo, tres identidades gráficas, paletas y flujo de producción.
- [Catálogo de activos](docs/catalogo-assets.md): prioridades, responsables, rutas y estados.
- [Referencias visuales](docs/referencias-visuales/README.md): pruebas de concepto y primer brief ART-001.
- [Plan de sprints](docs/sprints.md): tareas de cada uno y calendario del crunch.
- Entrega académica (MVP): viernes 11 de diciembre de 2026.
- Configuración actual del repositorio: Godot 4.7, renderer GL Compatibility. Confirmar que todos disponen de la misma versión antes de construir.

## Equipo y responsabilidades

| Integrante | Rama | Responsabilidad |
|---|---|---|
| **Mateo** | `mateo` | Responsable del lore, historia e identidad; apoyo artístico y revisión creativa. No es el responsable principal de programación. |
| **Nicolain** | `nicolain` | Construcción e integración del juego en Godot, junto con Chanty. |
| **Chanty** | `chanty` | Construcción e integración del juego en Godot, junto con Nicolain. |

**Reparto técnico sugerido, pendiente de acuerdo:** Chanty, mapa isométrico 2D, cámara, escenas centrales, HUD e integración (`scripts/`, `scenes/core/`, `scenes/ui/`); Nicolain, niveles, minijuegos, balance, retroalimentación educativa y pruebas (`scenes/levels/`, `data/`, scripts propios de los niveles). Mateo trabaja principalmente en `docs/` y contenido narrativo, aportando referencias y activos artísticos coordinados en `assets/`. Los dos constructores acuerdan propietarios de escenas y scripts antes de editar; el reparto no constituye una asignación aceptada.

ChatGPT puede apoyar la elaboración de lore, diseño y arte conceptual; Claude puede apoyar la implementación. El equipo humano valida el canon, la jugabilidad y la entrega.

## Ramas

- `main` — versión estable y entregable. No trabajar directamente aquí.
- `develop` — integración de avances.
- `mateo`, `nicolain`, `chanty` — ramas de trabajo de cada integrante.
- Las propuestas de documentación o cambios transversales pueden usar ramas específicas y PR hacia `develop`.

## Flujo de trabajo

```bash
git clone https://github.com/popperbin/seriusgamemanisha.git
cd seriusgamemanisha
git checkout <tu-rama>          # mateo | nicolain | chanty

# Antes de empezar a trabajar:
git pull origin develop

# Al terminar un avance, revisar los archivos que se van a subir:
git status
git add <archivos-del-avance>
git commit -m "Qué hiciste"
git push origin <tu-rama>
```

Abrir un Pull Request hacia `develop`. Cuando la versión integrada funcione y el equipo la revise, pasar a `main` para la entrega.

## Reglas rápidas

1. Usar la misma versión de Godot en todos los equipos (el proyecto declara 4.7).
2. No subir la carpeta `.godot/` (ya está en `.gitignore`).
3. No editar la misma escena (`.tscn`) ni script compartido al mismo tiempo; coordinar cambios por el grupo.
4. Actualizar desde `develop` antes de comenzar cada jornada.
5. Escenarios en 2D isométrico prerenderizado (fondos y sprites 2D, proyección visual 2:1, `Camera2D`); HUD y minijuegos en controles 2D. Seguir el [manual artístico](docs/direccion-artistica.md); mantener marcadores provisionales si faltan recursos.
6. Utilizar activos originales o con licencia compatible y registrar atribuciones.
7. Priorizar una partida completa y funcional antes de ampliar el alcance; las propuestas de lore y reglas no son canon ni requisitos cerrados hasta validarse.
