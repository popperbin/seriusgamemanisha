# Auditoría de continuidad narrativa · v0.2 (`99e52de`)

Método: lectura de todos los textos de `scripts/flujo.gd`, `data/narrativa/mensajes.json` y las escenas de los desafíos, y recorrido completo con [capturas](07-pruebas.md). No se cambió ningún texto.

**Resultado: no hay contradicciones con el canon aprobado y ningún texto resuelve un misterio reservado.**

## Recorrido

| Tramo | Lo que ve el jugador | Continuidad |
|---|---|---|
| Introducción | «Aquí estación central SIA… No dejen que esta sea nuestra última señal.» | ✅ La recupera el epílogo |
| Exterior | Registro de campo, objetivo «Almacén» | ⚠️ El juego no dice por qué ir al Almacén (ver 1) |
| Almacén | Parejas · Registro de distribución 014 · radio R01 «Su solicitud de alimentos ha sido aprobada» | ✅ El registro abre la duda de quién recibe los suministros y SIA responde con un trámite imposible |
| Laboratorio | Credencial · Informe 028 (orden de aislamiento, autor restringido) · radio R02 «no esperen otra autorización» | ✅ Primera voz que podría ser humana |
| Contención | Protocolo de continuidad biológica · radio R03 «solicite permiso en la terminal de salida» | ✅ Refuerza el encierro sin explicar qué era el Confinado |
| Encuentro | «Confinado» en el marcador; «la criatura» en los mensajes | ✅ Compatible: nunca se afirma qué es |
| Epílogo | «Era una grabación.» → el ingeniero llama → «Aquí refugio 07. Te escuchamos.» | ✅ Refugio 07 sin rostro ni nombre |

## Observaciones

| # | Observación | Gravedad | Propuesta | Quién |
|---|---|---|---|---|
| 1 | Ningún texto en pantalla conecta la llamada con las tres instalaciones | Baja | Decirlo en voz alta al demostrar. Después: una línea tras la introducción | Mateo / Astra |
| 2 | En el epílogo se ve `<null>` donde iría la frecuencia del Ingeniero (`flujo.gd`, función `escuchar`) | **Alta para la demostración** | Mostrar la frecuencia solo si existe | Astra |
| 3 | «Archivo de personajes» presenta a Remedios, Aurelio, Tuerca e Iván, que no aparecen en esta historia | Baja | Presentarlos como habitantes del mundo; no abrirlo en la demostración | — |
| 4 | Al perder el combate se lee «Te quedaste sin vida», pero la partida sigue (solo resta 15 de salud) | Baja | Después de la entrega: distinguir puntos de vida del combate y salud | Nicolain |
| 5 | La biblioteca tiene dos reacciones del ingeniero (V01, V02) que el juego no muestra | Ninguna | Queda para después | — |

## Lo que no se debe explicar al exponer

Quién empezó la guerra, quién ordenó el aislamiento, si alguna IA es consciente, quién responde desde Refugio 07, qué es o fue el Confinado, qué hay en el subsuelo y el nombre del Ingeniero. Si preguntan: **«Es un misterio deliberado; el juego deja sospechar, no comprobar»**.
