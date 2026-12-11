# Dirección artística · Especificación v1.0

**MATNICHAN · Última Señal.** Producción artística de Astra. Aprobación creativa de Mateo. Esta especificación consolida el manual v0.2, el anexo de pixel art y el acta visual de #19. El [registro de decisiones](08-decisiones.md) distingue la aprobación del concepto de la revisión de cada pieza producida.

![Referencias de escala, escenario, retratos y color](referencia-v1.png)

## Escala y construcción

| Recurso | Rejilla y encuadre | Ancla y entrega |
|---|---|---|
| Exterior oficial de Chanty | Cuatro piezas del mapa completo. La vista del exterior trabaja a 640×360 y ×2. Conservar sus accesos, cámara y registro entre cuadrantes. | Origen de cada pieza en la escena de Chanty. Usar su escena para comprobar la escala y la lectura del HUD. |
| Interior de exploración | Vista JRPG 3/4. Base 320×180, mosaico 16×16, ×4 a 1280×720. Cara del muro de tres mosaicos más uno de cubierta. Canto de desnivel de un mosaico. | Origen en esquina superior izquierda del módulo. Cornisa segmentada, suelo oscuro plano, pared más clara y esquinas de 45°. |
| Ingeniero · Cartógrafo A | 24×40 por cuadro, silueta definida por casco, antena y mochila. Usar hoja y SpriteFrames de ART-CHAR-01. | Centro entre botas (12,40). Un solo pivote para los cuatro rumbos y para los gestos. |
| ENM-09 · El Confinado | 56×66 por cuadro. Silueta encorvada, manómetro inclinado, cabestrillo y abrazadera abierta. Lona y pliegues comparten borde. | (28,66). PNG RGBA, atlas, fotogramas separados, maestro editable, tiempos y escena de reproducción. |
| Retratos | 64×64 estándar de Sintonía y 96×96 en ampliaciones. Mantener ojos, inclinación y accesorios reconocibles al tamaño final. | Ojos alineados entre expresiones de una persona. El recorte es cuadrado. Refugio 07 se representa mediante frecuencia y señal. |
| Interfaces | Lienzo de referencia 1280×720. Datos, acción y foco de teclado sobre placas estables. Medidor de campo y dial horizontal en Sintonía. | Usar contenedores de Godot y márgenes de tema. Probar texto largo, foco, inventario vacío/lleno y tres resultados de combate. |
| Emblemas y utilería | SIA Enlace tiene tres nodos y centro vacío. UTOPIA Cuota tiene simetría radial y centro compartido. Un objeto debe explicar su uso por su forma. | SVG maestro y variantes monocromas cuando proceda, PNG por aplicación y escala indicada en catálogo. |

**INC-03 y 04.** La celda de producción del protagonista es 24×40. La referencia del jefe es el Confinado B de ART-D13. La celda de 24×32 y el mutante de COR-03 documentan etapas anteriores. **INC-05.** Las ocho amenazas narrativas ENM-01 a ENM-08 son canon por DEC-20. Las doce figuras de Astra siguen en reserva. **INC-11.** El escaparate y la interfaz de la rama artística usan el fondo 3/4 de ART-PROD-01 en combate. La propuesta de incorporación al juego compartido se revisa por PR. La candidata conserva la entrega académica de referencia.

## Color, materia y luz

La infraestructura es monumental y modular. El desgaste se concentra donde una mano apoya, un cable oscila o se acumula agua. Las luces identifican la función del lugar. El almacén usa ámbar, el laboratorio verde y azul, y Contención rojo de emergencia. Las máquinas muestran piezas de servicio reconocibles, como una aguja, una válvula o un depósito. La señalización permite distinguir instituciones por forma y texto.

| Base sRGB | Función |
|---|---|
| Carbón #252A25 · acero #697A73 | Fondo, sombra y perfil de la maquinaria |
| Oliva #646E48 · arena #BBA982 · óxido #956449 | Pintura, hormigón iluminado y desgaste |
| SIA #29362C · #526B42 · #A1BF82 · #D6CBB0 | Marca comercial, indicación de servicio y papel |
| UTOPIA #402B2A · #984638 · #B47762 | Sello institucional, masa radial y cobre |
| Material de B #77735B · #BE8B43 · #C4844E · #DDC79A | Piel, paño, abrazadera y esfera del manómetro |

Trabajar por masas con predominio de base, secundario y acento (60/30/10). En materiales complejos usar rampas de hasta seis tonos, sombra azul violácea, luz arena y contorno selectivo. Reservar el tramado para transiciones. En Compatibility, iluminar en escena con CanvasModulate y luz local cuando la geometría lo pida. Probar la lectura también con los efectos apagados. Dados, PV, energía y foco quedan fuera de vibraciones y destellos.

## Interfaces y producción

