# Plan de sprints — MATNICHAN: Última Señal

**Meta final:** el juego completo descrito en [diseno.md](diseno.md).
**Meta del viernes 11 dic:** un **mínimo funcional (MVP)**, es decir, una partida completa de 5–10 min, de principio a fin, aunque el arte sea provisional.

Regla del crunch: **primero que funcione, después que se vea bonito.** Si algo no está listo el jueves en la noche, se usa un cuadrado de color con texto y se sigue.

---

## Sprint 1 — MVP (mié 9 → vie 11 dic)

**Terminado =** se cumplen los *criterios de aceptación* de [diseno.md §7](diseno.md#criterios-de-aceptación).

### Contrato entre escenas (acordarlo ANTES de programar)

Para que Nicolain y Chanty trabajen en paralelo sin pisarse:

- Un autoload `Estado` (`scripts/estado.gd`) guarda **agua, comida, salud, energía** (0–100), el **búnker actual** y los **búnkeres completados**. Lo hace Chanty.
- Cada minijuego es **una escena independiente** en `scenes/levels/` que, al terminar, emite:
  ```gdscript
  signal terminado(resultado: String)  # "victoria" | "derrota" | "abandono"
  ```
  El minijuego **no toca las barras**: solo avisa. El mapa recibe el resultado y aplica premios y castigos. Los minijuegos los hace Nicolain.
- Mientras el otro termina, cada uno prueba su parte con valores falsos.

### Tareas

**Chanty — estructura e integración** (`scripts/`, `scenes/core/`, `scenes/ui/`)
- [ ] Autoload `Estado` con las 4 barras y el progreso.
- [ ] Menú: Jugar / Cómo jugar / Salir.
- [ ] Intro: pantalla con el texto de la transmisión de radio.
- [ ] Mapa isométrico 2D: 3 búnkeres con `Area2D`, desbloqueo en orden y el resto con candado.
- [ ] HUD con las 4 barras (`CanvasLayer` + `ProgressBar`) y el icono de radio con contador (ver [narrativa.md §2](narrativa.md#2-canales-de-información)).
- [ ] Al entrar a un búnker, cargar su minijuego; al volver, aplicar el resultado y mostrar la pantalla de resultado con la pista.
- [ ] Pantallas de victoria y derrota, con botón Reiniciar.

**Nicolain — minijuegos y balance** (`scenes/levels/`, `data/`)
- [ ] **Almacén:** juego de parejas con 6 pares, con los conceptos de `cazador-cartas` (no hace falta copiarlo) y con la señal `terminado`.
- [ ] **Laboratorio:** rompecabezas de 6 piezas intercambiables (clic en dos piezas → se intercambian).
- [ ] **Contención:** dados contra la criatura, 3 PV cada uno, opción de gastar 5 de energía para sumar +1.
- [ ] Valores de balance en un solo lugar (premios y castigos de [diseno.md §5](diseno.md#5-bucle-jugable-y-sistema-de-supervivencia)).
- [ ] Probar una partida ganando y otra perdiendo, y anotar los errores.

**Mateo — lore, textos y arte** (`docs/`, `assets/`)
- [ ] Textos finales: transmisión de la intro, una pista por búnker, final, y "Cómo jugar".
- [ ] Dato o retroalimentación educativa por minijuego (para la pantalla de resultado).
- [ ] Arte prioritario: fondo del mapa isométrico y los 3 búnkeres; después la criatura y las cartas de suministros. Usar el [manual](direccion-artistica.md) y [catálogo](catalogo-assets.md); empezar por la prueba visual [ART-001](referencias-visuales/art-001-abastecimiento.md) como referencia de cámara y materiales, sin retrasar el recorrido con marcadores provisionales.
- [ ] Revisar que todo sea coherente con el lore y que no haya nada copiado de Fallout.

### Calendario del crunch

| Día | Fin del día debe existir… |
|---|---|
| **Mié 9** | Contrato acordado. `Estado` + mapa con 3 cuadrados que se pueden clicar. Parejas funcionando con la señal. Textos de la intro. |
| **Jue 10** | Recorrido completo con arte provisional: menú → intro → mapa → 3 minijuegos → final. Barras que suben y bajan. |
| **Vie 11 (mañana)** | Arte y textos reales, pruebas de victoria y derrota, merge `develop` → `main`, exportar y entregar. |

Integración: **PR a `develop` cada noche** (miércoles y jueves). Nadie hace merge a `main` hasta el viernes.

---

## Sprints siguientes — juego completo (después de la entrega)

Se definen en detalle cuando termine el Sprint 1. Orden propuesto, tomado de [diseno.md §9](diseno.md#9-decisiones-pendientes-y-futuro):

| Sprint | Objetivo |
|---|---|
| 2 | Pulir el MVP con lo que diga el profesor: arte definitivo, sonido, música, balance. |
| 3 | Lore completo: protagonista, causa de El Silencio, documentos y registros dentro de los búnkeres. |
| 4 | Exploración: personaje que se mueve por los búnkeres, inventario, radio con baterías. |
| 5 | Más contenido: nuevos búnkeres y juegos de mesa, decisiones y finales alternativos. |
