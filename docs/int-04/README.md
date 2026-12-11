# INT-04 · Integración definitiva de MATNICHAN

Rama `mateo2/gallant-bardeen-tk6bci`. Base: `main` de Nicolain (`037e0f1`). Se fusionaron, sin *force push* y sin borrar trabajo de nadie, las ramas académicas aprobadas. Cada resultado de este documento corresponde al SHA indicado en la PR consolidada; los registros de CI llevan ese SHA en `build/logs/commit.txt`.

## 1. SHA de origen

| Línea | SHA | Qué aporta | Incorporado |
|---|---|---|---|
| `main` (Nicolain) | `037e0f1` | Juego jugable: mochila, supervivencia, minimapa, Almacén, Laboratorio, Contención con dados, accesos y colisiones, Estación SIA, final y menú | Sí, base |
| PR #40 | `cf9ffb7` | v0.2 académica: estado, capítulo 1, radio, epílogo, orientación de Chanty | Sí (lógica portada, ver §2) |
| PR #44 | `02aca7c` | Revisión de Nicolain e INT-03 | Sí |
| PR #41 | `adeaaa9` | UI-REV-02 (instrumentos, umbrales, tipografía) | Sí, en escenas oficiales |
| PR #42 | `48aa2ef` | DIR-02 (contratos y revisión UI) | Sí, documentación |
| PR #43 | `8f04a35` | CLOUD-01 (CI, paquetes, Chromium, preview) | Sí, adaptado a INT-04 |
| PR #45 | `b6c9a42` | ART-REV-02 (maestros, 15 iconos, AV-REV-01) | Sí |
| PR #38 | `d8acf2c` | Cierre académico (docs/entrega) | Sí, actualizado aquí |
| PR #46 | `0fc5d2a` | ART-BRIDGE-01 (piloto MCP) | **No**: herramienta de producción, no afecta al juego |
| `origin/nicolain` | `7987546` | Rama anterior de Nicolain | Ya contenida en `037e0f1` |
| ART-REV-01 (#37) | — | Iconos descartados | **Excluido** por dirección; sustituido por ART-REV-02 |

## 2. Matriz de integración

| Sistema | Fuente conservada | Fuente retirada o absorbida | Resultado |
|---|---|---|---|
| Escena principal | `scenes/core/juego.tscn` (Nicolain) | `scenes/core/flujo.tscn` y `scripts/flujo.gd` (académica) | Un solo controlador; `flujo` se retiró tras portar lo que aportaba |
| Estado de partida | `scripts/estado.gd` → autoload `Expedicion` | Estado disperso en `flujo.gd` | Completados, transmisiones recibidas y leídas, derrotas, reinicio limpio. Nombre `Expedicion` porque `Estado` choca con `enum Estado` de `carta.gd` |
| Supervivencia | `supervivencia.gd` (Nicolain): salud, hambre, sed, infección | Barras agua/comida/energía de v0.2 | Reglas de Nicolain intactas; HUD con umbrales UI-REV-02 (25 % bajo, 10 % crítico) |
| Mochila | `mochila_hud.gd` (Nicolain) | — | Iconos ART-REV-02 de 64 px; IDs funcionales sin cambios |
| Minimapa y accesos | Nicolain + mapa de Chanty | `scripts/mapa.gd` | Guía al siguiente objetivo hasta la Estación SIA |
| Movimiento | `character_body_2d.gd` fusionado | — | Rumbo por la tecla (corrección INT-02), señal `pisada` para audio |
| Narrativa capítulo 1 | `data/narrativa/mensajes.json` + `scripts/narrativa/catalogo.gd` | Textos en `flujo.gd` | R00 al empezar; D/R por instalación; E01 al transmitir |
| Radio y Sintonía | `radio_hud.gd` + `senal_recibida.gd` reescritos | Pantalla de radio de v0.2 | Registro consultable, aparato, retratos, frecuencia y dial, escritura progresiva |
| Epílogo | `radio_hud.reproducir_epilogo()` | `flujo.epilogo()` | La llamada es una grabación; «Aquí Refugio 07. Te escuchamos» se conserva |
| Combate | `capa_dados.gd` (Nicolain) | Encuentro académico (`scenes/arte/contencion`) se conserva solo como banco de pruebas | Escala entera (3,0 y 2,0), marcas de audio sincronizadas |
| Audio | `musica_fondo.gd` hereda el orquestador AUD-02 | `scripts/audio_partida.gd` | Un solo autoload; 5 buses; marcas de sincronía |
| UI-REV-02 | `scripts/ui/instrumentos.gd` | `revision/ui_rev_02` (escaparates) | Aplicado a radio, registro, HUD y fichas; los escaparates se retiraron |
| Final | `final_partida.gd` (Nicolain) | — | Victoria y derrota distintas; volver al menú |
| Menú | `menu_principal.gd` (Nicolain) | — | Carga síncrona bajo cortina (la precarga en hilo se bloqueaba); fondo de Chanty (§5) |
| CI y publicación | CLOUD-01 adaptado | — | §7 y §8 |

## 3. Cambios funcionales

- Partida completa: menú → R00 → Almacén (6 suministros, hambre) → D01/R01 → Laboratorio (tarjeta) → R02 → Contención (sed e infección) → derrota con retirada o victoria → señal SIA → Estación SIA → epílogo E01 → victoria → menú → reinicio limpio.
- El registro de la radio indica recibidas y sin leer; `Esc` lo cierra; el foco de teclado va al primer mensaje sin leer.
- Salida ordenada (`MusicaFondo.salir()`): detiene reproductores antes de cerrar y reduce los avisos de recursos en uso.

### Regla del segundo intento (aprobada por Mateo el 11-dic)

Comportamiento actual, tal como lo programó Nicolain, **sin cambios**:

1. Primera derrota en Contención: el jugador se retira con salud 1; sed e infección bajan al nivel de reintento; vuelve al mapa.
2. El HUD sugiere usar el botiquín si lo tiene; si no, avisa «Esta es tu última oportunidad».
3. El botiquín **no** es obligatorio para volver a entrar.
4. Segunda derrota: fin de partida («El Confinado te derrotó en el segundo intento»), tenga o no botiquín.

Conflicto de diseño resuelto: en v0.2 (`cf9ffb7`) cada derrota restaba salud y se podía reintentar hasta agotarla. Mateo aprobó la regla de Nicolain como definitiva ([acta](../matnichan/08-decisiones.md#acta-de-dirección-int-04--11-dic-2026)). La prueba INT-04 cubre ambas ramas actuales (con y sin botiquín).

## 4. Cambios visuales

- Cartógrafo: maestros ART-REV-02 (A 24×40, tres vistas). Los ciclos de 62/31 cuadros **no** se simularon; las animaciones de caminar de ART-CHAR-01 siguen como **provisionales**.
- Confinado: maestro aprobado 56×66 en reposo. El cuadro de ataque sigue **provisional**.
- NEAREST en actores y escalas enteras (Cartógrafo 3,0; Confinado 2,0). Comprobado en `tests/art_ui_revision.gd` y `tests/p0_integracion.gd`.
- 15 iconos ART-REV-02 (32 y 64 px), incluidos los seis suministros. `senal_sia` usa el icono de radio por decisión de Nicolain.
- No se redibujó ningún personaje ni se generó arte nuevo.

## 5. Recursos definitivos y provisionales

| Recurso | Estado | Nota |
|---|---|---|
| Mapa de Chanty (4 piezas) | Definitivo | Autorización documentada en `docs/mapa-chanty.md` |
| 15 iconos ART-REV-02 | Definitivos | Aprobados en PR #45 |
| Maestros Cartógrafo y Confinado | Definitivos | PR #45 |
| Ciclos de caminar del Cartógrafo | Provisionales | Pendiente ART-CHAR |
| Ataque del Confinado | Provisional | Pendiente |
| Música y efectos AUD-01/02 (51 pistas) | Definitivos | Sin regenerar |
| Vídeo del menú `post-apocalyptic-town-moewalls-com_1.ogv` | Vuelve al menú en INT-05 a petición de Chanty | Según Mateo, generado por Chanty con IA. Se prefirió la pieza del mapa como fondo. Pendiente: herramienta usada |
| `assets/menu/fondo_menu.jpg` | Vuelve al menú en INT-05 a petición de Chanty | Según Mateo, generado por Chanty con IA |
| Fondo del menú | Vídeo e imagen de Chanty (INT-05) | Entre el 11-dic y INT-05 se usó la pieza 3 del mapa |

## 6. AV-REV-01 y DIR-02

| Hallazgo AV-REV-01 | Estado |
|---|---|
| P0 Victoria / `aro_suelo`: esperar 1,15 s y no cortar el combate | Resuelto (`contexto()` retrasa `cancelar_combate`; marca `aro_suelo` a +0,36 s) |
| P0 Limitador en Master y recalibrado de buses | Resuelto (Limiter −0,5 dB; Música −6, Ambiente −8,5, Radio −3,5, Efectos −2) |
| P1 Aviso de radio y cama durante el mensaje | Resuelto (`aviso_radio()`, `cama_radio()`) |
| P1 Pisadas sincronizadas | Resuelto en parte: paso en cuadros 0 y 3 de `caminar`; micro-tono y polvo pixel art pendientes |
| P1 Chispas pixel art en impactos | Pendiente (VFX, requiere arte) |
| P2 Vapor, bloqueo de defensa, partículas por instalación, fundido cuantizado | Pendientes (VFX) |
| Tablero del Almacén +7 dB | Corregido a +3 dB |

DIR-02 (revisión UI-REV-02): los escaparates ya no sustituyen a las escenas; el sistema de instrumentos se aplicó a la radio, el registro, el HUD de supervivencia y las fichas de mochila. Los contratos de personajes y objetos se respetaron (IDs funcionales intactos).

## 7. Pruebas (Godot 4.7.2)

| Prueba | Marcador | Resultado local |
|---|---|---|
| Importación limpia | sin errores | OK (3/3 copias limpias) |
| Validación de los 37 scripts con autoloads | `SCRIPTS OK 37` | OK |
| P0 (rumbos, NEAREST, escalas, abandono, victoria, impulso) | `P0 OK` | OK |
| Arte y UI (15 iconos, maestros, vistas, tema, umbrales) | `ARTE-UI OK` | OK |
| Combate del Confinado | `ART-ENM-02 OK` | OK |
| Recorrido completo INT-04 (67 comprobaciones) | `INT-04 OK` | OK, nativo y en Chromium |
| Exportación Web y Windows + SHA-256 | `SHA256SUMS` | OK |
| Chromium/Playwright: menú, versión visible, partida, recorrido | `INT-04 OK` en consola | OK |

Las 67 comprobaciones cubren buses, música, movimiento, sintonía R00, Almacén con mochila llena, consumo y reserva, Laboratorio, Contención, derrota con retirada, botiquín, victoria, señal, minimapa, epílogo, final, regreso al menú, reinicio, mochila vacía y derrota definitiva. Las capturas reales de `capturas/` salen de este mismo recorrido (Xvfb, OpenGL 3).

### Investigaciones

- **Código 134 «de Chromium»** (CI `48804530623`): no venía del navegador. Lo produce `web-recorrido.sh` al reimportar el proyecto desde cero: Godot 4.7.2 aborta de forma intermitente (`malloc(): corrupted top size`) al importar una fuente TTF. Se reprodujo 1 vez de 7. Corrección: la copia de diagnóstico reutiliza la importación ya verificada (6/6 sin fallo). La primera importación de `build.sh` reintenta una sola vez **solo** ante ese aborto y lo deja registrado en `results.txt`.
- **«Resources still in use at exit»**: son reproducciones OGG retenidas por el `AudioServer` con el controlador Dummy en modo *headless*, que no procesa las bajas pendientes. `MusicaFondo.salir()` ordena el cierre del juego (botón Salir), pero el recorrido de prueba aún termina con 22 y el banco del Confinado con 4. No afecta a la partida; la advertencia no se ocultó (el filtro de CI que la tolera ya existía en CLOUD-01) y queda como pendiente técnico.
- **Bloqueo intermitente al pulsar Jugar**: la precarga en hilo de `jugabilidad.tscn` quedaba en `THREAD_LOAD_IN_PROGRESS`. Se sustituyó por carga síncrona bajo la cortina.

Windows: el ejecutable se arranca en `windows-2022` dentro de CLOUD-01 (comprueba `scenes/core/juego` en el registro). Aquí no hay equipo Windows; el resultado queda en el CI de la PR.

## 8. Vercel

| Qué | Estado |
|---|---|
| Fallo de `037e0f1` (dpl_5JKEXsbp…) | Causa: el proyecto ejecuta `bash tools/web/build.sh` y ese commit no lo contiene (código 127) |
| Corrección | `tools/web/build.sh` instala Godot 4.7.2 con huellas SHA-256, corre importación, scripts, P0 e INT-04, y exporta con la versión visible. `vercel.json` versiona la configuración |
| Producción | `main` deja de publicar automáticamente (`deploymentEnabled.main: false`). Publicar exige promover la candidata probada |
| Dominio público | <https://matnichan.vercel.app> **sin cambios**: sigue en v0.2 (`dpl_DZhApcCWQgFPoK5RrqXWaqLSfD9J`, `ffa1616`) |
| Candidata | Preview del SHA de la PR (enlace en la PR) |
| Reversión | Si se promueve y falla: «Instant Rollback» a `dpl_DZhApcCWQgFPoK5RrqXWaqLSfD9J` |

No se activó facturación ni se contrató ningún servicio.

## 9. APK

No se genera. El juego se maneja con teclado; una APK honesta exige controles táctiles, plantilla Android, SDK y firma. Queda como pendiente, no como entregado.

## 10. Riesgos y pendientes

1. ~~Regla del segundo intento~~: aprobada la de Nicolain.
2. Animaciones provisionales (caminar del Cartógrafo, ataque del Confinado).
3. VFX de AV-REV-01 sin hacer (P1 chispas, P2).
4. Licencia del vídeo del menú: excluido hasta que se acredite.
5. Aborto intermitente de Godot 4.7.2 en importaciones completas (mitigado y registrado).
6. Partida humana completa en Windows y en la Web publicada: falta hacerla con el equipo.
7. PR #46 sin incorporar.
8. Capítulo 2 (NAR-03/04) fuera de alcance, como se pidió.
