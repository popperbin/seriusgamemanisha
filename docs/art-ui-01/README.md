# Instrumentos de campo · ART-UI-01

![Menú de MATNICHAN](capturas/menu.png)

Abrir el proyecto con Godot 4.7.2 y pulsar **F5**. El menú da acceso a la partida, la ayuda y el archivo de personajes. El [tema de campo](../../assets/art_ui_01/campo.tres) reúne placa, botón, foco de teclado, barras y tipografía. El [dial reutilizable](../../scenes/ui/dial.gd) dibuja la escala y la aguja a partir de la frecuencia del emisor. Barlow Condensed organiza títulos y acciones. IBM Plex Mono identifica el canal y las lecturas técnicas.

| Superficie | Interacción comprobada |
|---|---|
| [HUD](capturas/exterior.png) | Cartógrafo sobre el mapa oficial de Chanty, cuatro recursos, objetivo y contador de radio. |
| [Mochila](capturas/mochila.png) | Cuadrícula de suministros del inventario real. Cada icono conserva su nombre y atribución. |
| [Sintonía](capturas/radio.png) | Abrir R01 desde Radio después del almacén cambia el contador de lectura. Esc vuelve al registro. E01 se lee por intervenciones. [Ingeniero](capturas/ingeniero.png) · [Refugio 07](capturas/refugio.png) |
| [Archivo de personajes](capturas/directorio.png) | Cuatro fichas de 64×64 para Remedios, Aurelio, Nélida e Iván. El archivo se consulta desde el menú. |
| [Contención](capturas/contencion.png) | Los dados de Nicolain activan los actores y el flujo aplica el resultado una vez. La pose terminal se reproduce antes de mostrar el panel de resultado. |

**Datos y procedencia.** El menú de radio mantiene recibidos y leídos por partida. R01–R03 se habilitan según las instalaciones completadas y E01 tras la llave. La lectura consulta una copia íntegra de `data/narrativa/mensajes.json` en `2c661b4`. El contenido adicional permanece disponible para las siguientes ampliaciones. Los recursos del medidor, Ingeniero, emblema Enlace y cartel P08 proceden de #19. Los cuatro rostros nuevos se produjeron con ImageGen tomando como referencia el retrato aprobado del Ingeniero de 96×96 y las fichas de Claude. [Maestro de retratos](retratos-maestro.png) · [Fichas narrativas](https://github.com/popperbin/seriusgamemanisha/blob/2c661b4/docs/nar-02/04-personajes.md)

**Dependencia de combate.** Esta rama incluye una copia idéntica de los recursos ejecutables de ART-ENM-02 para poder probarla por separado. El código de dados y el mapa proceden de la base. El maestro editable, los cuadros individuales y la hoja de Antigravity pertenecen a la rama del jefe. [Producción de Contención](https://github.com/popperbin/seriusgamemanisha/tree/arte/art-enm-02/docs/art-enm-02)

**Validación.** Ejecutar `godot --fixed-fps 60 res://tests/p0_integracion.tscn` para recorrer el MVP y `godot --fixed-fps 60 --script res://tests/art_ui_revision.gd` para comprobar retratos, anonimato y cierre de la presentación. En Windows arrancó el ejecutable exportado. Chrome recorrió menú, intro y exterior en la exportación Web. [Exterior en Chrome](capturas/web-exterior.png)

El dispositivo y los personajes tienen aprobación conceptual. La aplicación visual, los cuatro dibujos de producción, las fuentes como estándar de marca y la decisión ART-D16 siguen en revisión con Mateo. Esta muestra mantiene el aparato visible.

[Hoja de sincronía para Antigravity](sincronia.md)
