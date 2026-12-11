# Créditos, uso de inteligencia artificial y licencias

Solo se atribuye lo que tiene evidencia en el repositorio. **No es una revisión legal.**

## 1. Contribuciones humanas

| Integrante | Contribución verificable | Evidencia |
|---|---|---|
| **Mateo** (`popperbin`) | Dirección creativa: nombre, narrativa, identidad y aprobación de cada decisión de arte, audio y guion. Gestión del repositorio y coordinación de las herramientas de IA | [Registro de decisiones](../matnichan/08-decisiones.md) · [acta audiovisual](https://github.com/popperbin/seriusgamemanisha/commit/71d331e856ac94b5df8df8f58c4536d951c209cb) |
| **Nicolain** (`nikodecastro`) | Programación de los tres minijuegos (parejas, rompecabezas deslizante, dados), la mochila y sus señales. Su versión jugable (`037e0f1`: supervivencia, minimapa, colisiones, combate con dados, Estación SIA) es la base de la integración INT-04 | [`0a7100f`](https://github.com/popperbin/seriusgamemanisha/commit/0a7100f) · [`44a2330`](https://github.com/popperbin/seriusgamemanisha/commit/44a2330) · [`7987546`](https://github.com/popperbin/seriusgamemanisha/commit/7987546) |
| **Chanty** (`juansebas052-sudo`) | Mapa exterior: cuatro fondos (generados con IA), composición, accesos, cámara y movimiento, incluida la orientación en diagonal de la versión final | [`87b99af`](https://github.com/popperbin/seriusgamemanisha/commit/87b99af) · recuperación de su prototipo [`e8441c8`](https://github.com/popperbin/seriusgamemanisha/commit/e8441c8) · [procedencia](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/docs/mapa-chanty.md) · [integración final](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/docs/int-02/chanty-final.md) |

La mayoría de los commits salen de la cuenta de Mateo e incluyen trabajo producido por agentes de IA bajo su dirección. **El número de commits no mide el aporte de cada persona.**

## 2. Herramientas de inteligencia artificial

La IA se usó de forma amplia: código, arte, audio y documentación. El equipo humano dirigió, revisó y aprobó.

| Herramienta | Para qué | Evidencia |
|---|---|---|
| **Claude** (Anthropic; modelos Opus 5.5 y Sonnet 5.5) | Arte inicial y recursos, integración de despliegue, narrativa, documentación y este paquete | Commits con la línea `Co-Authored-By: Claude`; PR #4, #5, #7–#10, #16, #18, #20, #23, #33 |
| **Astra** (agente de IA; usa ImageGen para imágenes) | Personajes, interfaz, enemigo, integración de las candidatas y pruebas | PR #12, #15, #19, #22, #28–#30, #35, #39, #40 y sus archivos de *prompts* |
| **Antigravity** (agente de IA) | Música y efectos por síntesis con programas propios | PR [#27](https://github.com/popperbin/seriusgamemanisha/pull/27) y [#36](https://github.com/popperbin/seriusgamemanisha/pull/36); `tools/audio/` |
| **ChatGPT** | Apoyo a lore, diseño y arte conceptual, según el README del 9-dic | [README](../../README.md) · alcance exacto sin documentar |
| **Sol** (agente de IA) | Auditoría independiente | Encargo; resultado pendiente |
| Generador de imágenes no identificado | Los cuatro fondos del exterior | Confirmado por Mateo; Chanty debe indicar la herramienta |

## 3. Recursos propios del proyecto

| Recurso | Cómo se produjo |
|---|---|
| Cartógrafo, Confinado, retratos, interfaz, ilustraciones narrativas | IA generativa más edición y exportación por Astra, aprobados por Mateo |
| Interiores y compuerta | Composición del equipo sobre piezas CC0 (provisionales) |
| 51 pistas de audio | Síntesis original de Antigravity ([procedencia](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/docs/audio/AUD-02-procedencia.md)) |
| Voces de radio (R00–R03, E01) y narración del prólogo | Nicolain, con síntesis de voz Piper (modelos Sharvard es_ES y Claude es_MX) y mezcla en FFmpeg ([fichas](../../assets/audio/CREDITOS.md)) |
| Guion, universo y textos | Mateo (dirección) con apoyo de IA |
| Código del juego | Nicolain, Chanty y agentes de IA |
| Fondos del exterior | Chanty con IA; autorizados para MATNICHAN y la entrega académica |

## 4. Recursos externos usados en el juego

| Recurso | Autor | Licencia | Obligación |
|---|---|---|---|
| Iconos de suministros y radio ([game-icons.net](https://game-icons.net)) | Delapouite, Lorc, rihlsul | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) | Atribución: ✅ visible en «Sonido y créditos» y en la Mochila |
| Barlow Condensed, IBM Plex Mono | Google Fonts / IBM | SIL OFL 1.1 | Incluyen su licencia |
| Sonidos de los minijuegos | HaelDB, flush, rubberduck, sauer2, yd, Kenney | CC0 | Ninguna |
| Rejillas, señalización y tuberías | Kenney (Tiny Factory), ARoachIFoundOnMyPillow | CC0 | Ninguna |
| Consejos de emergencia | Basados en guías de los CDC | Texto propio | Se cita la fuente en [11](11-referencias.md) |
| Motor Godot | Colaboradores de Godot Engine | MIT | Conservar el aviso de licencia |

Referencias estudiadas pero **no incluidas**: Chrono Trigger, Metal Gear, Octopath Traveler, Fallout y *60 Seconds! Reatomized*.

Detalle por archivo: [parejas](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/assets/parejas/CREDITOS.md) · [rompecabezas](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/assets/rompecabezas/CREDITOS.md) · [contención](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/scenes/levels/contencion/CREDITOS.md) · [interiores](https://github.com/popperbin/seriusgamemanisha/blob/cf9ffb7/assets/art_prod_01/CREDITOS.md)

## 5. Sin acreditar o pendiente

| # | Pendiente | Quién |
|---|---|---|
| 1 | La rama pública `PRINCIPAL` contiene una hoja de sprites de Pokémon y un video descargado de una web de fondos. **El juego entregado no los usa** | Chanty |
| 1b | `main` (`037e0f1`) usaba en el menú el vídeo `post-apocalyptic-town-moewalls-com_1.ogv` y `fondo_menu.jpg`, generados por Chanty con IA según Mateo (falta la herramienta). A petición de Chanty el menú vuelve a usarlos (INT-05) | Chanty |
| 2 | Herramienta y condiciones de uso de los cuatro fondos del exterior | Chanty |
| 3 | El repositorio es público y no tiene archivo de licencia | Equipo |
| 4 | No hay acuerdo escrito sobre la titularidad | Equipo |
| 5 | Condiciones de la herramienta de imágenes para usos comerciales | Mateo |
| 6 | Licencias externas: tomadas de los archivos de créditos, sin volver a comprobarlas en cada página de origen | Sol |
