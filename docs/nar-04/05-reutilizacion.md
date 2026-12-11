# 5 · Reutilización de recursos existentes

Principio: **lo que ya está aprobado no se rehace**. Las rutas son las de la rama de integración [`integracion/v03-revision-nicolain`](https://github.com/popperbin/seriusgamemanisha/pull/44) (PR #44), que es la base real del juego. Una fila dice qué se reutiliza, en qué escena y qué **no** puede cambiar.

## Mecánicas y código

| Recurso | Dónde está | Escena que lo reutiliza | Qué cambia solo en los datos | Qué no se toca | Riesgo |
|---|---|---|---|---|---|
| Rompecabezas deslizante 3×2 | `scenes/levels/rompecabezas/`, `scripts/rompecabezas/` | C2-03 | La imagen que arma (el plano, no la credencial) | Reglas JUE-05 | La narrativa dice «nueve pedazos»; el juego tiene seis (H-10) |
| Parejas (6 pares, 18 intentos) | `scenes/levels/almacen/`, `scripts/parejas/` | C2-04 | Las caras de las cartas | Reglas JUE-04 | Las caras actuales son suministros (agua, ración, botiquín…); «piezas que combinen» pide caras nuevas |
| Dados de Contención | `scenes/levels/contencion/dados.tscn`, `scripts/dados/` | C2-05 (peaje), C2-07 (perros) | El enemigo que se dibuja | Reglas JUE-06 (dados de 6 caras, 3 PV) | La escena de encuentro está cableada al confinado (`scenes/arte/contencion/actores.gd`): hay que parametrizar el enemigo |
| Mapa exterior (Chanty) | `scenes/core/mapa_completo.tscn`, `assets/mapa_exterior/` | Todos los desplazamientos | Accesos nuevos al noreste, puente, AGUA-01 y subestación | **Los cuatro fondos** | JUE-09 sigue como `VT` (pendiente de validar por Chanty) |
| Cartógrafo (sprite, animaciones) | `assets/art_char_01/cartografo/` | Todas | Nada | Cuadrícula 24×40, 14 clips | Sin aprobación artística definitiva (DIR-02), pero sí funcional |
| Sintonía / Medidor de campo | `scripts/flujo.gd` (`radio`, `escuchar`), `assets/narrativa/codec/` | C2-08 (quinto cable), C2-12 (24.0) | Un modo de **lectura de aguja** sin mensaje (C2-08) | Frecuencias aprobadas (DEC-15) | Hoy `escuchar` solo reproduce mensajes |
| Barras y estado | `scripts/estado.gd` | Todas | Campos nuevos (banderas) | Reglas JUE-07 en el capítulo 1 | [NAR-D23 y D24](09-decisiones.md) |
| Menú «Objetivo» | `scripts/flujo.gd`, `exterior()` | Todas | El texto del objetivo actual | Su forma | No hay registro de misiones y no se pide uno nuevo |
| Mochila | `scripts/mochila.gd` | Opcional para la rueda y el plano | — | — | No es necesaria para el flujo |

## Arte y marcas

| Recurso | Dónde está | Uso en el capítulo 2 | Cambia | No se toca |
|---|---|---|---|---|
| Retratos de los cuatro | `assets/art_ui_01/{remedios,aurelio,tuerca,ivan}.png` | Diálogos de todas las escenas con ellos | Nada (la segunda expresión es opcional, NAR-D30) | Rostros aprobados en #29 |
| Retratos del Ingeniero | `assets/narrativa/personajes/` (32, 64, 96) | Diálogos | Nada | ART-D11 |
| Marcas de las cuatro facciones | `assets/narrativa/facciones/*` | Rótulos de «Un mes después» y del reparto | Nada | Bases visuales (DEC-10) |
| Marcas de SIA y UTOPIA | `assets/narrativa/instituciones/*` | Chalecos, pantalla del peaje, tablero, voz de UTOPIA | Nada | DEC-07 y DEC-08 |
| Formularios y expedientes | `assets/narrativa/documentos/` | **Base de la hoja «Restablecimiento: en espera»** | Rótulo y número de turno | Estilo documental |
| Objetos de suministro | `assets/narrativa/objetos/`, `assets/parejas/` | Ración, botiquín | Nada | — |
| Carteles | `assets/narrativa/propaganda/` | Candidatos a rótulos de LUG-01 y LUG-03 | A elegir por Astra | No se crea cartelería nueva salvo la pizarra del peaje |
| Tipografía y paleta de campo | `assets/parejas/tipografia/`, `assets/art_ui_01/campo.tres` | Toda la interfaz del capítulo | Nada | Especificación v1.0 (ART-D18) |
| Interiores provisionales | `assets/fondos/sala_laboratorio.png` | Laboratorio | Nada | Sigue siendo isométrico (INC-11): no se resuelve aquí |

## Sonido

| Recurso | Dónde está | Uso |
|---|---|---|
| Firma de SIA | AUD-02 (`assets/audio/aud_02/`) | C2-02 (aviso), C2-07 (reconectar el cable: **es la que atrae a los perros**) |
| Firma de UTOPIA | AUD-02 | C2-10 (turnos), C2-12 |
| Dado, impacto, acierto, error | `assets/audio/juego/` | Combates y minijuegos, sin cambios |
| Medidor (alzar) | `aud02_sfx_medidor_alzar` | C2-08 y C2-12 |
| Victoria de la estación | `aud02_mus_victoria_estacion` | Cierre del capítulo 1; **no se reutiliza en el 2** |

Lo nuevo está en el [doc 7](07-solicitudes-antigravity.md).

## Herramientas de contenido

| Herramienta | Qué hace | Uso |
|---|---|---|
| `data/narrativa/capitulo2.json` | Fuente única del guion | Todos los equipos leen de aquí; ningún texto se duplica en el código (INC-08) |
| `tools/guion_capitulo2.py` | Regenera `docs/nar-03/04-guion.md` | Tras cada cambio de texto |
| `tools/validar_narrativa.py` | Valida la biblioteca (hoy: 102 mensajes, 77 recursos, 0 errores) | Antes de cada entrega |
| `prototipos/capitulo2/probar.gd` | Juega 20.000 partidas y avisa de lo inalcanzable | Prueba de regresión del guion ([doc 8](08-aceptacion-y-pruebas.md)) |

## Lo que no se reutiliza

- El jefe de Contención y sus animaciones: el capítulo 2 no abre Contención.
- Cualquier cosa de la rama `PRINCIPAL` (INC-19: contiene material de terceros).
- Los bestiarios visuales de reserva (ART-D14): las figuras de ART-ENM-01 solo son **referencia**, no se incorporan automáticamente.
