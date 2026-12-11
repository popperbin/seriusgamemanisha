# 03 · Contrato de componentes UI/UX

**Destinatario:** Astra (arte e interfaz) · **Consulta:** Nicolain y Chanty (integración) · **Aprueba:** Mateo.
Base visual: [02 · Sistema visual](02-sistema-visual.md). Todo lo no marcado `APR`/`OBS` es `PRP` y exige VV antes de producir en lote.

> La primera revisión de muestras de este contrato (UI-REV-02, PR #41) está en [10](10-revision-ui-rev-02.md).

## 1. Principios

1. Lienzo de referencia **1280×720** (= 320×180 ×4). Los elementos de píxel se dibujan en la rejilla de 320×180 y se escalan ×4; el texto se renderiza nativo a 1280×720 con las fuentes aprobadas.
2. **Placas estables.** Datos, acción y foco de teclado viven sobre placas de tamaño fijo para que no salten al cambiar el texto.
3. Se construye con contenedores y márgenes de tema de Godot (`campo.tres`); no se posiciona nada a mano en píxeles absolutos.
4. Navegación completa por teclado; el foco siempre es visible.
5. Instrumental de SIA y UTOPIA se distingue por forma (02 §5).

## 2. Componentes

| Componente | Descripción | Estados requeridos | Referencia existente | Estado |
|---|---|---|---|---|
| **Placa** | Panel base con filete superior ámbar | normal · alerta · error | `campo.tres` → `placa` | `OBS` normal; resto `PRP` |
| **Botón / tecla** | Franja izquierda de color + texto Barlow | normal · hover · pulsado · foco · **deshabilitado** | `tecla`, `activa`, `foco` | `OBS` 4 de 5; deshabilitado `PRP` |
| **Barra de recurso** | Agua, Comida, Salud, Energía; relleno `#ABC28F` sobre `#1A1F1C` | normal · bajo (≤25 %) · crítico (≤10 %) · cambio (+/−) | `ProgressBar` | `OBS` normal; umbrales `PRP` |
| **Registro de campo (HUD)** | Retrato 64×64 + cuatro barras + objetivo + radio / mochila / menú | radio sin leer · radio leída | pantalla exterior de `referencia-v1.png` | `APR` entregado |
| **Medidor de campo y dial** | Instrumento de Sintonía (COM-03) y dial horizontal | sin señal · sintonizando · señal clara · emergencia · desconocida | `scenes/ui/dial.gd` | `APR` COM-03 |
| **Retrato de emisor** | 64×64 (96×96 ampliado) en marco | activo · en silencio · sin rostro (SIA, UTOPIA, Refugio 07: señal) | `art_ui_01/` | `APR` retratos; marco `PRP` |
| **Lectura mono** | Frecuencia y datos en IBM Plex Mono 15 px | normal · parpadeo de nuevo mensaje | `Lectura` en `campo.tres` | `OBS` |
| **Mochila / inventario** | Cuadrícula de objetos del [contrato 05](05-contrato-objetos.md) | vacío · lleno · casilla activa · enfocada | — | `PRP` |
| **Panel de combate** | Dos medidores de PV, mensajes del turno, «Tirar dados» e «Impulsar (+1 · −5 energía)» | turno · resuelto · victoria · derrota · retirada | pantalla de Contención de `referencia-v1.png` | `APR` entregado |
| **Aviso y toast** | Radio pendiente, mensaje nuevo | info · alerta | icono de radio | `PRP` |
| **Pantalla de menú / pausa / final** | Título, selección, créditos (INC-14) | — | `menu-web.png` en evidencias | `PRP` · wordmark es ART-D15, **no** se define aquí |

## 3. Reglas de composición

- **Margen seguro:** nada de texto a menos de 32 px del borde de 1280×720.
- **Jerarquía:** título (Barlow, 32 px mín.) > acción (Barlow, 23 px) > dato (Plex Mono, 15 px). No hay más de tres jerarquías por pantalla.
- **Acento ámbar `#FAC770`** reservado a foco y acción disponible. No se usa para decoración.
- **Contraste:** texto sobre placa ≥ 7:1 (el actual `#EBE6D1` sobre `#1B2524` lo cumple). Informar de cualquier par que baje de 4,5:1.
- **Efectos:** dados, PV, energía y foco no llevan vibración ni destellos (DIR-01).
- **Sintonía sin el dibujo grande del aparato** es la propuesta ART-D16 (`PRP`): el espacio se libera para el retrato. No se aplica hasta que Mateo lo apruebe.
- **Créditos visibles:** necesarios para la atribución CC BY 3.0 de los iconos (INC-14) mientras esos iconos sigan en uso.

## 4. Pruebas obligatorias por componente

Texto largo (+50 %); foco con teclado en orden lógico; inventario vacío y lleno; tres resultados de combate; 1280×720 y ventana reducida; paquete Web servido por HTTP y ejecutable Windows.

## 5. Entregable y criterio de aceptación

| Entregable | Criterio |
|---|---|
| Hoja de componentes (maestro editable + PNG a rejilla nativa) | Todos los estados de §2 representados; sin colores fuera de la paleta de 02 §2 |
| Actualización de `campo.tres` o tema nuevo | Solo valores listados en la hoja; sin cambios de código en escenas ajenas |
| Escena de muestra ejecutable (F6) | Navegable por teclado; capturas reales a 1280×720 |
| Ficha de procedencia | Autor/herramienta, referencias, prompts, licencia, commit |

**Fuera de alcance:** wordmark, tipografías de marca y paletas ampliadas (ART-D15), el rediseño del aparato (ART-D16).