El tema de campo ofrece placa, controles normal/activo/foco, barra de progreso y lectura monoespaciada. Barlow Condensed organiza títulos y acciones. IBM Plex Mono presenta frecuencia y datos. Las dos fuentes incluyen SIL OFL en el proyecto. Son la implementación de esta muestra. ART-D15 (tipografías de marca, paletas ampliadas y wordmark) y ART-D16 (composición de Sintonía con aparato reducido) conservan estado de propuesta. La rama de interfaz permite probar HUD, menú, inventario, registro de radio, cambios de emisor y encuentro físico en la partida. [ART-UI-01](https://github.com/popperbin/seriusgamemanisha/pull/29)

1. Vincular la tarea al ID narrativo o artístico. Nombrar carpetas y recursos de ejecución en minúsculas, por ejemplo `art_enm_02/confinado.tres`. Conservar los nombres de los recursos ya publicados. Registrar versión del maestro, autor/herramienta, referencias usadas, licencia aplicable y commit.
2. Para actores, dibujar en la rejilla nativa y conservar alfa recto, dimensiones de celda constantes y un punto de suelo común. Entregar PNG sin pérdida, hoja, poses separadas, SpriteFrames, FPS o ms por cuadro y una escena ejecutable. Usar Nearest para sprites. Para ilustración o retrato conservar el maestro de alta resolución y revisar el recorte a tamaño de uso.
3. Para audio, entregar evento del motor, actor, nombre de clip, número de cuadro desde cero, tiempo relativo en ms, política de interrupción y momento de cierre. Los consumidores de `turno_resuelto` leen el resultado calculado por Nicolain. [Tabla de sincronía del Confinado](https://github.com/popperbin/seriusgamemanisha/blob/arte/art-enm-02/docs/art-enm-02/README.md#sincronización-para-antigravity)
4. Importar en Godot 4.7.2 Compatibility. Verificar pies en reposo/contacto/caída, transparencia, escala entera, legibilidad a 1280×720 y navegación por teclado. Para un cambio jugable, comprobar el ejecutable Windows y el paquete Web servido por HTTP. Acompañar el PR en borrador con capturas reales y una prueba repetible.

## Catálogo de producción y procedencia

| Recurso | Estado y fuente operativa |
|---|---|
| Exterior, accesos, escala | **Aprobado**. Mapa de Chanty. [Cuadrantes y escena de integración](https://github.com/popperbin/seriusgamemanisha/blob/8522b19/scenes/core/mapa_completo.tscn) |
| PER-01 | **Aprobado**. Cartógrafo A y sus acciones. [Hoja de 24×40](https://github.com/popperbin/seriusgamemanisha/tree/8522b19/assets/art_char_01/cartografo) |
| Retratos del Ingeniero, emblemas, cultura material | **Aprobada la base conceptual**. Biblioteca de Astra con maestros y referencias generativas. [Catálogo de #19](https://github.com/popperbin/seriusgamemanisha/blob/9eabe16/docs/referencias-visuales/art-nar-01/archivos.json) |
| PER-08 a PER-11 | **Personajes aprobados**. Cuatro dibujos de producción en revisión. [Maestro y capturas de interfaz](https://github.com/popperbin/seriusgamemanisha/tree/arte/art-ui-01/docs/art-ui-01) |
| ENM-09, alias PER-05 | **Concepto B aprobado**. Sprite, animaciones y VFX en revisión. [Escaparate, maestro y pruebas](https://github.com/popperbin/seriusgamemanisha/pull/28) |
| Ocho amenazas de NAR-02 | **Canon aprobado**. [Fichas de Claude](https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/02-bestiario.md) |
| Doce conceptos de ART-ENM-01 | **Reserva visual**. [Lámina y procedencia](https://github.com/popperbin/seriusgamemanisha/blob/0d93324/docs/referencias-visuales/art-enm-01/bestiario.png) |
| Interiores ART-PROD-01 | **Provisionales en el MVP**. [Activos y créditos](https://github.com/popperbin/seriusgamemanisha/tree/8522b19/assets/art_prod_01) |

Para la trazabilidad de contenido, consultar el [catálogo general](07-catalogo.md). Para autoría y licencias individuales, consultar el [registro de derechos](11-derechos.md). La lámina combina capturas de producción de Astra, el mapa de Chanty y las muestras de color de esta especificación.

**Fuentes de consolidación.** [Manual v0.2](https://github.com/popperbin/seriusgamemanisha/blob/893d1b0/docs/direccion-artistica.md) · [Anexo 3/4](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/manual-pixel-3-4.md) · [Acta #19](https://github.com/popperbin/seriusgamemanisha/pull/19#issuecomment-7599923678) · [Decisiones DIR-01](https://github.com/popperbin/seriusgamemanisha/pull/23#issuecomment-7600651959)

[Muestras de ART-REV-01 bajo el estándar v1.0](../art-rev-01/muestras/README.md).
