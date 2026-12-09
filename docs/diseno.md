# Documento de diseño — Serious game de supervivencia

> Borrador para discutir en equipo. Lo marcado con ❓ está **sin decidir**: escriban su opinión en el grupo o editen este archivo.
> Entrega: **viernes 11 de diciembre de 2026**.

## 1. La idea en una frase

Un sobreviviente recorre un mundo post-apocalíptico, visto de lado como un corte transversal (una "maqueta" donde se ven las salas por dentro), y en cada búnker que entra debe superar un **minijuego de mesa** para conseguir recursos y seguir vivo.

Es un **multijuego de mesa** unido por una historia de supervivencia.

> Inspiración: juegos de refugios post-apocalípticos con vista de corte lateral. Usamos **nombres, personajes y arte propios**: nada copiado de Fallout (ni Vault Boy, ni logos).

## 2. ¿Qué aprende el jugador? ❓

Al ser un *serious game*, necesitamos un objetivo de aprendizaje. Opciones:

- **A. Gestión de recursos:** decidir en qué gastar agua, comida y medicinas.
- **B. Primeros auxilios y supervivencia real:** cada búnker enseña algo, como potabilizar agua o tratar una herida.
- **C. Habilidades mentales:** memoria (parejas), lógica (rompecabezas), estrategia y probabilidad (combate).

❓ **Decidir cuál.** Se pueden combinar: C con un toque de B en los textos.

## 3. Cómo se juega (bucle principal)

```
 ┌──────────────┐     entra a      ┌──────────────┐   gana / pierde   ┌──────────────┐
 │  MAPA EXTERIOR│ ───────────────▶ │  BÚNKER =    │ ────────────────▶ │  RECOMPENSA  │
 │  (vista lateral)                 │  MINIJUEGO   │                   │  o CASTIGO   │
 └──────────────┘ ◀─────────────── └──────────────┘                   └──────┬───────┘
        ▲                                                                     │
        └──────────────────── las barras siguen bajando ◀─────────────────────┘
```

- **Barras** que bajan con el tiempo: **Agua, Comida, Salud, Energía**.
- Ganar un minijuego sube una o más barras. Perderlo baja la Salud.
- Si alguna barra llega a 0 → **Game Over**.
- Superar todos los búnkeres → **Victoria** (llegar al refugio seguro / la radio de rescate ❓).

## 4. Los búnkeres (diseño de niveles)

| # | Búnker | Minijuego | Recompensa | Base que ya tenemos |
|---|---|---|---|---|
| 1 | Almacén abandonado | **Parejas de cartas** (encontrar suministros iguales) | Comida + Agua | ✅ `cazador-cartas` casi completo |
| 2 | Laboratorio | **Rompecabezas** ❓ (deslizante de 3x3 o armar una imagen) | Botiquín → Salud | Clics con `Area2D`, igual que las cartas |
| 3 | Guarida del mutante | **Combate con juego de mesa** ❓ (ver opciones abajo) | Energía + llave del refugio | Timers, `tween`, sonidos |

Dificultad: cada búnker es más difícil que el anterior (más cartas, más piezas, mutante con más vida).

### Opciones para el combate contra el mutante ❓

| Opción | Cómo funciona | Dificultad de programar |
|---|---|---|
| **Dados** | Jugador y mutante tiran dados; el mayor hace daño. Objetos que dan +1 | ⭐ Fácil |
| **Piedra, papel o tijera** (Ataque / Defensa / Esquivar) | Eliges acción, el mutante elige al azar | ⭐ Fácil |
| **Cartas "mayor gana"** | Robas cartas con valores; comparas con el mutante | ⭐⭐ Media |

**Recomendación:** dados o piedra-papel-tijera, porque solo quedan 2 días.

## 5. Pantallas (mockups que hay que dibujar)

Bocetos rápidos para que todos imaginemos lo mismo. **Nicolain** los pasa a algo visual (papel, Figma o Canva).

**Pantalla 1 — Menú**
```
┌─────────────────────────────────────┐
│          NOMBRE DEL JUEGO ❓          │
│                                     │
│            [  JUGAR  ]              │
│            [ CÓMO JUGAR ]           │
│            [  SALIR  ]              │
└─────────────────────────────────────┘
```

**Pantalla 2 — Mapa exterior (vista lateral en corte)**
```
┌─────────────────────────────────────────────────────┐
│ 💧▓▓▓▓░░  🍖▓▓▓░░░  ❤▓▓▓▓▓░  ⚡▓▓░░░░      Día 1  │  ← HUD (barras)
│   ☁        ☁            ☀                          │
│ ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ │  ← superficie
│ ┌──────────┐   ┌──────────┐   ┌──────────┐          │
│ │ BÚNKER 1 │   │ BÚNKER 2 │   │ BÚNKER 3 │          │  ← clic para entrar
│ │ Almacén  │   │  Lab 🔒  │   │ Mutante🔒│          │    (se desbloquean en orden)
│ └──────────┘   └──────────┘   └──────────┘          │
└─────────────────────────────────────────────────────┘
```

**Pantalla 3 — Minijuego (plantilla común)**
```
┌─────────────────────────────────────────────────────┐
│ 💧▓▓▓░  🍖▓▓░  ❤▓▓▓▓░  ⚡▓░        [ Salir ]       │
│                                                     │
│            ZONA DEL MINIJUEGO                       │
│      (cartas / piezas / dados vs mutante)           │
│                                                     │
│ 📜 Dato de supervivencia: "El agua se hierve..." ❓ │  ← parte educativa
└─────────────────────────────────────────────────────┘
```

**Pantalla 4 — Resultado:** "¡Ganaste! +30 Comida" / "Game Over" / "Victoria".

## 6. Quién hace qué (hasta el viernes)

| | Mateo — programación | Nicolain — arte, UI y sonido | Chanty — contenido y niveles |
|---|---|---|---|
| **Miércoles** | Cerrar este documento con el equipo | Mockups de las 4 pantallas | Decidir objetivo de aprendizaje (punto 2) y escribir los datos de supervivencia |
| **Jueves** | Barras + mapa + cambio de escenas; traer el minijuego de parejas | Sprites: personaje, búnkeres, cartas, mutante, fondo | Diseñar dificultad de cada búnker; reglas del combate y del rompecabezas |
| **Viernes** | Rompecabezas + combate, integrar todo en `develop` → `main` | Sonidos, música y pulir la interfaz | Probar el juego completo, anotar errores, textos finales |

## 7. Decisiones pendientes ❓ (para cerrar hoy)

1. Objetivo de aprendizaje (punto 2).
2. Nombre del juego.
3. Tipo de rompecabezas del búnker 2.
4. Juego de mesa del combate contra el mutante.
5. ¿Cuál es la meta final? (radio de rescate, refugio seguro, cura...)
6. ¿Las barras bajan en tiempo real o solo al salir de cada búnker? *(Más fácil: al salir de cada búnker.)*
