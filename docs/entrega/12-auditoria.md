# Guía de auditoría independiente · para Sol

Objetivo: comprobar que el paquete dice la verdad sobre el juego `99e52de`.

| # | Afirmación | Cómo comprobarla |
|---|---|---|
| 1 | Los paquetes son los probados | `Get-FileHash` sobre los ZIP y comparar con [00](00-version.md#huellas-sha-256) |
| 2 | Las pruebas pasan | Comandos de [04](04-tecnica.md#ejecutar-en-local) sobre un clon limpio |
| 3 | Reglas y cifras del GDD | `scripts/estado.gd`, `scripts/parejas/tablero.gd`, `scripts/dados/capa_dados.gd` |
| 4 | Combate: 15/6/15 sin impulso y 21/5/10 con impulso (50 % y 81 %) | `python -c "from itertools import product as p; [print([sum((a+i>b)-(a+i<b)==s for a,b in p(range(1,7),repeat=2)) for s in (1,0,-1)]) for i in (0,1)]"` |
| 5 | Autoría por persona | `git log --all --format="%h %an %s"` y los commits enlazados en [06](06-creditos.md) |
| 6 | Existe el defecto `<null>` | [Captura](evidencias/17-epilogo-grabacion.png) y `escuchar()` en `scripts/flujo.gd` |
| 7 | La web pública es el paquete probado | Descargar `index.pck` de <https://matnichan.vercel.app/index.pck> y comparar su hash con el del ZIP |
| 8 | La rúbrica está bien cruzada | Revisar estados y pesos en [03](03-matriz-cumplimiento.md#rúbrica-del-docente) |

## Lo que nadie ha verificado todavía

- Partida humana completa, duración y dificultad.
- Aprendizaje con usuarios.
- Partida completa dentro de un navegador (solo hasta el exterior).
- Licencias externas contra sus páginas de origen.
- Dos de las cuatro páginas de los CDC citadas en [11](11-referencias.md).
- La apertura del ejecutable en un computador distinto al de Mateo.
